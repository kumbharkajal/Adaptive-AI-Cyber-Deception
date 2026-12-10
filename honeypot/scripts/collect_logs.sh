#!/usr/bin/env bash

set -euo pipefail

DEST="/mnt/d/CyberDeception/HoneypotLogs"

mkdir -p "$DEST"

if ! docker ps --format '{{.Names}}' | grep -qx cowrie; then
    echo "Cowrie is not running. Start it before collecting logs."
    exit 1
fi

docker cp \
  cowrie:/cowrie/cowrie-git/var/log/cowrie \
  "$DEST/"

echo "Log collection completed."
echo "Destination: $DEST/cowrie"
