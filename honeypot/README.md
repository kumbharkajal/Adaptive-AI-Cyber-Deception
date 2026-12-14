
# Cowrie SSH Honeypot Infrastructure

## Project

Adaptive AI-Driven Cyber Deception & Attack Campaign Intelligence

## Responsibility

Member 1 — Honeypot Infrastructure

This module covers the initial isolated Cowrie SSH honeypot deployment,
local testing, persistent log collection, verification and sanitized
log handoff.

## Environment

- Host: Windows
- Linux environment: Ubuntu on WSL2
- Container platform: Docker Desktop with WSL integration
- Cowrie image: cowrie/cowrie:latest
- Container name: cowrie
- Persistent Docker volume: cowrie-var
- Host SSH port: 2222
- Host binding: 127.0.0.1
- Log file inside the volume: log/cowrie/cowrie.json

## Security precautions

- Keep the initial honeypot bound to localhost.
- Do not expose Cowrie publicly.
- Use dummy credentials for controlled testing.
- Never execute captured malware.
- Do not change production firewall settings.
- Do not commit credentials, tokens, private keys or raw sensitive logs.
- Preserve the original persistent log volume.

## Project storage

Project files:

/mnt/d/CyberDeception/Project/Adaptive-AI-Cyber-Deception

Collected logs:

/mnt/d/CyberDeception/HoneypotLogs/cowrie

Sanitized logs:

/mnt/d/CyberDeception/HoneypotLogs/sanitized

## Verification commands

Check Docker:

    docker info

Check Cowrie:

    docker ps

Inspect persistent volume:

    docker volume inspect cowrie-var

Check port binding:

    docker port cowrie

Inspect port configuration:

    docker inspect cowrie --format '{{json .HostConfig.PortBindings}}'

Check persistent log:

    docker run --rm -v cowrie-var:/data:ro busybox \
      sh -c 'ls -lh /data/log/cowrie/'

## Local SSH testing

Connect to the local Cowrie service:

    ssh -p 2222 root@localhost

Use only dummy credentials.

Perform harmless test interactions, for example:

    whoami
    pwd
    ls
    uname -a
    exit

These commands are intended to test the simulated Cowrie shell.
They are not commands executed on the real host through Cowrie.

## Log collection

Collect Cowrie logs:

    ./honeypot/scripts/collect_logs.sh

The default destination is:

    /mnt/d/CyberDeception/HoneypotLogs/cowrie/cowrie.json

## Log validation

Validate collected JSON Lines:

    python3 honeypot/scripts/validate_logs.py

The validator checks that each non-empty line is a valid JSON object.
It reports valid and invalid records and returns a non-zero exit code
when invalid records are found.

## Sanitized handoff

Generate a sanitized copy:

    python3 honeypot/scripts/sanitize_logs.py

Review the resulting file manually before sharing it.

Never replace or delete the original Cowrie log as part of sanitization.

## Infrastructure verification

Run:

    ./honeypot/scripts/check_honeypot.sh

This checks Docker availability, the running Cowrie container,
the persistent volume, localhost-only port binding and JSON log presence.

## Persistence verification

After collecting the current logs:

    docker restart cowrie

Check that the container is running and that the log file remains
available in cowrie-var.

Do not remove the persistent volume.

## Current verification record

Verified in the development environment:

- Cowrie container running.
- Host port bound to 127.0.0.1:2222.
- cowrie-var persistent volume exists.
- Cowrie JSON log exists.
- Controlled SSH interaction generated Cowrie events.
- Command input and session closure events were observed.
- Log collection to D: completed.
- 20 JSON records validated with zero invalid records.
- Python and shell syntax checks passed.

Persistence after restart, sanitized handoff review and final
documentation review must be marked complete only after they
have been tested.

## Scope boundaries

Cowrie SSH is the first honeypot.

HTTP honeypot is a later extension.

Python log parsing and AI/ML classification are handled by other
team members. Flask and ELK are handled by the backend member.


## Cowrie Log Sanitization

The project includes a Python utility to create sanitized
copies of Cowrie JSON event logs before sharing sample data.

### Script

`honeypot/scripts/sanitize_logs.py`

### Features

- Recursively redacts sensitive JSON fields.
- Redacts usernames and passwords.
- Redacts credentials embedded in login messages.
- Redacts IP addresses, UUIDs and session identifiers.
- Redacts TTY log paths and identifiers.
- Preserves only explicitly approved test commands.
- Rejects malformed JSON records.
- Prevents source-file overwriting.
- Uses a temporary output file and replaces the
  destination only after successful processing.

### Usage

Run from the project root:

```bash
python3 honeypot/scripts/sanitize_logs.py
```

Optional source and destination:

```bash
python3 honeypot/scripts/sanitize_logs.py \
  /path/to/cowrie.json \
  /path/to/sanitized/cowrie_sample.json
```

### Validation

```bash
python3 honeypot/scripts/validate_logs.py \
  /path/to/sanitized
```

### Automated Tests

Run the sanitizer unit tests from the project root:

```bash
python3 -m unittest discover -s honeypot/tests -v
```

The tests cover recursive redaction, command filtering, malformed
input handling, source-file protection and output preservation.

Always inspect sanitized output manually before sharing.
Do not commit raw Cowrie logs, passwords, session data
or private backups.
