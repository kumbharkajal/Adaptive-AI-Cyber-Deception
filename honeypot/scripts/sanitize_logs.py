import json
import re
import sys
import tempfile
from pathlib import Path
from collections import defaultdict

# Separate mappings prevent a session ID and UUID with the same
# original text from receiving the same pseudonym.
SESSION_MAP = {}
UUID_MAP = {}

SESSION_COUNTER = 0
UUID_COUNTER = 0


def pseudonymize_identifier(value, identifier_type):
    """
    Assign one stable pseudonymous identifier to each original ID.

    The same original identifier always receives the same pseudonym
    during one sanitization run.
    """
    global SESSION_COUNTER, UUID_COUNTER

    if value is None or value == "":
        return value

    original = str(value)

    if identifier_type == "session":
        mapping = SESSION_MAP

        if original not in mapping:
            SESSION_COUNTER += 1
            mapping[original] = f"SESSION_{SESSION_COUNTER:03d}"

    elif identifier_type == "uuid":
        mapping = UUID_MAP

        if original not in mapping:
            UUID_COUNTER += 1
            mapping[original] = f"UUID_{UUID_COUNTER:03d}"

    else:
        return value

    return mapping[original]


def pseudonymize_identifiers(record):
    """
    Recursively pseudonymize session and UUID fields in a Cowrie record.
    Does not modify event IDs or timestamps.
    """
    if isinstance(record, dict):
        updated = {}

        for key, value in record.items():
            normalized_key = str(key).lower().replace("-", "_")

            if normalized_key in ("session", "session_id", "sessionid"):
                updated[key] = pseudonymize_identifier(value, "session")

            elif normalized_key in ("uuid", "unique_id"):
                updated[key] = pseudonymize_identifier(value, "uuid")

            else:
                updated[key] = pseudonymize_identifiers(value)

        return updated

    if isinstance(record, list):
        return [pseudonymize_identifiers(item) for item in record]

    return record

DEFAULT_SOURCE = Path(
    "/mnt/d/CyberDeception/HoneypotLogs/cowrie/cowrie.json"
)

DEFAULT_DESTINATION = Path(
    "/mnt/d/CyberDeception/HoneypotLogs/sanitized/cowrie_sample.json"
)

REDACTED = "[REDACTED]"

SENSITIVE_FIELDS = {
    "session",
    "sessionid",
    "ip",
    "uuid",
    "src_ip",
    "src_port",
    "dst_ip",
    "dst_port",
    "sensor",
    "ttylog",
    "username",
    "password",
    "shasum",
}

# Preserve only harmless commands used in our local tests.
SAFE_COMMANDS = {
    "whoami",
    "pwd",
    "ls",
    "uname -a",
    "exit",
}

IP_PATTERN = re.compile(
    r"\b(?:\d{1,3}\.){3}\d{1,3}\b"
)

UUID_PATTERN = re.compile(
    r"\b[0-9a-fA-F]{8}-"
    r"[0-9a-fA-F]{4}-"
    r"[0-9a-fA-F]{4}-"
    r"[0-9a-fA-F]{4}-"
    r"[0-9a-fA-F]{12}\b"
)

# Redact the entire credential pair in Cowrie login messages.
LOGIN_PATTERN = re.compile(
    r"login attempt \[.*?\]",
    re.IGNORECASE,
)

# Redact common session identifiers in messages.
SESSION_PATTERN = re.compile(
    r"\b[0-9a-fA-F]{12}\b"
)


def sanitize_message(value):
    # Redact complete TTY log paths and their identifiers.
    value = re.sub(
        r"var/lib/cowrie/tty/\S+",
        REDACTED,
        value,
        flags=re.IGNORECASE,
    )

    # Redact credentials embedded in Cowrie login messages.
    value = LOGIN_PATTERN.sub(
        r"login attempt [REDACTED]",
        value,
    )

    # Redact IP addresses, UUIDs and session identifiers in messages.
    value = IP_PATTERN.sub(REDACTED, value)
    value = UUID_PATTERN.sub(REDACTED, value)
    value = SESSION_PATTERN.sub(REDACTED, value)

    # Redact command messages as well as separate input fields.
    if value.startswith("CMD:"):
        command = value[4:].strip()

        if command not in SAFE_COMMANDS:
            return "CMD: [REDACTED_COMMAND]"

    return value

