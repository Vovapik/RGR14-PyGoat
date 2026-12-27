#!/bin/sh
set -eu
for d in before after; do
    mkdir -p "$1/$d"
    setfiles="pygoat/wsgi.py pygoat/snapshot.py"
    if [ "$d" = after ]; then setfiles="$setfiles pygoat/profile.py pygoat/lab_settings.py"; fi
    bandit -q -f json $setfiles > "$1/$d/bandit.json" || test $? = 1
    detect-secrets scan --all-files $setfiles > "$1/$d/secrets.json"
done
