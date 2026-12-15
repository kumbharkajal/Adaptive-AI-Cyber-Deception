
def detect_threat(features):

    score = 0
    reasons = []

    failed_logins = features.get("failed_login_count", 0)
    distinct_usernames = features.get("distinct_usernames", 0)
    failed_rate = features.get("failed_login_rate_per_minute")
    recon_count = features.get("reconnaissance_command_count", 0)

    category = "Unknown"

    # Rule 1: Repeated failed logins
    if failed_logins >= 5:
        score += 40
        reasons.append("Repeated failed login attempts")

    # Rule 2: Multiple usernames
    if distinct_usernames >= 3:
        score += 20
        reasons.append("Multiple usernames attempted")

    # Rule 3: High failed login rate
    if failed_rate is not None and failed_rate >= 5:
        score += 20
        reasons.append("High failed login rate")

    # Rule 4: Reconnaissance-like commands
    if recon_count >= 3:
        score += 30
        reasons.append("Multiple reconnaissance-like commands")

    # Limit score to 100
    score = min(score, 100)

    # Determine category
    if failed_logins >= 5 or (
        failed_rate is not None and failed_rate >= 5
    ):
        category = "Brute-force-like"

    elif recon_count >= 3:
        category = "Reconnaissance-like"

    elif distinct_usernames >= 3:
        category = "Suspicious-activity"

    if not reasons:
        reasons.append("No strong suspicious indicators detected")

    return {
        "session_id": features.get("session_id"),
        "category": category,
        "score": score,
        "reason": "; ".join(reasons),
        "timestamp": features.get("last_timestamp")
    }
