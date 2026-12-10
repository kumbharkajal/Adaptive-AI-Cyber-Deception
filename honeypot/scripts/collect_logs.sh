
#!/usr/bin/env bash

set -euo pipefail

CONTAINER="cowrie"
VOLUME="cowrie-var"

DEFAULT_DEST="/mnt/d/CyberDeception/HoneypotLogs"
DEST="${1:-${HONEYPOT_LOG_DEST:-$DEFAULT_DEST}}"
LOG_FILE="cowrie.json"

echo "======================================"
echo " COWRIE LOG COLLECTION"
echo "======================================"

echo
echo "[1] Checking Cowrie container..."

if ! docker ps --format '{{.Names}}' | grep -qx "$CONTAINER"; then
    echo "ERROR: Cowrie is not running."
    exit 1
fi

echo "PASS: Cowrie is running."

echo
echo "[2] Checking persistent JSON log..."

if ! docker run --rm \
    -v "${VOLUME}:/data:ro" \
    busybox sh -c \
    'test -s /data/log/cowrie/cowrie.json'
then
    echo "ERROR: Cowrie JSON log is missing or empty."
    exit 1
fi

echo "PASS: Source log is available."

echo
echo "[3] Creating destination..."

mkdir -p "$DEST/cowrie"

echo
echo "[4] Copying JSON log..."

docker run --rm \
    -v "${VOLUME}:/data:ro" \
    -v "${DEST}/cowrie:/out" \
    busybox sh -c \
    'cp /data/log/cowrie/cowrie.json /out/cowrie.json'

echo
echo "[5] Verifying copied file..."

if [[ ! -s "$DEST/cowrie/$LOG_FILE" ]]; then
    echo "ERROR: Log copy failed or the destination file is empty."
    exit 1
fi

echo "PASS: JSON log copied successfully."

echo
echo "Destination: $DEST/cowrie/$LOG_FILE"
echo "======================================"
echo " LOG COLLECTION COMPLETED"
echo "======================================"
