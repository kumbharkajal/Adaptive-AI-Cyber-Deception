
#!/usr/bin/env bash

set -u

echo "=================================="
echo " HONEYPOT INFRASTRUCTURE CHECK"
echo "=================================="

echo
echo "[1] Docker status"
if ! docker info >/dev/null 2>&1; then
    echo "ERROR: Docker is not available."
    exit 1
fi
echo "Docker is running."

echo
echo "[2] Cowrie container"
if ! docker ps --format '{{.Names}}' | grep -qx cowrie; then
    echo "ERROR: Cowrie container is not running."
    docker ps -a --filter name=cowrie
    exit 1
fi
echo "Cowrie container is running."

echo
echo "[3] Persistent volume"
if ! docker volume inspect cowrie-var >/dev/null 2>&1; then
    echo "ERROR: cowrie-var volume is missing."
    exit 1
fi
echo "Cowrie volume exists."

echo
echo "[4] Cowrie log files"
docker exec cowrie find \
  /cowrie/cowrie-git/var/log/cowrie \
  -maxdepth 1 -type f

echo
echo "[5] Port mapping"
docker port cowrie

echo
echo "Check completed. Review the output above."
