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
D=$(mktemp -d); cat > "$D/s"; : > "$D/bos-ilke.txt"; mkdir "$D/c" "$D/h"
for k in $(echo "$1 tr" | tr ' ' '\n' | sort -u); do
  for f in "$M/$k"/[0-9]*.txt; do printf '%s\t%s\n' "$D/h/$k@$(basename "$f" .txt)" "$f"; done
done > "$D/liste"
"$P" "$L/kok/src/sor_leibniz.py" kumeler "$D/bos-ilke.txt" "$D/liste" < "$D/s"
for f in "$D"/h/*; do sed "s/.*L=\([0-9]*\).*/\1/" "$f" > "$D/c/${f##*/}"; done
n=0; while IFS= read -r w; do n=$((n+1)); b=""
  for f in "$D"/c/*; do a=$(sed -n "${n}p" "$f"); [ "$a" = 1 ] && continue
    k=$(basename "$f"); kd=${k%@*}; kf=${k#*@}
    # tr klasorunde baska dilin sozcugu yalniz o dilin soz satiri varsa sayilir (tr'de ayni yazilan sozcuk sayilmaz)
    if [ "$kd" != "$1" ] && ! grep -qxF "soz $1 $(grep -m1 " $w\$" "$M/$kd/$kf.txt" | cut -d' ' -f3) $w" "$M/$kd/$kf.txt"; then continue; fi
    oz=$(grep -m1 "^ozellik [^ ]* $a\$" "$M/$kd/$kf.txt" | cut -d' ' -f2)
    ko=$(grep -m1 "^koordinat $oz " "$M/$kd/$kf.txt" | cut -d' ' -f3)
    b="$b
$kd:${ko:-koordinatsiz-$kf-$a}"; done
  r=$(printf '%s\n' "$b" | sed '/^$/d' | sort -u | tr '\n' ' ' | sed 's/ *$//'); echo "$w ${r:-yok}"; done < "$D/s"; rm -rf "$D"
