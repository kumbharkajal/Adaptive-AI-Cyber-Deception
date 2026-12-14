# Cowrie Log Data Quality Notes

## Project
Adaptive AI-Driven Cyber Deception & Attack Campaign Intelligence

## Responsibility
Member 2 — Attack Simulation & Log Collection

## 1. Purpose

This document identifies potential data-quality issues in Cowrie JSON logs and provides recommendations for handling them during parsing, storage and analysis.

## 2. Data Quality Checks

| Check | Description | Current Status |
|---|---|---|
| JSON validity | Each non-empty line should contain valid JSON | Validation script available; actual result not independently checked |
| Empty records | Empty lines should be ignored | Handled by validator |
| Missing fields | Some events may not contain all fields | Actual logs pending inspection |
| Null values | Fields may contain null values | Actual logs pending inspection |
| Duplicate events | Repeated records may occur | Not yet checked |
| Timestamp format | Timestamps should be consistently parseable | Not yet checked |
| Event type | Event identifiers should be available for classification | Not yet checked |
| Sensitive information | IP addresses, credentials and session details may require protection | Sanitization script available; manual review pending |

## 3. Potential Data Quality Issues

### A. Missing Fields
Different event types may contain different fields.

**Recommendation:** Handle missing fields safely instead of assuming every event has the same structure.

### B. Invalid JSON
A malformed JSON line may cause parsing errors.

**Recommendation:** Record invalid lines and their line numbers. Do not silently discard errors.

### C. Duplicate Events
Repeated records may affect event counts and analysis.

**Recommendation:** Inspect timestamps, event identifiers and available unique identifiers before deciding whether records are duplicates.

### D. Timestamp Issues
Incorrect or inconsistent timestamps may affect event ordering and campaign analysis.

**Recommendation:** Parse timestamps consistently and preserve the original timestamp value.

### E. Sensitive Information
Logs may contain IP addresses, usernames, passwords, session identifiers or command inputs.

**Recommendation:** Review sanitized samples manually before sharing them.

## 4. Sanitization Limitations

The current sanitization script replaces selected fields, including:

- src_ip and dst_ip
- src_port and dst_port
- session
- uuid
- sensor
- ttylog

It does not automatically inspect every nested field or sensitive value inside command inputs and messages.

Manual review is required before sharing the sanitized file.

## 5. Recommendations for Data Processing

1. Preserve original Cowrie logs.
2. Use sanitized copies for shared development.
3. Validate JSON before parsing.
4. Handle missing and null fields.
5. Preserve timestamps and event identifiers.
6. Check for duplicate records.
7. Document any transformation applied to the data.
8. Do not execute commands or files captured in honeypot logs.

## 6. Current Status

- Validation script inspected.
- Sanitization script inspected.
- Actual JSON records: Pending.
- Missing-field analysis: Pending.
- Duplicate analysis: Pending.
- Timestamp verification: Pending.
- Sanitized sample review: Pending.