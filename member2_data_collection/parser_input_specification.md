# Parser Input Specification

## Project
Adaptive AI-Driven Cyber Deception & Attack Campaign Intelligence

## Responsibility
Member 2 — Attack Simulation & Log Collection

## 1. Purpose

This document defines the input format, observed fields and processing requirements for the Cowrie log parser and backend ingestion system.

The specification is based on the sanitized sample available at `honeypot/samples/cowrie_sample.json`.

## 2. Input Source

| Property | Value |
|---|---|
| Honeypot | Cowrie SSH |
| Log format | JSON Lines (JSONL) |
| Sample file name | cowrie_sample.json |
| Original log file name | cowrie.json |
| Original source location documented by Member 1 | /data/log/cowrie/cowrie.json |
| Collected destination documented by Member 1 | /mnt/d/CyberDeception/HoneypotLogs/cowrie/cowrie.json |
| Shared development input | Sanitized Cowrie JSON sample |
| Observed sample records | 37 |

## 3. Actual Event Structure

Each non-empty line contains one JSON event object.

The sample contains fields such as:

- `timestamp`
- `eventid`
- `message`
- `protocol`
- `input`
- `username`
- `session`
- `src_ip`
- `dst_ip`

Additional event-specific fields include SSH algorithm information, client version, terminal dimensions and session duration.

**Note:** Some fields contain redacted placeholders in the shared sample.

## 4. Observed Event Types

| Event Type | Record Count |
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

No `cowrie.login.failed` event was found in the shared sample.

## 5. Important Fields and Data Types

| Field | Purpose | Observed Type / Status |
|---|---|---|
| timestamp | Event date and time | String |
| eventid | Event classification | String |
| message | Event description | String |
| protocol | Protocol information | String |
| input | Command input | String |
| username | Login username | Redacted |
| session | Session correlation | Redacted |
| src_ip | Source address | Redacted |
| dst_ip | Destination address | Redacted |
| src_port | Source port | Redacted; original type unverified |
| dst_port | Destination port | Redacted; original type unverified |
| width | Terminal width | Integer |
| height | Terminal height | Integer |
| duration_ms | Session duration | Integer |
| duplicate | Duplicate indicator | Boolean |
| kexAlgs | Key-exchange algorithms | Array of strings |
| keyAlgs | Key algorithms | Array of strings |
| encCS | Encryption algorithms | Array of strings |
| macCS | Message authentication algorithms | Array of strings |
| compCS | Compression algorithms | Array of strings |
| langCS | Language information | Array of strings |

Other event-specific fields are documented in `json_field_dictionary.md`.

## 6. Parsing Requirements

1. Read the file line by line.
2. Parse each non-empty line as an independent JSON object.
3. Handle invalid JSON without crashing the entire pipeline.
4. Record parsing errors and their line numbers.
5. Handle missing, null, empty and redacted values separately.
6. Extract `timestamp` and `eventid` when available.
7. Extract session and network information when available.
8. Extract command input from the `input` field for command events.
9. Preserve the original event type and event-specific fields.
10. Preserve strings, arrays, integers and boolean values using their correct types.
11. Do not assume every event type contains identical fields.
12. Do not interpret redacted placeholders as actual source values.
13. Avoid silently discarding malformed records.

## 7. Elasticsearch / Logstash Considerations

For Member 4:

- Use `timestamp` as the event timestamp when valid.
- Preserve the original timestamp value.
- Map `eventid` as a keyword field.
- Map `input` and `message` as text fields where appropriate.
- Map usernames and session identifiers according to their intended use.
- Map IP addresses as IP fields only after validating their values.
- Handle missing and empty values without failing ingestion.
- Do not index redacted placeholders as genuine IP addresses.
- Preserve event-specific fields where useful.
- Avoid assuming all records have the same structure.
- Confirm the final index name and field mappings with the backend implementation.

## 8. Privacy and Security

- Preserve original Cowrie logs without modification.
- Use reviewed sanitized samples for shared development.
- Never share real credentials, tokens or sensitive identifiers.
- Do not execute captured command inputs or files.
- Keep the honeypot isolated and localhost-bound.
- Review sanitized data before sharing it with other team members.

## 9. Known Limitations

1. Session identifiers are redacted, limiting session-level correlation.
2. Network addresses and ports are redacted.
3. No failed-login event is available in the shared sample.
4. One command input is redacted.
5. The shared sample does not establish the original values or types of all redacted fields.
6. JSON validator execution against this sample is still pending.

## 10. Handoff Status

| Item | Status |
|---|---|
| Input format documented | Completed |
| Actual sanitized sample obtained | Completed |
| Event types and counts documented | Completed |
| Observed fields and types documented | Completed |
| Parsing requirements documented | Completed |
| Privacy limitations documented | Completed |
| JSON validator execution | Pending |
| Full parser testing | Pending |
| Final Elasticsearch index mapping | To be confirmed with Member 4 |
