
from ai_ml.cowrie_parser import (
    load_cowrie_logs,
    group_events_by_session
)

from ai_ml.feature_extractor import (
    extract_all_session_features
)

from ai_ml.threat_detection import detect_threat


LOG_FILE = "honeypot/samples/cowrie_sample.json"

events = load_cowrie_logs(LOG_FILE)
sessions = group_events_by_session(events)

features_list = extract_all_session_features(sessions)

for features in features_list:

    result = detect_threat(features)

    print("\nTHREAT ANALYSIS")
    print("-------------------------")

    for key, value in result.items():
        print(f"{key}: {value}")
