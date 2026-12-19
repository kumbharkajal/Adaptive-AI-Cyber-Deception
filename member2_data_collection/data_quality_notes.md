# Data Quality Notes

## Validation
- Total records: 37
- Valid JSON objects: 37
- Invalid records: 0
- Timestamp range: 2026-12-14T15:05:29.664469Z to 2026-12-14T15:13:44.942345Z
- Timestamps use UTC ISO 8601 format.

## Observed limitations
1. No cowrie.login.failed event was found.
2. Session IDs, IP addresses, ports, UUIDs, usernames and other sensitive fields are redacted.
3. Redacted session IDs prevent reliable cross-event session correlation.
4. One command input is represented as [REDACTED_COMMAND].
5. Empty message strings occur and should not automatically be treated as missing records.
6. The duplicate field was not sufficient to establish duplicate records; a separate duplicate analysis is required.
7. The available repository sample is sanitized. Original raw log verification remains unconfirmed.

## Parser recommendations
- Parse each non-empty JSON line independently.
- Use eventid to identify event types.
- Parse timestamp as a UTC date-time.
- Preserve numeric, boolean, string and array types.
- Treat redaction placeholders as sanitized values, not actual IP addresses or identifiers.
- Do not infer failed logins or missing events from this sample.
