
import json
import sys
import tempfile
import unittest
from pathlib import Path

# Make the sanitizer script importable.
SCRIPT_DIR = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPT_DIR))

from sanitize_logs import sanitize, sanitize_value


class TestSanitizeValue(unittest.TestCase):

    def test_sensitive_fields_are_redacted_and_ids_are_pseudonymized(self):
        event = {
            "username": "test-user",
            "password": "dummy-password",
            "session": "abcdef123456",
            "nested": {
                "src_ip": "192.168.1.10",
                "uuid": "12345678-1234-1234-1234-123456789012",
            },
        }

        result = sanitize_value(event)

        self.assertEqual(result["username"], "[REDACTED]")
        self.assertEqual(result["password"], "[REDACTED]")

        self.assertTrue(result["session"].startswith("SESSION_"))
        self.assertNotEqual(result["session"], "[REDACTED]")

        self.assertEqual(result["nested"]["src_ip"], "[REDACTED]")

        self.assertTrue(result["nested"]["uuid"].startswith("UUID_"))
        self.assertNotEqual(result["nested"]["uuid"], "[REDACTED]")

    def test_login_credentials_are_redacted_from_message(self):
        event = {
            "message": "login attempt [root/test-password] succeeded"
        }

        result = sanitize_value(event)

        self.assertNotIn("test-password", result["message"])
        self.assertIn("[REDACTED]", result["message"])

    def test_ip_address_is_redacted_from_message(self):
        event = {"message": "Connection from 192.168.1.10"}

        result = sanitize_value(event)

        self.assertNotIn("192.168.1.10", result["message"])

    def test_safe_command_is_preserved(self):
        event = {"input": "whoami"}

        result = sanitize_value(event)

        self.assertEqual(result["input"], "whoami")

    def test_unsafe_command_is_redacted(self):
        event = {"input": "some-sensitive-command"}

        result = sanitize_value(event)

        self.assertEqual(result["input"], "[REDACTED_COMMAND]")

    def test_distinct_sessions_get_distinct_ids(self):
        first = sanitize_value({"session": "original-session-A"})
        second = sanitize_value({"session": "original-session-B"})

        self.assertNotEqual(
            first["session"],
            second["session"],
        )


    def test_same_session_gets_same_id(self):
        first = sanitize_value({"session": "original-session-A"})
        second = sanitize_value({"session": "original-session-A"})

        self.assertEqual(
            first["session"],
            second["session"],
        )


    def test_distinct_uuids_get_distinct_ids(self):
        first = sanitize_value({"uuid": "original-uuid-A"})
        second = sanitize_value({"uuid": "original-uuid-B"})

        self.assertNotEqual(
            first["uuid"],
            second["uuid"],
        )


class TestSanitizeFile(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.directory = Path(self.temp_dir.name)
        self.source = self.directory / "input.json"
        self.destination = self.directory / "output.json"

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_valid_file_is_sanitized(self):
        event = {
            "eventid": "cowrie.login.success",
            "username": "test-user",
            "password": "dummy-password",
        }

        self.source.write_text(
            json.dumps(event) + "\n",
            encoding="utf-8",
        )

        result = sanitize(self.source, self.destination)

        self.assertEqual(result, 0)
        self.assertTrue(self.destination.exists())

        output = json.loads(
            self.destination.read_text(encoding="utf-8")
        )

        self.assertEqual(output["username"], "[REDACTED]")
        self.assertEqual(output["password"], "[REDACTED]")

    def test_malformed_json_does_not_overwrite_existing_output(self):
        self.source.write_text(
            '{"eventid":"valid"}\n{"eventid":invalid}\n',
            encoding="utf-8",
        )
        self.destination.write_text(
            "KEEP_EXISTING_OUTPUT\n",
            encoding="utf-8",
        )

        result = sanitize(self.source, self.destination)

        self.assertEqual(result, 1)
        self.assertEqual(
            self.destination.read_text(encoding="utf-8"),
            "KEEP_EXISTING_OUTPUT\n",
        )

    def test_non_object_json_is_rejected(self):
        self.source.write_text(
            '["not", "an", "object"]\n',
            encoding="utf-8",
        )

        result = sanitize(self.source, self.destination)

        self.assertEqual(result, 1)
        self.assertFalse(self.destination.exists())

    def test_empty_file_is_rejected(self):
        self.source.write_text("", encoding="utf-8")

        result = sanitize(self.source, self.destination)

        self.assertEqual(result, 1)
        self.assertFalse(self.destination.exists())

    def test_source_and_destination_must_differ(self):
        self.source.write_text(
            '{"eventid":"test"}\n',
            encoding="utf-8",
        )
        original = self.source.read_text(encoding="utf-8")

        result = sanitize(self.source, self.source)

        self.assertEqual(result, 1)
        self.assertEqual(
            self.source.read_text(encoding="utf-8"),
            original,
        )

    def test_missing_source_is_rejected(self):
        missing_source = self.directory / "missing.json"

        result = sanitize(missing_source, self.destination)

        self.assertEqual(result, 1)
        self.assertFalse(self.destination.exists())


if __name__ == "__main__":
    unittest.main()
