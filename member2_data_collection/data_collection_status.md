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
- Original log path documented by Member 1: `/data/log/cowrie/cowrie.json`
- Collected log destination documented by Member 1: `/mnt/d/CyberDeception/HoneypotLogs/cowrie/cowrie.json`

**Note:** The above infrastructure details are documented by Member 1 and have not been independently verified on the Member 2 machine.

## 2. Test Scenarios

| Scenario | Description | Observation in Shared Sample | Status |
|---|---|---|---|
| T01 | Failed SSH login | No failed-login event found | Not observed |
| T02 | Successful test login | 3 successful-login events found | Observed in sample |
| T03 | Harmless shell commands | 10 command-input events found | Observed in sample |
| T04 | SSH session closure | 3 session-closed events found | Observed in sample |

**Note:** Observing events in the shared sample does not independently confirm who executed the tests or when each scenario was performed.

## 3. Log Collection and Inspection

- Collection script: Available in Member 1's branch.
- JSON validation script: Available in Member 1's branch.
- Sanitization script: Available in Member 1's branch.
- Sanitized sample received: Completed.
- Sample location: `honeypot/samples/cowrie_sample.json`
- Sample format: JSON Lines.
- Sample size: 37 event records.
- Event types and counts inspected: Completed.
- Observed field names and data types documented: Completed.
- Redacted fields and data-quality limitations documented: Completed.
- Independent inspection of original unsanitized logs: Not performed.
- Actual validator execution by Member 2: Pending.

## 4. Observations from the Sample

The shared sample contains:

- 3 successful-login events.
- 10 command-input events.
- 3 session-connection events.
- 3 session-closure events.
- 3 log-closure events.
- Additional SSH client and session information events.

Important limitations:

- No failed-login event appears in the sample.
- Session identifiers and network information are redacted.
- Reliable session-level correlation is therefore limited.
- One command input is redacted.
- Full duplicate analysis and validator execution are pending.

## 5. Reported Infrastructure Results

Member 1's documentation reports:

- Cowrie container running.
- Persistent volume available.
- Controlled SSH interaction generated events.
- 20 JSON records validated with zero invalid records.
- Log collection completed.

These are results reported by Member 1. They have not been independently reproduced or verified by Member 2.

**Important:** The reported 20-record validation result and the 37-record shared sample are separate pieces of evidence. They should not be treated as the same validation run.

## 6. Completed Member 2 Work

1. Prepared the test-scenario checklist.
2. Prepared the Cowrie JSON field dictionary.
3. Prepared the scenario-to-event mapping.
4. Prepared data-quality notes.
5. Prepared parser input specifications.
6. Obtained the sanitized Cowrie sample from the project repository.
7. Inspected the 37 event records.
8. Recorded observed event types and counts.
9. Documented redacted fields and analysis limitations.
10. Prepared documentation for the Member 3 and Member 4 handoff.

## 7. Pending Work

1. Independently verify test execution details and timestamps.
2. Obtain additional approved records if failed-login analysis is required.
3. Execute JSON validation against the shared sample.
4. Complete duplicate-event analysis.
5. Complete manual sanitization review.
6. Share the final sample and parser requirements with Members 3 and 4.
7. Update documentation if additional verified records become available.

## 8. Current Status

**Documentation:** Prepared and updated based on the available sanitized sample.

**Sample inspection:** Completed for the shared 37-record sample.

**Original log verification:** Pending.

**Independent test execution verification:** Pending.

**Parser and validation testing:** Pending.

**Member 3 and Member 4 handoff:** Documentation and sample prepared; final handoff confirmation pending.