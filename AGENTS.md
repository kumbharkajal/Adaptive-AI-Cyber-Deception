
# Project instructions — Honeypot Infrastructure

## Project identity
Project: Adaptive AI-Driven Cyber Deception & Attack Campaign Intelligence.

## My fixed responsibility
Member 1 — Honeypot Infrastructure.

My responsibility must not be changed to another module.

## My objective
1. Set up Ubuntu WSL2.
2. Configure Docker Desktop.
3. Deploy Cowrie SSH honeypot.
4. Keep the initial deployment isolated and local.
5. Perform controlled SSH test interactions.
6. Verify Cowrie JSON logs.
7. Preserve logs and configuration.
8. Document setup, testing and troubleshooting.
9. Prepare a sanitized log handoff for the team.

## Fixed architecture
- Cowrie SSH is the first honeypot.
- HTTP honeypot is a later extension.
- Python log parsing and AI/ML belong to other team members.
- Flask and ELK belong to the backend member.
- Do not introduce Streamlit.
- Do not change the approved project title.

## Environment
- Windows host.
- Ubuntu WSL2.
- Docker Desktop with WSL integration.
- GitHub private repository.
- Project files and Docker data should be on D: where possible.

## Safety requirements
- Initial Cowrie port binding must use localhost.
- Never expose Cowrie publicly.
- Never use real passwords or credentials.
- Never execute captured malware.
- Never change production firewall settings.
- Never delete user data or logs without approval.
- Never commit tokens, passwords, private keys or secrets.
- Do not run destructive commands without explicit approval.

## Working procedure
1. Inspect the existing environment before changes.
2. Read the official documentation for unfamiliar commands.
3. Present a plan before significant changes.
4. Explain important commands and their purpose.
5. Check prerequisites before proceeding.
6. Run a verification after every implementation phase.
7. Diagnose actual errors rather than guessing.
8. Do not reinstall everything as the first troubleshooting step.
9. Keep all changes inside the honeypot module unless necessary.
10. Update honeypot/README.md with verified steps.
11. Do not report unverified work as completed.
12. Ask for approval before security-sensitive or destructive actions.

## Acceptance criteria
- WSL2 Ubuntu works.
- Docker works inside Ubuntu.
- Cowrie container starts.
- Local SSH test succeeds.
- Cowrie records the test.
- JSON event logs are verified.
- Logs persist after container restart.
- Documentation is complete.
- Sanitized sample events are available to teammates.
