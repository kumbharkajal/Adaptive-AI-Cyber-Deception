
import json
from collections import defaultdict


def load_cowrie_logs(file_path):
    events = []

    with open(file_path, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            if not line.strip():
                continue

            try:
                event = json.loads(line)
                if isinstance(event, dict):
                    events.append(event)
                else:
                    print(f"Skipping non-object at line {line_number}")

            except json.JSONDecodeError:
                print(f"Invalid JSON at line {line_number}")

    return events


def group_events_by_session(events):
    sessions = defaultdict(list)

    for event in events:
        session_id = event.get("session")

        if session_id:
            sessions[session_id].append(event)

    return dict(sessions)


if __name__ == "__main__":
    log_file = "honeypot/samples/cowrie_sample.json"

    events = load_cowrie_logs(log_file)
    sessions = group_events_by_session(events)

    print("Total events:", len(events))
    print("Unique sessions:", len(sessions))

    for session_id, session_events in sessions.items():
        print("Session:", session_id)
        print("Events:", len(session_events))
