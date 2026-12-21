#!/bin/sh
# Leibniz kimligi: stdin'deki her sozcugu (satir satir) Leibniz MASSIVE kumelerinde okuyucunun kendisiyle arar.
# Okuyucu (sor_leibniz, paketin kendi "calistir.sh derle"siyle derlenmis) her kume dosyasi icin ayri surec olarak baslar;
# sozcugun bulundugu kumede L o sozcugun asalidir. Aranan klasorler: sozcugun dili ve tr (21 Ara: kavramin yeri tr kumesi,
# diller arasi bag oraya yazildi). <NNNN>-<k>.txt ek dosyasi ayni kumedir, kimlikte <NNNN> yazilir.
# Cikti: "<sozcuk> <dil>:<8 haneli koordinat>" ya da "<sozcuk> yok". Koordinat, okuyucunun verdigi asalin ozelliginin
# "koordinat" satirindan (21 Ara; okuyucu bu satiri okumaz): 0-3 kume, 4-5 ozellik sirasi, 6 bagli bicim, 7 kok tablosundan. Okuyucu kodu degismedi.
#   sh leibniz-kimlik.sh <dil> < sozcukler
L=/home/user/pnp-dil-2/leibniz-okuyucu/skillpack-kok-ilke-leibniz
M=${MASSIVE:-$L/hafiza/leibniz-massive}
C=${CIKTI:-/home/user/pnp-dil-2/leibniz-cikti}; [ -x "$C/sor_leibniz" ] || (cd "$L" && CIKTI="$C" sh calistir.sh derle >/dev/null 2>&1)
D=$(mktemp -d); cat > "$D/s"; : > "$D/bos-ilke.txt"; mkdir "$D/c"
for k in $(echo "$1 tr" | tr ' ' '\n' | sort -u); do
  for f in "$M/$k"/[0-9]*.txt; do
    "$C/sor_leibniz" "$f" "$D/bos-ilke.txt" < "$D/s" | sed "s/.*L=\([0-9]*\).*/\1/" > "$D/c/$k@$(basename "$f" .txt)" &
  done
done; wait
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
