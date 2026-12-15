
import json
from pathlib import Path

from ai_ml.cowrie_parser import (
    load_cowrie_logs,
    group_events_by_session
)

from ai_ml.feature_extractor import extract_all_session_features
from ai_ml.threat_detection import detect_threat
from ai_ml.json_output import format_backend_payload


# Input and output paths
LOG_FILE = "honeypot/samples/cowrie_sample.json"
OUTPUT_DIR = Path("ai_ml/output")
OUTPUT_FILE = OUTPUT_DIR / "threat_analysis.json"


def run_pipeline():

    # Step 1: Read Cowrie logs
    events = load_cowrie_logs(LOG_FILE)

    # Step 2: Group events by session
    sessions = group_events_by_session(events)

    # Step 3: Extract session features
    features_list = extract_all_session_features(sessions)

    # Step 4: Detect threats and prepare JSON
    results = []

    for features in features_list:
        threat_result = detect_threat(features)
        payload = format_backend_payload(threat_result)
        results.append(payload)

    # Step 5: Save results
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    # Step 6: Display results
    print("PIPELINE COMPLETED")
    print("-------------------------")
    print("Total events:", len(events))
    print("Sessions analysed:", len(sessions))
    print("Threat results:", len(results))
    print("Output saved to:", OUTPUT_FILE)

    print("\nTHREAT ANALYSIS RESULTS")
    print(json.dumps(results, indent=4))


if __name__ == "__main__":
    run_pipeline()
