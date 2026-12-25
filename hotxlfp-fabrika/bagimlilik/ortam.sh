#!/bin/sh
# İşçi ortamını yalnız bu klasörden, ağsız ve özetleri denetleyerek kurar.
# Kullanım: sh ortam.sh <python3.12 sanal ortamının python'u>
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
unshare --net -- uv pip install --python "$1" --offline --no-index --no-deps --require-hashes --find-links . -r requirements.txt
