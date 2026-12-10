
#!/usr/bin/env bash

set -euo pipefail

CONTAINER="cowrie"
VOLUME="cowrie-var"
PORT="2222"

echo "======================================"
echo " HONEYPOT INFRASTRUCTURE VERIFICATION"
echo "======================================"

echo
echo "[1] Checking Docker..."

if ! docker info >/dev/null 2>&1; then
    echo "ERROR: Docker is not running or unavailable."
    exit 1
fi

echo "PASS: Docker is available."

echo
echo "[2] Checking Cowrie container..."

if ! docker ps --format '{{.Names}}' | grep -qx "$CONTAINER"; then
    echo "ERROR: Cowrie container is not running."
    docker ps -a --filter "name=^/${CONTAINER}$"
    exit 1
fi

echo "PASS: Cowrie container is running."

echo
echo "[3] Checking persistent volume..."

if ! docker volume inspect "$VOLUME" >/dev/null 2>&1; then
    echo "ERROR: Persistent volume is missing."
    exit 1
fi

echo "PASS: Persistent volume exists."

echo
echo "[4] Checking localhost-only port binding..."

BINDING="$(docker inspect "$CONTAINER" \
    --format '{{range (index .HostConfig.PortBindings "2222/tcp")}}{{.HostIp}}:{{.HostPort}}{{end}}')"

if [[ "$BINDING" != "127.0.0.1:${PORT}" ]]; then
    echo "ERROR: Expected 127.0.0.1:${PORT}, found '${BINDING:-no binding}'."
    exit 1
fi

echo "PASS: Cowrie is bound to localhost only."

echo
echo "[5] Checking Cowrie JSON log..."

if ! docker run --rm \
    -v "${VOLUME}:/data:ro" \
    busybox sh -c \
    'test -s /data/log/cowrie/cowrie.json'
then
    echo "ERROR: Cowrie JSON log is missing or empty."
    exit 1
fi

echo "PASS: Cowrie JSON log exists."

echo
echo "======================================"
echo " ALL INFRASTRUCTURE CHECKS PASSED"
echo "======================================"
