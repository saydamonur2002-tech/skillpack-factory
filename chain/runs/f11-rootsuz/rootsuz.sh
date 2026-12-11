#!/bin/bash
# DEMO.md kurulumu, root olmayan bir kullanıcıyla (demokullanici), aynı adımlar.
set -x
id
cd /home/demokullanici
git clone https://github.com/saydamonur2002-tech/skillpack-factory
cd skillpack-factory && git checkout f11-prototip && cd chain
uv venv --python python3.12 /home/demokullanici/py312
uv pip install --python /home/demokullanici/py312/bin/python --require-hashes --no-deps -r requirements-runtime.txt
export PY=/home/demokullanici/py312/bin/python
$PY demo/demo.py doktor; echo "doktor çıkış $?"
$PY demo/demo.py calistir aylik-satis --cikti /home/demokullanici/demo-ilk; echo "calistir çıkış $?"
git rev-parse HEAD
