
import json
import sys
from pathlib import Path

DEFAULT_SOURCE = Path(
    "/mnt/d/CyberDeception/HoneypotLogs/cowrie/cowrie.json"
)

DEFAULT_DESTINATION = Path(
    "/mnt/d/CyberDeception/HoneypotLogs/sanitized/cowrie_sample.json"
)

SENSITIVE_FIELDS = {
    "session": "[REDACTED_SESSION]",
    "uuid": "[REDACTED_UUID]",
    "src_ip": "[REDACTED_IP]",
    "src_port": "[REDACTED_PORT]",
    "dst_ip": "[REDACTED_IP]",
    "dst_port": "[REDACTED_PORT]",
    "sensor": "[REDACTED_SENSOR]",
    "ttylog": "[REDACTED_PATH]",
}


def sanitize(source: Path, destination: Path) -> int:
    if not source.is_file():
        print(f"ERROR: Source log not found: {source}")
        return 1

    destination.parent.mkdir(parents=True, exist_ok=True)

    valid_count = 0

    try:
        with source.open("r", encoding="utf-8") as input_file, \
             destination.open("w", encoding="utf-8") as output_file:

            for line_number, line in enumerate(input_file, start=1):
                if not line.strip():
                    continue

                try:
                    event = json.loads(line)
                except json.JSONDecodeError as error:
                    print(f"ERROR: Invalid JSON at line {line_number}: {error}")
                    return 1

                if not isinstance(event, dict):
                    print(f"ERROR: Non-object JSON at line {line_number}.")
                    return 1

                sanitized_event = event.copy()

                for field, replacement in SENSITIVE_FIELDS.items():
                    if field in sanitized_event:
                        sanitized_event[field] = replacement

                output_file.write(
                    json.dumps(sanitized_event, ensure_ascii=False) + "\n"
                )
                valid_count += 1

    except (OSError, UnicodeError) as error:
        print(f"ERROR: Could not process log: {error}")
        return 1

    if valid_count == 0:
        destination.unlink(missing_ok=True)
        print("ERROR: No events were available to sanitize.")
        return 1

    print(f"Sanitized events: {valid_count}")
    print(f"Output: {destination}")
    print("Review command inputs and messages before sharing.")
    return 0


if __name__ == "__main__":
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_SOURCE
    destination = (
        Path(sys.argv[2]) if len(sys.argv) > 2 else DEFAULT_DESTINATION
    )

    sys.exit(sanitize(source, destination))
