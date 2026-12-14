# Parser Input Specification

## Project
Adaptive AI-Driven Cyber Deception & Attack Campaign Intelligence

## Responsibility
Member 2 — Attack Simulation & Log Collection

## 1. Purpose

This document defines the expected input format and basic processing requirements for the Cowrie log parser and backend ingestion system.

## 2. Input Source

| Property | Expected Value |
|---|---|
| Honeypot | Cowrie SSH |
| Log format | JSON Lines (JSONL) |
| File name | cowrie.json |
| Source location inside Docker volume | /data/log/cowrie/cowrie.json |
| Collected destination | /mnt/d/CyberDeception/HoneypotLogs/cowrie/cowrie.json |
| Shared development input | Sanitized JSON sample |

## 3. Expected Event Structure

Each non-empty line should contain one JSON object.

Example structure (illustrative only):

    {
      "timestamp": "2026-12-14T10:00:00.000Z",
      "eventid": "cowrie.login.failed",
      "src_ip": "REDACTED",
      "username": "root",
      "session": "REDACTED"
    }

This is a sample structure, not an actual captured project record.

## 4. Important Fields

| Field | Purpose |
|---|---|
| timestamp | Event date and time |
| eventid | Event classification |
| src_ip | Source address, if available |
| username | Login username, if available |
| session | Session correlation, if available |
| input | Command input, if available |
| src_port | Source port, if available |
| dst_port | Destination port, if available |

## 5. Parsing Requirements

1. Read the file line by line.
2. Parse each line as an independent JSON object.
3. Handle invalid JSON without crashing the entire pipeline.
4. Handle missing and null fields.
5. Extract timestamp and eventid when available.
6. Extract session and source information when available.
7. Extract command input for relevant events.
8. Preserve the original event type.
9. Keep track of parsing errors.
10. Do not assume all event types contain identical fields.

## 6. Elasticsearch / Logstash Considerations

For Member 4:

- Use the timestamp field as the event time when valid.
- Keep the original event timestamp available.
- Map eventid as a keyword field.
- Map usernames and session identifiers according to their intended use.
- Treat IP addresses as IP fields only when they contain valid IP values.
- Handle missing values without failing ingestion.
- Avoid treating sanitized placeholders as genuine IP addresses.
- Confirm the final index name and field mappings with the backend implementation.

## 7. Privacy and Security

- Preserve the original log file.
- Use reviewed sanitized samples for shared development.
- Never share real credentials or tokens.
- Do not execute captured command inputs.
- Keep the honeypot isolated and localhost-bound.

## 8. Handoff Status

- Input format documented.
- Expected fields documented.
- Parsing requirements documented.
- Actual sample records: Pending.
- Final field types: Pending actual log inspection.
- Elasticsearch index mapping: To be confirmed with Member 4.