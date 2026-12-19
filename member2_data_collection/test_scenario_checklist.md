
# Member 2 — Attack Simulation & Log Collection

## Project
Adaptive AI-Driven Cyber Deception & Attack Campaign Intelligence

## 1. Objective

The objective is to perform safe and controlled test interactions with the Cowrie SSH honeypot, collect genuine JSON log events, and prepare the data for AI/ML analysis and ELK monitoring.

All tests must be performed only on the authorised, isolated project lab.

## 2. Test Environment

| Item | Details |
|---|---|
| Honeypot | Cowrie SSH |
| Testing environment | Isolated lab network |
| Test machine | Authorised team machine |
| Log format | JSON |
| Log source | Cowrie JSON event log |
| Testing status | Pending coordination with Member 1 |

## 3. Test Scenario Checklist

### Scenario 1: Failed SSH Login

- [ ] Connect to the authorised Cowrie honeypot.
- [ ] Attempt login using an intentionally incorrect test username/password.
- [ ] Record the test timestamp.
- [ ] Check whether Cowrie records the failed login event.
- [ ] Save the corresponding original JSON event.

Expected observation:
Authentication failure information may be recorded, including username, source IP, session ID and event type where available.

### Scenario 2: Test Login (If Configured)

- [ ] Confirm test credentials with Member 1.
- [ ] Connect using the authorised test credentials.
- [ ] Record the test timestamp.
- [ ] Check whether a login success event is generated.
- [ ] Save the corresponding JSON event.

Expected observation:
A successful authentication event may be recorded with username, session ID and timestamp.

### Scenario 3: Harmless Command Execution

- [ ] Establish an authorised test session.
- [ ] Execute harmless commands such as:
  - whoami
  - pwd
  - id
  - uname -a
  - ls
- [ ] Record the commands and timestamps.
- [ ] Check whether command/input events are generated.
- [ ] Save representative JSON events.

Expected observation:
Command activity may be recorded with session ID, command/input and timestamp where supported.

### Scenario 4: Session Activity

- [ ] Establish an authorised test session.
- [ ] Perform a few harmless interactions.
- [ ] Exit the session normally.
- [ ] Record the start and end timestamps.
- [ ] Check whether session-related events are generated.
- [ ] Save the corresponding JSON events.

Expected observation:
Session information may include session ID, connection details, start/end events and duration where available.

## 4. Test Run Record

Record actual details after each test.

| Test ID | Scenario | Timestamp | Session ID | Result |
|---|---|---|---|---|
| T01 | Failed SSH Login | Pending | Pending | Not Run |
| T02 | Test Login | Pending | Pending | Not Run |
| T03 | Harmless Commands | Pending | Pending | Not Run |
| T04 | Session Activity | Pending | Pending | Not Run |

## 5. Safety Rules

1. Perform tests only on the authorised Cowrie honeypot.
2. Keep the honeypot inside the isolated lab network.
3. Do not target public IP addresses or real SSH servers.
4. Use only harmless commands.
5. Do not execute downloaded files, malware or unknown scripts.
6. Preserve original Cowrie JSON logs without modification.
7. Record actual test results; do not invent events or timestamps.

## 6. Expected Deliverables

- Test-scenario checklist.
- Genuine sample JSON events.
- Scenario-to-event mapping.
- JSON field dictionary.
- Data-quality notes.
- Parser input specification.

## 7. Current Status

Test scenario planning: Prepared.

Test execution: Pending Member 1 coordination.

JSON log collection: Pending.

Documentation: In Progress.