def sanitize_value(value, field=None):
    """Recursively sanitize dictionaries and lists."""

    # Preserve session identity using consistent pseudonymous IDs.
    if field and field.lower() in ("session", "session_id", "sessionid"):
        return pseudonymize_identifier(value, "session")

    # Preserve UUID identity using consistent pseudonymous IDs.
    if field and field.lower() in ("uuid", "unique_id"):
        return pseudonymize_identifier(value, "uuid")

    if field and field.lower() in SENSITIVE_FIELDS:
        return REDACTED

    if field == "input":
        if not isinstance(value, str):
            return REDACTED

        # Preserve only known harmless test commands.
        if value.strip() in SAFE_COMMANDS:
            return value

        return "[REDACTED_COMMAND]"

    if isinstance(value, dict):
        return {
            key: sanitize_value(item, key)
            for key, item in value.items()
        }

    if isinstance(value, list):
        return [
            sanitize_value(item)
            for item in value
        ]

    if field == "message" and isinstance(value, str):
        return sanitize_message(value)

    if isinstance(value, str):
        return sanitize_message(value)

    return value


def sanitize(source: Path, destination: Path) -> int:
    if not source.is_file():
        print("ERROR: Source log not found.")
        return 1

    # Never overwrite the original raw log.
    if source.resolve() == destination.resolve():
        print("ERROR: Source and destination must be different.")
        return 1

    destination.parent.mkdir(parents=True, exist_ok=True)

    valid_count = 0
    temporary_path = None

    try:
        # Create temporary output in the destination directory.
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            newline="\n",
            dir=destination.parent,
            prefix=".sanitize_",
            suffix=".tmp",
            delete=False,
        ) as output_file:

            temporary_path = Path(output_file.name)

            with source.open("r", encoding="utf-8") as input_file:

                for line_number, line in enumerate(input_file, start=1):
                    if not line.strip():
                        continue

                    try:
                        event = json.loads(line)
                    except json.JSONDecodeError:
                        print(
                            f"ERROR: Invalid JSON at line {line_number}."
                        )
                        return 1

                    if not isinstance(event, dict):
                        print(
                            f"ERROR: Non-object JSON at line {line_number}."
                        )
                        return 1

                    sanitized_event = sanitize_value(event)

                    output_file.write(
                        json.dumps(
                            sanitized_event,
                            ensure_ascii=False,
                        ) + "\n"
                    )

                    valid_count += 1

        if valid_count == 0:
            print("ERROR: No events available to sanitize.")
            return 1

        # Replace destination only after all records are processed.
        temporary_path.replace(destination)
        temporary_path = None

    except (OSError, UnicodeError) as error:
        print(f"ERROR: Could not process log: {error}")
        return 1

    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)

    print(f"Sanitized events: {valid_count}")
    print(f"Output: {destination}")
    print("Review the output manually before sharing.")
    return 0
def test_distinct_sessions_get_distinct_ids(self):
    from honeypot.scripts.sanitize_logs import (
        SESSION_MAP,
        pseudonymize_identifiers,
    )

    SESSION_MAP.clear()

    first = pseudonymize_identifiers({"session": "original-A"})
    second = pseudonymize_identifiers({"session": "original-B"})

    self.assertNotEqual(first["session"], second["session"])


def test_same_session_gets_same_id(self):
    from honeypot.scripts.sanitize_logs import (
        SESSION_MAP,
        pseudonymize_identifiers,
    )

    SESSION_MAP.clear()

    first = pseudonymize_identifiers({"session": "original-A"})
    second = pseudonymize_identifiers({"session": "original-A"})

    self.assertEqual(first["session"], second["session"])


def test_distinct_uuids_get_distinct_ids(self):
    from honeypot.scripts.sanitize_logs import (
        UUID_MAP,
        pseudonymize_identifiers,
    )

    UUID_MAP.clear()

    first = pseudonymize_identifiers({"uuid": "uuid-original-A"})
    second = pseudonymize_identifiers({"uuid": "uuid-original-B"})

    self.assertNotEqual(first["uuid"], second["uuid"])

if __name__ == "__main__":
    source = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else DEFAULT_SOURCE
    )

    destination = (
        Path(sys.argv[2])
        if len(sys.argv) > 2
        else DEFAULT_DESTINATION
    )

    if len(sys.argv) > 3:
        print("Usage: python3 sanitize_logs.py [source] [destination]")
        sys.exit(2)

    sys.exit(sanitize(source, destination))
