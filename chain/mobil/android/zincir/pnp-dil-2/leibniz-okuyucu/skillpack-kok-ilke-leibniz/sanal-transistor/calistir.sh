#!/bin/sh
# SANAL-TRANSISTOR skillpack calistiricisi. Baglayici: paket.json. Iki parca: baglanti (teller) ve transistor (durum).
#   sh calistir.sh derle
#   sh calistir.sh cevir <devre.bag> <devre.bin> [kopya]            baglanti: yazili devre kalip olur, kopya kez klonlanir
#   sh calistir.sh tablo <tablo.txt> <girdi.bin> <beklenen.bin>     baglanti: "010110 1" tablosundan serit dosyalari
#   sh calistir.sh toplayici <w> <kopya> <serit> <tohum> <devre.bin> <girdi.bin> <beklenen.bin>
#   sh calistir.sh toplayici-tablo <w> <p> <kopya> <serit> <tohum> <devre.bin> <girdi.bin> <beklenen.bin>   p bitlik tablo parcalari
#   sh calistir.sh calis <devre.bin> <girdi.bin> [beklenen.bin] [-c cekirdek] [-p azami_tur]   transistor
# Derlenen programlar $CIKTI (varsayilan cikti/) altina konur.
set -e
D="$(cd "$(dirname "$0")" && pwd)"; CC=${CC:-gcc}; C=${CIKTI:-$D/cikti}; mkdir -p "$C"
case "$1" in
 derle) $CC -O2 -o "$C/bag" "$D/baglanti/bag.c"
        $CC -O3 -march=native -mprefer-vector-width=512 -pthread -o "$C/sanal" "$D/transistor/sanal.c" ;;
 cevir|tablo|toplayici|toplayici-tablo) "$C/bag" "$@" ;;
 calis) shift; "$C/sanal" "$@" ;;
 *) sed -n '2,10p' "$0"; exit 1 ;;
esac
