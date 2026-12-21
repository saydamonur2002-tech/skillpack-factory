#!/bin/sh
# ilke_test.sh — YAPISTIRICI. ilke'yi bir gorevin tablosuyla sinar ve dönütü kendisi verir.
# Yeni kural yok; yalnizca paketin var olan iki komutunu art arda cagirir:
#   1) "calistir.sh ilke <gorev> <girdi>"  -> ilke cevabi (hafiza/ilke/<gorev>.txt ile)
#   2) "calistir.sh donut <gorev> <girdi> <verilen> <1|0>" -> donut kurali:
#      cevap tablodakiyle ayniysa 1 (onay, kayit yok), degilse 0 (ret, hafizanin sonuna eklenir).
# Her soru, bir onceki retin ekledigi kayitla sorulur; test bitince ret kayitlari kalir.
# Ustaya: her ret icin bir "usta:" satiri, sonda ozet.
# Kullanim: sh baglanti/ilke_test.sh <gorev> <tablo.txt>   (tablo: ilke'nin kayit bicimi, "010110 1")
cd "$(dirname "$0")/.."
g=$1; t=$2; h="hafiza/ilke/$g.txt"
[ -f "$h" ] && [ -f "$t" ] || { echo "kullanim: ilke_test.sh <gorev> <tablo.txt>"; exit 1; }
once=$(wc -l < "$h"); soru=0; dogru=0; eklenen=0
while read girdi beklenen; do
  [ -n "$girdi" ] || continue
  set -- $(sh calistir.sh ilke "$g" "$girdi")
  v=$2; yol=$3; [ -n "$4" ] && yol="$3 $4"; [ -n "$5" ] && yol="$yol $5"
  soru=$((soru + 1))
  case "$v" in 0|1) ;; *) echo "usta: $girdi cevap yok ($*), kayit yok"; continue ;; esac
  if [ "$v" = "$beklenen" ]; then don=1; dogru=$((dogru + 1)); else don=0; fi
  sh calistir.sh donut "$g" "$girdi" "$v" "$don" > /dev/null
  [ "$don" = 0 ] || continue
  eklenen=$((eklenen + 1))
  echo "usta: $g <- $girdi $(tail -n 1 "$h" | cut -d' ' -f2)  (verilen $v, yol $yol, donut $don)"
done < "$t"
sonra=$(wc -l < "$h")
echo "usta: OZET $g soru $soru dogru $dogru eklenen $eklenen kayit $once -> $sonra"
