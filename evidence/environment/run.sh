#!/bin/bash
set -eu
cd "$(dirname "$0")/../.."
case "$1" in before|after) ;; *) exit 2;; esac
case "${2:-regression}" in regression|additional) ;; *) exit 2;; esac
exec docker run --rm --network none --read-only --cap-drop ALL --security-opt no-new-privileges --pids-limit 128 --memory 768m --tmpfs /tmp:rw,nosuid,nodev,noexec,size=128m -v "$PWD/PyGoat-full:/app:ro" -v "$PWD/evidence/tests:/tests:ro" -v "$PWD/evidence/patches:/policy:ro" -e PYTHONPATH=/app:/tests:/policy -e STAGE="$1" rgr14-full-local python -u /tests/"${2:-regression}".py
