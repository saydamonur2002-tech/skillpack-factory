#!/bin/bash
# F0 kurulum kronometresi: DEMO.md Kurulum + İlk senaryo, yazıldığı gibi (f11-prototip checkout satırı hariç: main'e birleşti).
# Kullanım: kurulum.sh <hedef-dizin-adi> <venv-yolu> [dal]   (dal: main'e birleşmemiş bir dalı ölçmek için)
set -u
HEDEF=$1; VENV=$2; DAL=${3:-}
t() { date -u +%s.%N; }
adim() { local ad=$1; shift; local b=$(t); echo "+ [$ad] $*"; "$@"; local rc=$?; local s=$(t); printf 'ADIM %s rc=%d sure_s=%.3f\n' "$ad" $rc "$(echo "$s - $b" | bc)"; return $rc; }
T0=$(t); echo "BASLA $(date -u +%FT%TZ)"
cd /home
adim klon git clone -q ${DAL:+--branch "$DAL"} https://github.com/saydamonur2002-tech/skillpack-factory "$HEDEF" || exit 1
cd "$HEDEF/chain"
adim venv uv venv -q --python python3.12 "$VENV" || exit 1
adim bagimlilik uv pip install -q --python "$VENV/bin/python" --require-hashes --no-deps -r requirements-runtime.txt || exit 1
PY=$VENV/bin/python
adim doktor $PY demo/demo.py doktor || exit 1
adim ilk_senaryo $PY demo/demo.py calistir aylik-satis --cikti /home/claude/w/demo-cikti-$(basename $HEDEF) || exit 1
T1=$(t)
printf 'TOPLAM sure_s=%.3f (hedef <= 1800)\n' "$(echo "$T1 - $T0" | bc)"
echo "COMMIT $(git rev-parse HEAD)"
