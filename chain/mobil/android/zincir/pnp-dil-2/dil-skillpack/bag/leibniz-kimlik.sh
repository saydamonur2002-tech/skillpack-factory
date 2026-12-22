#!/bin/sh
# Leibniz kimligi: stdin'deki her sozcugu (satir satir) Leibniz MASSIVE kumelerinde okuyucunun kendisiyle arar.
# Okuyucu (sor_leibniz) her kume dosyasi icin ayri surec olarak calisir;
# sozcugun bulundugu kumede L o sozcugun asalidir. Aranan klasorler: sozcugun dili ve tr (21 Ara: kavramin yeri tr kumesi,
# diller arasi bag oraya yazildi). <NNNN>-<k>.txt ek dosyasi ayni kumedir, kimlikte <NNNN> yazilir.
# Cikti: "<sozcuk> <dil>:<8 haneli koordinat>" ya da "<sozcuk> yok". Koordinat, okuyucunun verdigi asalin ozelliginin
# "koordinat" satirindan (21 Ara; okuyucu bu satiri okumaz): 0-3 kume, 4-5 ozellik sirasi, 6 bagli bicim, 7 kok tablosundan. Okuyucu kodu degismedi.
#   sh leibniz-kimlik.sh <dil> < sozcukler
L=/home/user/pnp-dil-2/leibniz-okuyucu/skillpack-kok-ilke-leibniz
M=${MASSIVE:-$L/hafiza/leibniz-massive}
# 22 Ara 2026: okuyucu derlemesiz (kok/src/sor_leibniz.py; kurallar, hafiza ve cikti derlenmis sor_leibniz ile bayt bayt ayni).
# Yorumlayici bir kez baslar ("kumeler"), her kume dosyasi icin yine ayri surec acar ve ciktisini kendi dosyasina yazar.
P=${PYTHON:-python3}
D=$(mktemp -d); cat > "$D/s"; : > "$D/bos-ilke.txt"; mkdir "$D/h"
for k in $(echo "$1 tr" | tr ' ' '\n' | sort -u); do
  for f in "$M/$k"/[0-9]*.txt; do g=${f##*/}; printf '%s\t%s\n' "$D/h/$k@${g%.txt}" "$f"; done
done > "$D/liste"
"$P" "$L/kok/src/sor_leibniz.py" kumeler "$D/bos-ilke.txt" "$D/liste" < "$D/s"
# Her kume ciktisinin n. satiri n. sozcugun L'sidir; L=1 "bu kumede yok". Yalniz L'si 1 olmayan satirlar (isabet) ayrilir:
# "<satir no> <kume@dosya> <L>". 22 Ara 2026: onceki bicim her sozcuk ve her kume dosyasi icin ayri sed/basename sureci
# aciyordu (sozcuk x 267); bakilan satirlar ve cikti ayni, surec sayisi isabet sayisi kadar.
grep -n '^' /dev/null "$D"/h/* | sed -e 's/^[^:]*\/h\/\([^:]*\):\([0-9]*\):.*L=\([0-9]*\).*$/\2 \1 \3/' \
  -e 's/^[^:]*\/h\/\([^:]*\):\([0-9]*\):\(.*\)$/\2 \1 \3/' | grep -v ' 1$' > "$D/isabet"
n=0; while IFS= read -r w; do n=$((n+1)); b=""
  while read -r hn k a; do [ "$hn" = "$n" ] || continue
    kd=${k%@*}; kf=${k#*@}
    # tr klasorunde baska dilin sozcugu yalniz o dilin soz satiri varsa sayilir (tr'de ayni yazilan sozcuk sayilmaz)
    if [ "$kd" != "$1" ] && ! grep -qxF "soz $1 $(grep -m1 " $w\$" "$M/$kd/$kf.txt" | cut -d' ' -f3) $w" "$M/$kd/$kf.txt"; then continue; fi
    oz=$(grep -m1 "^ozellik [^ ]* $a\$" "$M/$kd/$kf.txt" | cut -d' ' -f2)
    ko=$(grep -m1 "^koordinat $oz " "$M/$kd/$kf.txt" | cut -d' ' -f3)
    b="$b
$kd:${ko:-koordinatsiz-$kf-$a}"; done < "$D/isabet"
  r=$(printf '%s\n' "$b" | sed '/^$/d' | sort -u | tr '\n' ' ' | sed 's/ *$//'); echo "$w ${r:-yok}"; done < "$D/s"; rm -rf "$D"
