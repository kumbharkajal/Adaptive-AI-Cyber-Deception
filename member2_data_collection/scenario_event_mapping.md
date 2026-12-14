# Scenario-to-Event Mapping

## Project
Adaptive AI-Driven Cyber Deception & Attack Campaign Intelligence

## Responsibility
Member 2 — Attack Simulation & Log Collection

## 1. Purpose

This document maps controlled SSH test scenarios to the expected Cowrie JSON events. It helps verify whether the honeypot records the activities performed during testing.

## 2. Scenario Mapping

| Scenario ID | Test Scenario | Expected Cowrie Event | Expected Information |
|---|---|---|---|
| T01 | Failed SSH login using dummy credentials | cowrie.login.failed | Timestamp, event type, username and source IP, if available |
| T02 | Successful test login, if configured | cowrie.login.success | Timestamp, event type, username and session ID |
| T03 | Execute harmless commands such as whoami, pwd and ls | cowrie.command.input | Timestamp, event type, session ID and command input |
| T04 | Exit the simulated SSH session | cowrie.session.closed | Timestamp, event type and session ID |

## 3. Test Execution Record

| Scenario ID | Execution Status | Actual Event Observed | Notes |
|---|---|---|---|
| T01 | Pending | Pending | Awaiting controlled test |
| T02 | Pending | Pending | Depends on login configuration |
| T03 | Pending | Pending | Awaiting controlled test |
| T04 | Pending | Pending | Awaiting controlled test |

## 4. Verification Procedure

1. Execute the approved test inside the isolated Cowrie environment.
2. Record the test date and time.
3. Collect the original Cowrie JSON log.
4. Identify events corresponding to the test.
5. Compare actual events with expected events.
6. Record missing or unexpected events.

## 5. Important Notes

- These are expected mappings, not confirmed observations.
- A single test may generate multiple Cowrie events.
- Events must be matched using timestamps and session identifiers where available.
- Successful login testing is optional and depends on the configured environment.
- No tests should be performed against external systems.
- Actual results must be updated only after examining captured logs.

## 6. Current Status

Scenario documentation: Prepared.

Scenario execution: Pending.

Actual event mapping: Pending captured Cowrie logs.
