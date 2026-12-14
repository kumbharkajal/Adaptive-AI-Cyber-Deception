# Member 2 — Data Collection Status

## Project
Adaptive AI-Driven Cyber Deception & Attack Campaign Intelligence

## Responsibility
Member 2 — Attack Simulation & Log Collection

## 1. Environment Information

- Honeypot: Cowrie SSH
- Container: cowrie
- Docker volume: cowrie-var
- SSH port: 2222
- Host binding documented by Member 1: 127.0.0.1
- Original log: /data/log/cowrie/cowrie.json
- Collected log destination: /mnt/d/CyberDeception/HoneypotLogs/cowrie/cowrie.json

## 2. Test Scenarios

| Scenario | Description | Status |
|---|---|---|
| T01 | Failed SSH login | Pending independent verification |
| T02 | Successful test login, if configured | Pending independent verification |
| T03 | Harmless shell commands | Pending independent verification |
| T04 | SSH session closure | Pending independent verification |

## 3. Log Collection

- Collection script: Available in Member 1 branch.
- JSON validation script: Available.
- Sanitization script: Available.
- Actual original JSON records inspected by Member 2: Pending.
- Sanitized sample received and reviewed: Pending.

## 4. Reported Infrastructure Results

Member 1's README reports:
- Cowrie container running.
- Persistent volume available.
- Controlled SSH interaction generated events.
- 20 JSON records validated with zero invalid records.
- Log collection completed.

These results are documented by Member 1 and have not yet been independently verified by Member 2.

## 5. Pending Work

1. Verify test execution and timestamps.
2. Obtain original or approved sanitized Cowrie JSON samples.
3. Inspect actual event fields and data types.
4. Complete scenario-to-event mapping.
5. Check missing fields and duplicate records.
6. Review sanitization for sensitive information.
7. Share verified samples and parser requirements with Members 3 and 4.

## 6. Current Status

Documentation prepared and pushed to the member2-data-collection branch.

Actual attack simulation, log inspection and sample handoff remain pending.