
import json


def format_backend_payload(threat_result):
    payload = {
        "session_id": threat_result.get("session_id"),
        "category": threat_result.get("category"),
        "score": threat_result.get("score"),
        "reason": threat_result.get("reason"),
        "timestamp": threat_result.get("timestamp")
    }

    return payload


def convert_to_json(threat_result):
    payload = format_backend_payload(threat_result)

    return json.dumps(payload, indent=4)


if __name__ == "__main__":
    sample_result = {
        "session_id": "sample-session-001",
        "category": "Reconnaissance-like",
        "score": 30,
        "reason": "Multiple reconnaissance-like commands",
        "timestamp": "2026-12-14T15:13:44.942345Z"
    }

    print(convert_to_json(sample_result))
