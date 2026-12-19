# Scenario-to-Event Mapping

## Sample summary
- Source: honeypot/samples/cowrie_sample.json
- Total records: 37
- Valid JSON records: 37
- Invalid records: 0
- Time range: 2026-12-14 15:05:29.664469 UTC to 15:13:44.942345 UTC

## Scenario evidence

| ID | Scenario | Expected event | Observed evidence | Status |
|---|---|---|---|---|
| T01 | Failed SSH login | cowrie.login.failed | No failed-login event found | Not observed |
| T02 | Successful SSH login | cowrie.login.success | 3 events | Observed |
| T03 | Harmless commands | cowrie.command.input | 10 events, including whoami, pwd, ls, uname -a and exit | Observed |
| T04 | Session activity | cowrie.session.connect, cowrie.session.closed | 3 connection events and 3 closure events | Observed |

## Event counts

| Event type | Count |
|---|---:|
| cowrie.session.connect | 3 |
| cowrie.client.version | 3 |
| cowrie.client.kex | 3 |
| cowrie.login.success | 3 |
| cowrie.client.size | 3 |
| cowrie.client.var | 3 |
| cowrie.session.params | 3 |
| cowrie.command.input | 10 |
| cowrie.log.closed | 3 |
| cowrie.session.closed | 3 |
| **Total** | **37** |

## Evidence limitations
- The available sample is sanitized, not the original raw Cowrie log.
- Session identifiers are redacted, preventing exact command-to-session correlation.
- No failed-login event was present in this sample.
- The sample does not independently establish who executed each test or its exact test schedule.
