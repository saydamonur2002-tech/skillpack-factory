#!/bin/bash
# DEMO.md "Kurulum", "İlk senaryo", "Bütün senaryolar" ve "Sürüm" bölümleri, yazıldığı gibi.
set -x
cd /home
git clone https://github.com/saydamonur2002-tech/skillpack-factory
cd skillpack-factory
git checkout f11-prototip      # main'e birleşene kadar
cd chain
uv venv --python python3.12 /home/py312
uv pip install --python /home/py312/bin/python --require-hashes --no-deps -r requirements-runtime.txt
export PY=/home/py312/bin/python
$PY demo/demo.py doktor
$PY demo/demo.py calistir aylik-satis
$PY demo/demo.py liste
$PY demo/demo.py calistir --hepsi
$PY demo/demo.py surum > /home/claude/f11-temiz-log/surum.json
git rev-parse HEAD
