
import json
from pathlib import Path

LOG_DIR = Path(
    "/mnt/d/CyberDeception/HoneypotLogs/cowrie"
)

files = list(LOG_DIR.glob("*.json"))

if not files:
    print("No JSON files found.")
    raise SystemExit(1)

for file in files:
    valid = 0
    invalid = 0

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
                    print(f"{file.name}:{line_number}: Not a JSON object")
            except json.JSONDecodeError as error:
                invalid += 1
                print(f"{file.name}:{line_number}: {error}")

    print(f"\nFile: {file.name}")
    print(f"Valid events: {valid}")
    print(f"Invalid lines: {invalid}")
