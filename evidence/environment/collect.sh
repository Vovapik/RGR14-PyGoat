set -eu
docker image inspect rgr14-full-local --format '{{.Id}}' > evidence/environment/image.txt
docker run --rm --network none --read-only --cap-drop ALL --security-opt no-new-privileges rgr14-full-local pip freeze --disable-pip-version-check > evidence/environment/freeze.txt
.venv14/bin/python evidence/environment/capture.py
