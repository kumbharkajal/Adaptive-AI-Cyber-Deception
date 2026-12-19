# Cowrie JSON Field Dictionary

## Project
Adaptive AI-Driven Cyber Deception & Attack Campaign Intelligence

## Responsibility
Member 2 — Attack Simulation & Log Collection

## 1. Purpose

This document describes the fields observed in the sanitized Cowrie JSON sample. It helps Members 3 and 4 understand the event structure and prepare log parsing, storage and analysis.

**Verification basis:** The dictionary is based on the sanitized sample available at `honeypot/samples/cowrie_sample.json`. Redacted values are identified separately because their original values and types cannot always be verified.

## 2. Observed JSON Fields

| Field | Meaning | Observed data type / status |
|---|---|---|
| timestamp | Date and time when the event occurred | String (ISO 8601 UTC) |
| eventid | Type of Cowrie event | String |
| message | Human-readable event description | String (may be empty) |
| protocol | Network protocol | String |
| src_ip | Source IP address | Redacted |
| src_port | Source port | Redacted; original type unverified |
| dst_ip | Destination IP address | Redacted |
| dst_port | Destination port | Redacted; original type unverified |
| username | Username used during authentication | Redacted |
| password | Password supplied during authentication | Redacted |
| session | Session identifier | Redacted |
| sensor | Honeypot sensor identifier | Redacted |
| uuid | Unique event identifier | Redacted |
| input | Command or input entered in the simulated shell | String |
| version | Client version information | String |
| arch | Client architecture information | String |
| hassh | SSH client fingerprint | String |
| hasshAlgorithms | SSH algorithm information | String |
| kexAlgs | Key-exchange algorithms | Array of strings |
| keyAlgs | Key algorithms | Array of strings |
| encCS | Encryption algorithms | Array of strings |
| macCS | Message authentication algorithms | Array of strings |
| compCS | Compression algorithms | Array of strings |
| langCS | Language information | Array of strings |
| width | Terminal width | Integer |
| height | Terminal height | Integer |
| size | Size-related event value | Integer |
| duration_ms | Session duration in milliseconds | Integer |
| duplicate | Duplicate-event indicator | Boolean |
| name | Variable or environment name | String |
| value | Variable or environment value | String |
| ttylog | Terminal log reference | Redacted |
| shasum | File hash/reference value | Redacted |

**Note:** Some fields are event-specific and do not appear in every record. Redacted placeholders must not be treated as actual IP addresses, ports, usernames or session identifiers.

## 3. Observed Event Types

The sanitized sample contains 37 JSON event records.

| Event type | Number of records | Meaning |
|---|---:|---|
| cowrie.session.connect | 3 | New SSH session connection |
| cowrie.client.version | 3 | Client version information |
| cowrie.client.kex | 3 | SSH key-exchange information |
| cowrie.login.success | 3 | Successful authentication |
| cowrie.client.size | 3 | Terminal size information |
| cowrie.client.var | 3 | Client variable information |
| cowrie.session.params | 3 | Session parameter information |
| cowrie.command.input | 10 | Command entered by the client |
| cowrie.log.closed | 3 | Session logging closed |
| cowrie.session.closed | 3 | Session ended |

**Important observations:**
- Three successful login events are present.
- No `cowrie.login.failed` event appears in this sample.
- Ten command-input events are present.
- Session connection and closure events are represented.
- The sample includes commands such as `whoami`, `pwd`, `ls`, `uname -a` and `exit`.
- One command is represented by `[REDACTED_COMMAND]`.

## 4. Data Handling Notes

1. Cowrie logs use JSON Lines format, with one JSON object per line.
2. Each event has its own event type and may contain different fields.
3. The `eventid` field identifies the event type.
4. The `timestamp` field records the event time in ISO 8601 UTC format.
5. Some values in the shared sample have been redacted for safety.
6. Redacted values are not the same as missing or null values.
7. Session identifiers are redacted, preventing reliable correlation of events by session in the shared sample.
8. Empty strings, such as an empty `message`, should be handled separately from missing fields.
9. Original source logs must remain unchanged.
10. Shared samples must be sanitized and reviewed before publication.

## 5. Parser Requirements for Members 3 and 4

- Read JSON Lines records individually.
- Parse `timestamp` and `eventid`.
- Extract network information when available.
- Extract command information from the `input` field.
- Preserve event-specific fields.
- Handle missing, empty and redacted values safely.
- Preserve arrays, strings, integers and boolean values using their correct types.
- Do not assume that every event contains every field.
- Do not interpret redacted placeholders as actual source values.
- Use the sanitized sample for shared development and parser testing.
- Keep the original event records unchanged during ingestion.

## 6. Verification Status

| Item | Status |
|---|---|
| Initial field documentation | Completed |
| Sanitized sample obtained | Completed |
| Actual event types inspected | Completed |
| Observed event counts recorded | Completed |
| Field types identified where possible | Completed |
| Redacted fields identified | Completed |
| Session-level correlation | Limited due to redaction |
| Failed-login event verification | Not observed in this sample |
| Parser validation | Pending implementation and testing |

## 7. Handoff Information

**For Member 3 — Analysis and Intelligence**
- Event types and their observed counts.
- Command-input field: `input`.
- Timestamp field: `timestamp`.
- Session identifiers are redacted, limiting session-level analysis.
- No failed-login event is present in the shared sample.

**For Member 4 — Backend and ELK Integration**
- Input format: JSON Lines.
- Event discriminator: `eventid`.
- Timestamp field: `timestamp`.
- Command field: `input`.
- Preserve event-specific fields and their data types.
- Handle redacted and empty values safely.
- Confirm the final Elasticsearch index and timestamp mapping with the backend implementation.