
import json
import os
import sys
from pathlib import Path

DEFAULT_LOG_DIR = Path(
    "/mnt/d/CyberDeception/HoneypotLogs/cowrie"
)


def validate_logs(log_dir: Path) -> int:
    if not log_dir.is_dir():
        print(f"ERROR: Log directory does not exist: {log_dir}")
        return 1

    files = sorted(log_dir.glob("*.json"))

    if not files:
        print(f"ERROR: No JSON files found in: {log_dir}")
        return 1

    total_valid = 0
    total_invalid = 0

    for file in files:
        valid = 0
        invalid = 0

        print(f"\nValidating: {file.name}")

        try:
            with file.open("r", encoding="utf-8") as stream:
                for line_number, line in enumerate(stream, start=1):
                    if not line.strip():
                        continue

                    try:
                        event = json.loads(line)

                        if isinstance(event, dict):
                            valid += 1
                        else:
                            invalid += 1
                            print(
                                f"{file.name}:{line_number}: "
                                "JSON value is not an object."
                            )

                    except json.JSONDecodeError as error:
                        invalid += 1
                        print(
                            f"{file.name}:{line_number}: "
                            f"Invalid JSON: {error}"
                        )

        except (OSError, UnicodeError) as error:
            print(f"ERROR: Could not read {file}: {error}")
            return 1

        total_valid += valid
        total_invalid += invalid

        print(f"Valid records:   {valid}")
        print(f"Invalid records: {invalid}")

    print("\n================================")
    print(" COWRIE LOG VALIDATION SUMMARY")
    print("================================")
    print(f"Total valid records:   {total_valid}")
    print(f"Total invalid records: {total_invalid}")

    if total_invalid:
        print("RESULT: FAILED - Invalid records found.")
        return 1

    if total_valid == 0:
        print("RESULT: FAILED - No valid records found.")
        return 1

    print("RESULT: PASSED - All records are valid JSON objects.")
    return 0


if __name__ == "__main__":
    log_directory = Path(
        sys.argv[1]
        if len(sys.argv) > 1
        else os.environ.get("HONEYPOT_LOG_DIR", str(DEFAULT_LOG_DIR))
    )

    sys.exit(validate_logs(log_directory))
