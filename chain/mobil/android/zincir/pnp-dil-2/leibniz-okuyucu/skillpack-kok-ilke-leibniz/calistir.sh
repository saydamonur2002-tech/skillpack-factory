#!/bin/sh
# KOK-ILKE skillpack calistiricisi. Baglayici: paket.json. ilke ve kok YAN YANA, AYRI GIRISLE.
#   sh calistir.sh derle
#   sh calistir.sh ilke <gorev> <girdi_bitleri> [denge]   hafiza/ilke/<gorev>.txt kayitlariyla ilke cevabi
#   sh calistir.sh tr  < sualler                         kok Turkce okuyucu, hafiza/kok/hafiza.txt ile
#   sh calistir.sh en  < sualler                         kok Ingilizce okuyucu (muhurlu, hafiza kullanmaz)
#   sh calistir.sh leibniz < sualler                     Leibniz okuyucu (her dil), hafiza/leibniz/sozluk.txt + ilke_aritmetik.txt
#        Leibniz okuyucu derlemesizdir (22 Ara 2026): kok/src/sor_leibniz.py, python3 ile; "derle" onu derlemez.
#        Derlenmis eski okuyucunun kaynagi kok/src/sor_leibniz.c yalniz karsilastirma icin durur.
#   sh calistir.sh leibniz-kiyas [kisa]                  eski (C, burada derlenir) ile derlemesiz okuyucu bayt bayt ayni mi; MASSIVE=<klasor> verilirse kumeler de
#   sh calistir.sh leibniz-donut <1|0> < sual            Leibniz okuyucuya 0/1 donut: 0 yanlis koordinati ilkeye yazar, 1 dogru puani ekler
#   sh calistir.sh leibniz-sozluk                        Leibniz sozluk ozeti (dil, ifade, cakisma)
#   sh calistir.sh leibniz-test <tablo.tsv>              Leibniz okuyucu, oturum hafizasiyla; donutu tablodaki beklenenle kendisi verir, ilkeye yazar
#   sh calistir.sh donut <gorev> <girdi_bitleri> <verilen> <1|0>
#        1 onay: cevap dogru, kayit yok (dogruyu kural zaten uretir).
#        0 ret: cevap yanlis, kayda gecer -> hafiza/ilke/<gorev>.txt sonuna "<girdi> <verilenin tersi>" eklenir.
#   sh calistir.sh ilke-test <gorev> <tablo.txt>        ilke'yi tabloyla sinar, donutu kendisi verir, ret kayitlari kalir
#        (baglanti/ilke_test.sh; her ret icin ustaya bir satir, sonda ozet)
#   sh calistir.sh ilke-olc <veri.txt> <kayit_yuzdesi> [...]   ilke'nin kendi olcum programi (bayt), argumanlar aynen gecer
#   sh calistir.sh kok-test                              kok'un kendi calistir.sh'i (butun testler)
#   sh calistir.sh muhur                                 kok'un muhur denetimi
#   sh calistir.sh transistor <komut> ...                sanal-transistor'un kendi calistir.sh'i (cevir, tablo, toplayici, calis)
#   sh calistir.sh transistor-olc                        sanal-transistor: mux6 (64 satir), 10.000.137 transistor (NAND kalip x 28329) ve ayni toplayicilar 8 bitlik tablo parcalariyla, 4 cekirdek
#   sh calistir.sh hepsi                                 paket.json tek_giris: butun komutlar ayni anda baslar
# kok hafizasina program yazmaz (kok'un kendi kurali: yalnizca usta ekler).
set -e
cd "$(dirname "$0")"; CC=${CC:-gcc}; C=${CIKTI:-cikti}; mkdir -p "$C"; PY=${PYTHON:-python3}; LZ=kok/src/sor_leibniz.py
case "$1" in
 derle) $CC -O2 -o "$C/ilke_sor" baglanti/ilke_sor.c; $CC -O2 -o "$C/bayt" ilke/bayt.c
        $CC -O2 -o "$C/sor" kok/src/sor.c; $CC -O2 -o "$C/sor_en" kok/src/sor_en.c
        CIKTI="$(cd "$C" && pwd)" sh sanal-transistor/calistir.sh derle ;;
 ilke)  "$C/ilke_sor" "hafiza/ilke/$2.txt" "$3" ${4:-} ;;
 tr)    "$C/sor" hafiza/kok/hafiza.txt ;;
 en)    "$C/sor_en" ;;
 leibniz) "$PY" "$LZ" hafiza/leibniz/sozluk.txt hafiza/leibniz/ilke_aritmetik.txt ;;
 leibniz-donut) "$PY" "$LZ" hafiza/leibniz/sozluk.txt hafiza/leibniz/ilke_aritmetik.txt donut "$2" ;;
 leibniz-sozluk) "$PY" "$LZ" hafiza/leibniz/sozluk.txt x ;;
 leibniz-test) "$PY" "$LZ" hafiza/leibniz/sozluk.txt hafiza/leibniz/ilke_aritmetik.txt test "$2" ;;
 leibniz-kiyas) $CC -O2 -w -o "$C/sor_leibniz_eski" kok/src/sor_leibniz.c; G=$(mktemp -d)
        "$PY" kok/test/leibniz_kiyas.py "$(cd "$C" && pwd)/sor_leibniz_eski" "$(pwd)/$LZ" "$(pwd)" "${MASSIVE:--}" "$G" $2; k=$?; rm -rf "$G"; exit $k ;;
 donut) if [ "$5" = 1 ]; then echo "dogru, kayit yok: $2 $3 $4"
        elif [ "$5" = 0 ]; then d=$((1 - $4)); echo "$3 $d" >> "hafiza/ilke/$2.txt"; echo "kayda gecti: $2 <- $3 $d"
        else echo "donut 0 ya da 1 olmali"; exit 1; fi ;;
 ilke-test) sh baglanti/ilke_test.sh "$2" "$3" ;;
 ilke-olc) shift; "$C/bayt" "$@" ;;
 kok-test) sh kok/calistir.sh ;;
 muhur) sh kok/muhur.sh ;;
 transistor) shift; CIKTI="$(cd "$C" && pwd)" sh sanal-transistor/calistir.sh "$@" ;;
 transistor-olc) P="$(pwd)"; S="$(cd "$C" && pwd)"; mkdir -p "$S/sanal_veri"; cd "$S/sanal_veri"
        "$S/bag" cevir "$P/sanal-transistor/baglanti/veri/mux6.bag" mux6.bin; "$S/bag" tablo "$P/ilke/veri/mux6.txt" mux6_g.bin mux6_b.bin
        "$S/sanal" mux6.bin mux6_g.bin mux6_b.bin
        "$S/bag" toplayici 32 28329 1 7 t.bin t_g.bin t_b.bin; "$S/sanal" t.bin t_g.bin t_b.bin -c 4
        "$S/bag" toplayici-tablo 32 8 28329 1 7 tt.bin t_g.bin t_b.bin; "$S/sanal" tt.bin t_g.bin t_b.bin -c 4 ;;
 hepsi) mkdir -p "$C/hepsi"; sed -n "/\"baslatir\"/,/\]/p" paket.json | grep -o "^  \"[^\"]*\"" | tr -d "\"" | sed "s/^ *//" | {
        n=0; while read k; do n=$((n+1)); sh "$(basename "$0")" $k > "$C/hepsi/$n.txt" 2>&1 & echo "$n: $k"; done; wait; } ;;
 *) sed -n '2,23p' "$0"; exit 1 ;;
esac
