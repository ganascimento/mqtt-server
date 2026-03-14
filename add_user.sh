#!/usr/bin/env bash
set -euo pipefail

PASSWD_FILE="${MQTT_PASSWD_FILE:-passwd}"

usage() {
    echo "Usage: $0 <username> <password>"
    exit 1
}

[ $# -ne 2 ] && usage

USERNAME="$1"
PASSWORD="$2"

# Resolve Python: prefer .venv (where passlib is installed)
if [ -x ".venv/bin/python3" ]; then
    PYTHON=".venv/bin/python3"
else
    PYTHON="python3"
fi

HASH=$("$PYTHON" -c "from passlib.hash import sha512_crypt; print(sha512_crypt.hash('$PASSWORD'))")

if [ -f "$PASSWD_FILE" ] && grep -q "^${USERNAME}:" "$PASSWD_FILE"; then
    echo "Error: user '${USERNAME}' already exists in ${PASSWD_FILE}."
    exit 1
fi

echo "${USERNAME}:${HASH}" >> "$PASSWD_FILE"
echo "User '${USERNAME}' added to ${PASSWD_FILE}."
