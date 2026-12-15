# Cowrie Log Data Quality Notes

## Project
Adaptive AI-Driven Cyber Deception & Attack Campaign Intelligence

## Responsibility
Member 2 — Attack Simulation & Log Collection

## 1. Purpose

This document identifies data-quality observations and potential issues in the sanitized Cowrie JSON sample. It provides recommendations for handling these issues during parsing, storage and analysis.

**Sample inspected:** `honeypot/samples/cowrie_sample.json`

## 2. Data Quality Checks

| Check | Description | Current Status |
|---|---|---|
| JSON format | Records are stored as JSON objects, one per line | Format observed |
| JSON validity | Each record should contain valid JSON | Actual validator result pending |
| Empty records | Empty lines should be identified | Not independently verified |
| Missing fields | Different event types may contain different fields | Event-specific fields observed |
| Null values | Fields may contain null values | No general conclusion established |
| Duplicate events | Repeated records should be investigated | Duplicate field observed; full duplicate analysis pending |
| Timestamp format | Timestamps should be consistently parseable | ISO 8601 UTC timestamps observed |
| Event type | Event identifiers should be available | Verified; multiple event types observed |
| Sensitive information | Sensitive fields should be sanitized before sharing | Redacted values observed; manual review still required |

## 3. Observed Data Quality Issues

### A. Redacted Fields

The shared sample contains redacted values for fields such as:

- Source and destination IP addresses.
- Source and destination ports.
- Session identifiers.
- Usernames and passwords.
- Sensor and UUID identifiers.
- Terminal log references and hash values.

**Impact:** Original values cannot be used for detailed network analysis or reliable session correlation.

**Recommendation:** Preserve redaction in shared samples and use authorized original logs only within the isolated project environment.

### B. Session Correlation Limitations

Session identifiers are redacted in the shared sample.

**Impact:** Events cannot be reliably grouped into individual sessions using the shared session identifier.

**Recommendation:** Retain consistent session identifiers in authorized internal analysis data, while keeping shared samples sanitized.

### C. Missing Event Types

The sample contains three successful-login events but no failed-login event.

**Impact:** Failed authentication behaviour cannot be analysed using this sample.

**Recommendation:** Collect a separately approved failed-login test record if this scenario is required.

### D. Event-Specific Fields

Different event types contain different fields. For example, command events contain an `input` field, while SSH key-exchange events contain algorithm-related fields.

**Impact:** Assuming that every event has identical fields may cause parsing errors.

**Recommendation:** Use event-specific parsing and handle missing fields safely.

### E. Redacted Command Input

One command is represented as `[REDACTED_COMMAND]`.

**Impact:** The original command cannot be examined.

**Recommendation:** Treat redacted command content as unavailable rather than interpreting it as an actual command.

### F. Timestamp Handling

The sample contains timestamps in ISO 8601 UTC format, using the `Z` suffix.

**Impact:** Incorrect timestamp conversion could affect event ordering.

**Recommendation:** Parse timestamps consistently and preserve the original timestamp value.

### G. Duplicate Events

The sample includes a `duplicate` field with a boolean data type.

**Impact:** The presence of this field alone does not establish that duplicate records exist.

**Recommendation:** Inspect actual values and compare event identifiers, timestamps and available unique identifiers before removing any records.

### H. Empty and Missing Values

Some records contain an empty `message` string.

**Impact:** Empty strings and absent fields may be interpreted differently during processing.

**Recommendation:** Handle empty strings, missing fields, null values and redacted placeholders separately.

## 4. Sanitization Observations and Limitations

The shared sample shows redaction of several sensitive values, including network identifiers, credentials and session-related information.

However:

- Redaction does not guarantee that every sensitive value has been removed.
- Command inputs and message text should be reviewed.
- Nested fields should also be inspected.
- Redacted values should not be treated as original data.
- The sanitization script's successful execution must be verified separately.

Manual review is required before sharing any sample.

## 5. Recommendations for Data Processing

1. Preserve original Cowrie logs without modification.
2. Use sanitized copies for shared development.
3. Validate JSON before parsing.
4. Handle missing, empty, null and redacted values separately.
5. Preserve timestamps and event identifiers.
6. Use event-specific parsing.
7. Investigate duplicates before removing records.
8. Document all sanitization and transformation steps.
9. Avoid executing commands or files captured in honeypot logs.
10. Record validation results rather than assuming validation succeeded.

## 6. Current Status

| Activity | Status |
|---|---|
| Sanitization script inspected | Completed |
| Validation script inspected | Completed |
| Sanitized JSON sample obtained | Completed |
| Event types inspected | Completed |
| Redacted fields identified | Completed |
| Timestamp format inspected | Completed |
| Missing-event observation recorded | Completed |
| Full duplicate analysis | Pending |
| JSON validator execution | Pending |
| Complete manual sanitization review | Pending |

## 7. Conclusion

The sanitized Cowrie sample provides useful information about SSH connections, successful authentication, command inputs and session closure events.

However, redacted session identifiers, unavailable network values and the absence of failed-login events limit certain types of analysis.

These limitations should be considered by Members 3 and 4 during data processing, analysis and backend integration.