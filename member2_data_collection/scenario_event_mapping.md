# Scenario-to-Event Mapping

## Project
Adaptive AI-Driven Cyber Deception & Attack Campaign Intelligence

## Responsibility
Member 2 — Attack Simulation & Log Collection

## 1. Purpose

This document maps controlled SSH test scenarios to Cowrie JSON events. It records expected events and observations from the sanitized sample available at `honeypot/samples/cowrie_sample.json`.

## 2. Scenario Mapping

| Scenario ID | Test Scenario | Expected Cowrie Event | Expected Information |
|---|---|---|---|
| T01 | Failed SSH login using dummy credentials | cowrie.login.failed | Timestamp, username and source IP, if available |
| T02 | Successful test login, if configured | cowrie.login.success | Timestamp, username and session information |
| T03 | Execute harmless commands such as whoami, pwd and ls | cowrie.command.input | Timestamp, command input and session information |
| T04 | Exit the simulated SSH session | cowrie.session.closed | Timestamp and session information |

## 3. Observations from the Sanitized Sample

The shared Cowrie sample contains 37 event records.

| Scenario ID | Expected Event | Actual Observation | Observation Status |
|---|---|---|---|
| T01 | cowrie.login.failed | No failed-login event found | Not observed |
| T02 | cowrie.login.success | 3 successful-login events found | Observed in sample |
| T03 | cowrie.command.input | 10 command-input events found | Observed in sample |
| T04 | cowrie.session.closed | 3 session-closed events found | Observed in sample |

**Note:** These observations describe the available sample. They do not independently establish who executed each test or prove that each event belongs to a particular scenario.

## 4. Additional Observed Events

The sample also contains:

| Event Type | Number of Records |
|---|---:|
| cowrie.session.connect | 3 |
| cowrie.client.version | 3 |
| cowrie.client.kex | 3 |
| cowrie.client.size | 3 |
| cowrie.client.var | 3 |
| cowrie.session.params | 3 |
| cowrie.log.closed | 3 |

These events provide additional information about SSH connections, client details, session parameters and logging activity.

## 5. Verification Procedure

1. Execute only approved tests inside the isolated Cowrie environment.
2. Record the test date and time.
3. Collect the original Cowrie JSON log without modifying it.
4. Identify the corresponding event types.
5. Compare actual events with expected events.
6. Use timestamps and session identifiers for correlation when available.
7. Record missing, unexpected or redacted fields.
8. Update the execution record only when test execution is independently confirmed.

## 6. Important Notes

- The sample contains successful login events but no failed-login event.
- The sample contains harmless command-input events and session closure events.
- Session identifiers are redacted, so reliable session-level correlation is not possible using this shared sample.
- A single SSH session can generate multiple event types.
- Successful login testing depends on the honeypot configuration.
- No tests should be performed against external systems.
- Observed sample events must not be presented as personally executed tests without supporting execution records.

## 7. Current Status

| Activity | Status |
|---|---|
| Scenario documentation | Completed |
| Sanitized sample inspection | Completed |
| Expected event mapping | Completed |
