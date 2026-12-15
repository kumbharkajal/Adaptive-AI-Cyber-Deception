
from ai_ml.cowrie_parser import (
    load_cowrie_logs,
    group_events_by_session
)

from ai_ml.feature_extractor import (
    extract_all_session_features
)


LOG_FILE = "honeypot/samples/cowrie_sample.json"

events = load_cowrie_logs(LOG_FILE)

sessions = group_events_by_session(events)

features = extract_all_session_features(sessions)

for session in features:
    for key, value in session.items():
        print(f"{key}: {value}")
