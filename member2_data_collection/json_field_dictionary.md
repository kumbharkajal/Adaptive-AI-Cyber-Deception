# Cowrie JSON Field Dictionary

## Project
Adaptive AI-Driven Cyber Deception & Attack Campaign Intelligence

## Responsibility
Member 2 — Attack Simulation & Log Collection

## 1. Purpose

This document describes the expected fields in Cowrie JSON event logs. It will help Members 3 and 4 understand the event structure and prepare log parsing, storage and analysis.

**Note:** The field descriptions below are based on the documented Cowrie event format. Actual field presence and data types must be confirmed against captured project logs.

## 2. Expected JSON Fields

| Field | Expected meaning | Expected data type |
|---|---|---|
| timestamp | Date and time when the event occurred | String |
| eventid | Type of Cowrie event, such as login success or failure | String |
| src_ip | Source IP address of the connection | String |
| src_port | Source port of the connection | Integer |
| dst_ip | Destination IP address | String |
| dst_port | Destination port | Integer |
| username | Username used during login | String |
| password | Password supplied during authentication, if logged | String |
| session | Session identifier used to correlate events | String |
| input | Command or input entered during a session | String |
| sensor | Sensor or honeypot identifier | String |
| uuid | Unique event identifier, if present | String |

## 3. Important Event Types

| Event type | Meaning |
|---|---|
| cowrie.login.failed | Failed login attempt |
| cowrie.login.success | Successful login |
| cowrie.command.input | Command entered in the simulated shell |
| cowrie.session.closed | Session ended |

These are expected event examples, not confirmation that all four have been captured in our test environment.

## 4. Data Handling Notes

1. Cowrie logs use JSON Lines format, with one JSON object per line.
2. Some fields may be missing depending on the event type.
3. A field may be null or unavailable.
4. Events should be correlated using session identifiers when available.
5. Original logs must remain unchanged.
6. Shared samples should be sanitized and manually reviewed.
7. Sanitization of session identifiers affects session-level correlation.

## 5. Parser Requirements for Members 3 and 4

- Read JSON Lines records individually.
- Parse the timestamp and event type.
- Extract source IP, username and session information when available.
- Extract command input for command events.
- Handle missing and null fields safely.
- Preserve the original event type.
- Avoid assuming that every event contains every field.
- Use sanitized samples for shared development and testing.

## 6. Verification Status

- Field definitions: Initial documentation prepared.
- Actual field presence: Pending captured JSON inspection.
- Data types: Pending confirmation against actual records.
- Missing fields: Pending log analysis.
- Representative event samples: Pending sanitized log handoff.
