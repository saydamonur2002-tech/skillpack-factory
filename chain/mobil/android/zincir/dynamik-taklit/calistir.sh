#!/bin/sh
# DYNAMIK TAKLIT calistiricisi. Baglayici: paket.json. 17 parca yan yana, ayri girisle; aralarinda mesaj yok.
# kok-ilke bir parcadir: yerinde (../skillpack-kok-ilke), kopyalanmaz, dosyalarina yazilmaz. KOK_ILKE ile baska yer verilebilir.
#   sh calistir.sh derle                    17 parcanin hepsini kendi calistir.sh'iyle derler (CIKTI/<parca>/)
#   sh calistir.sh en <parca> < sualler     15 kural parcasindan birine Ingilizce sual; "K <bicim> = <sonuc>" ya da "B <neden>"
#   sh calistir.sh test <parca>             kural parcasini kendi test suallerine (sonuc/test/<parca>/sualler.txt) sorar
#   sh calistir.sh kok-ilke <komut> ...     kok-ilke'nin kendi calistir.sh'i, CIKTI/kok-ilke/ ile (muhur, kok-test, ilke-olc, transistor-olc ...)
#   sh calistir.sh leibniz <dosya> <komut> [dil] [yalin|ad+rol]   leibniz'in kendi calistir.sh'i; girdi leibniz/<dosya>; kip yoksa ad, ad+rol kapali kural
#   sh calistir.sh hepsi                    paket.json tek_giris: butun komutlar birlikte baslar (ayri surecler, her birinin ici sirali), ciktilar CIKTI/hepsi/
set -e
cd "$(dirname "$0")"; C=${CIKTI:-cikti}; mkdir -p "$C"; C="$(cd "$C" && pwd)"
K=${KOK_ILKE:-../skillpack-kok-ilke}; K="$(cd "$K" && pwd)"
case "$1" in
 derle) CIKTI="$C/kok-ilke" sh "$K/calistir.sh" derle
        for p in $(sed -n 's/^  {"ad": "\([^"]*\)", "klasor": "\1".*/\1/p' paket.json); do CIKTI="$C/$p" sh "$p/calistir.sh" derle; done ;;
 en)    CIKTI="$C/$2" sh "$2/calistir.sh" en ;;
 test)  CIKTI="$C/$2" sh "$2/calistir.sh" en < "sonuc/test/$2/sualler.txt" ;;
 leibniz) f=$2; shift 2; CIKTI="$C/leibniz" sh leibniz/calistir.sh "$@" < "leibniz/$f" ;;
 kok-ilke) shift; CIKTI="$C/kok-ilke" sh "$K/calistir.sh" "$@" ;;
 hepsi) mkdir -p "$C/hepsi"; sed -n "/\"baslatir\"/,/\]/p" paket.json | grep -o -E "\"(test|kok-ilke|leibniz) [^\"]*\"" | tr -d "\"" | {
        n=0; while read k; do n=$((n+1)); CIKTI="$C" KOK_ILKE="$K" sh "$(basename "$0")" $k > "$C/hepsi/$n.txt" 2>&1 & echo "$n: $k"; done; wait; } ;;
 *) sed -n '2,10p' "$0"; exit 1 ;;
esac
