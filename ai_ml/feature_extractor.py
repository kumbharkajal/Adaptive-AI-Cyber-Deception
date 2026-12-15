
from datetime import datetime, timezone


# Commands commonly associated with system or network discovery.
# These are indicators for analysis, not proof of malicious activity.
RECON_COMMANDS = {
    "whoami",
    "id",
    "pwd",
    "uname",
    "hostname",
    "ifconfig",
    "ip",
    "netstat",
    "ps",
    "find",
    "env",
    "w",
    "last",
}


def parse_timestamp(timestamp):
    """Convert a Cowrie timestamp into a datetime object."""

    if not timestamp:
        return None

    try:
        value = datetime.fromisoformat(
            timestamp.replace("Z", "+00:00")
        )

        if value.tzinfo is None:
            value = value.replace(tzinfo=timezone.utc)

        return value

    except (ValueError, TypeError):
        return None


def extract_session_features(session_id, events):
    """Extract numerical features from one Cowrie session."""

    failed_logins = 0
    successful_logins = 0
    usernames = set()
    commands = []
    timestamps = []

    for event in events:

        event_type = event.get("eventid")

        # Count login attempts
        if event_type == "cowrie.login.failed":
            failed_logins += 1

        elif event_type == "cowrie.login.success":
            successful_logins += 1

        # Collect usernames
        if event_type in {
            "cowrie.login.failed",
            "cowrie.login.success"
        }:
            username = event.get("username")

            if username:
                usernames.add(username)

        # Collect commands
        if event_type == "cowrie.command.input":
            command = event.get("input")

            if command:
                commands.append(command.strip())

        # Collect valid timestamps
        timestamp = parse_timestamp(event.get("timestamp"))

        if timestamp:
            timestamps.append(timestamp)

    # Calculate session duration
    if timestamps:
        start_time = min(timestamps)
        end_time = max(timestamps)

        duration = (end_time - start_time).total_seconds()

        first_timestamp = start_time.isoformat()
        last_timestamp = end_time.isoformat()

    else:
        duration = None
        first_timestamp = None
        last_timestamp = None

    # Calculate failed login rate
    if duration is not None and duration > 0:
        failed_login_rate = failed_logins / (duration / 60)
    else:
        failed_login_rate = None

    # Identify reconnaissance-like commands
    reconnaissance_commands = []

    for command in commands:
        first_word = command.lower().split()[0]

        if first_word in RECON_COMMANDS:
            reconnaissance_commands.append(command)

    return {
        "session_id": session_id,
        "event_count": len(events),
        "failed_login_count": failed_logins,
        "successful_login_count": successful_logins,
        "distinct_usernames": len(usernames),
        "command_count": len(commands),
        "reconnaissance_command_count": len(reconnaissance_commands),
        "reconnaissance_commands": reconnaissance_commands,
        "session_duration_seconds": duration,
        "failed_login_rate_per_minute": failed_login_rate,
        "first_timestamp": first_timestamp,
        "last_timestamp": last_timestamp
    }


def extract_all_session_features(sessions):
    """Extract features for every session."""

    results = []

    for session_id, events in sessions.items():
        features = extract_session_features(session_id, events)
        results.append(features)

    return results
