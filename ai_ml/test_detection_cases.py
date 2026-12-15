
from ai_ml.threat_detection import detect_threat


test_cases = [
    {
        "name": "Normal session",
        "features": {
            "session_id": "test-001",
            "failed_login_count": 0,
            "distinct_usernames": 1,
            "failed_login_rate_per_minute": 0,
            "reconnaissance_command_count": 0,
            "last_timestamp": "2026-12-15T10:00:00Z"
        },
        "expected_category": "Unknown",
        "expected_score": 0
    },
    {
        "name": "Repeated failed logins",
        "features": {
            "session_id": "test-002",
            "failed_login_count": 5,
            "distinct_usernames": 1,
            "failed_login_rate_per_minute": 6,
            "reconnaissance_command_count": 0,
            "last_timestamp": "2026-12-15T10:01:00Z"
        },
        "expected_category": "Brute-force-like",
        "expected_score": 60
    },
    {
        "name": "Reconnaissance activity",
        "features": {
            "session_id": "test-003",
            "failed_login_count": 0,
            "distinct_usernames": 1,
            "failed_login_rate_per_minute": 0,
            "reconnaissance_command_count": 3,
            "last_timestamp": "2026-12-15T10:02:00Z"
        },
        "expected_category": "Reconnaissance-like",
        "expected_score": 30
    },
    {
        "name": "Multiple usernames",
        "features": {
            "session_id": "test-004",
            "failed_login_count": 0,
            "distinct_usernames": 3,
            "failed_login_rate_per_minute": 0,
            "reconnaissance_command_count": 0,
            "last_timestamp": "2026-12-15T10:03:00Z"
        },
        "expected_category": "Suspicious-activity",
        "expected_score": 20
    },
    {
        "name": "Empty feature values",
        "features": {
            "session_id": "test-005",
            "failed_login_count": 0,
            "distinct_usernames": 0,
            "failed_login_rate_per_minute": None,
            "reconnaissance_command_count": 0,
            "last_timestamp": None
        },
        "expected_category": "Unknown",
        "expected_score": 0
    }
]


passed = 0

for test in test_cases:
    result = detect_threat(test["features"])

    category_ok = (
        result["category"] == test["expected_category"]
    )

    score_ok = (
        result["score"] == test["expected_score"]
    )

    if category_ok and score_ok:
        print("[PASS]", test["name"])
        passed += 1
    else:
        print("[FAIL]", test["name"])
        print("Expected:", test["expected_category"],
              test["expected_score"])
        print("Actual:", result["category"], result["score"])

print("\nTEST SUMMARY")
print("-------------------------")
print("Total tests:", len(test_cases))
print("Passed:", passed)
print("Failed:", len(test_cases) - passed)
