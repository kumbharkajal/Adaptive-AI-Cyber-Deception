
import json
import sys
import re
import os
import tempfile
from pathlib import Path


SENSITIVE_FIELDS = {
    "username", "password", "session", "sessionid",
    "src_ip", "dst_ip", "ip", "uuid", "sensor",
    "ttylog", "shasum", "src_port", "dst_port"
}

SAFE_COMMANDS = {"whoami", "pwd", "ls", "uname -a", "exit"}

DEFAULT_SOURCE = Path(
    "/mnt/d/CyberDeception/HoneypotLogs/cowrie/cowrie.json"
)

DEFAULT_DESTINATION = Path(
    "/mnt/d/CyberDeception/HoneypotLogs/sanitized/cowrie_sample.json"
)


def sanitize_value(value, key=None):
    """Recursively sanitize sensitive Cowrie event values."""

    if key and key.lower() in SENSITIVE_FIELDS:
        return "[REDACTED]"

    if key and key.lower() == "input":
        command = str(value).strip()
        return command if command in SAFE_COMMANDS else "[REDACTED_COMMAND]"

    if isinstance(value, dict):
        return {
            k: sanitize_value(v, k)
            for k, v in value.items()
        }

    if isinstance(value, list):
        return [sanitize_value(item) for item in value]

    if isinstance(value, str) and key and key.lower() == "message":
        value = re.sub(
            r"\[[^\]]+\/[^\]]+\]",
            "[REDACTED]",
            value
        )
        value = re.sub(
            r"\b(?:\d{1,3}\.){3}\d{1,3}\b",
            "[REDACTED]",
            value
        )

    return value


def sanitize(source: Path, destination: Path) -> int:
    source = Path(source)
    destination = Path(destination)

    if source.resolve() == destination.resolve():
        print("ERROR: Source and destination must be different.")
        return 1

    if not source.is_file():
        print(f"ERROR: Source log not found: {source}")
        return 1

    temp_path = None

    try:
        destination.parent.mkdir(parents=True, exist_ok=True)

        valid_count = 0

        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            newline="\n",
            dir=destination.parent,
            delete=False
        ) as output_file:

            temp_path = Path(output_file.name)

            with source.open("r", encoding="utf-8") as input_file:
                for line_number, line in enumerate(input_file, start=1):

                    if not line.strip():
                        continue

                    try:
                        event = json.loads(line)
                    except json.JSONDecodeError as error:
                        print(
                            f"ERROR: Invalid JSON at line "
                            f"{line_number}: {error}"
                        )
                        return 1

                    if not isinstance(event, dict):
                        print(
                            f"ERROR: Non-object JSON at line {line_number}."
                        )
                        return 1

                    sanitized_event = sanitize_value(event)

                    output_file.write(
                        json.dumps(sanitized_event, ensure_ascii=False) + "\n"
                    )

                    valid_count += 1

        if valid_count == 0:
            print("ERROR: No events were available to sanitize.")
            return 1

        os.replace(temp_path, destination)
        temp_path = None

        print(f"Sanitized events: {valid_count}")
        print(f"Output: {destination}")
        print("Review command inputs and messages before sharing.")

        return 0

    except (OSError, UnicodeError) as error:
        print(f"ERROR: Could not process log: {error}")
        return 1

    finally:
        if temp_path is not None:
            temp_path.unlink(missing_ok=True)


if __name__ == "__main__":
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_SOURCE
    destination = (
        Path(sys.argv[2]) if len(sys.argv) > 2 else DEFAULT_DESTINATION
    )

    sys.exit(sanitize(source, destination))
