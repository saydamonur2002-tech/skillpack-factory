#!/bin/sh
# Muhur denetimi: onaylanan dosyalar onaydan sonra degistiyse muhur bozulur.
cd "$(dirname "$0")" && sha256sum -c ONAY.sha256 && echo "MUHUR SAGLAM" || { echo "MUHUR BOZUK: onayli dosya degismis"; exit 1; }
