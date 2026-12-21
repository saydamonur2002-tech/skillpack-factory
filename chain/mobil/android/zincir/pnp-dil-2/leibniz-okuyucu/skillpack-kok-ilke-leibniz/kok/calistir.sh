#!/bin/sh
# Derler ve butun testleri calistirir. Gerekenler: C derleyicisi (gcc ya da clang). Hakem icin python3.
set -e
cd "$(dirname "$0")"; mkdir -p cikti
CC=${CC:-gcc}
$CC -O2 -o cikti/sor src/sor.c
$CC -O2 -o cikti/kok_beceri src/kok_beceri.c
$CC -O2 -o cikti/sor_en src/sor_en.c
echo "== 1) cekirdek: bagimsiz hakemle karsilastirma"; python3 test/karsilastir.py cikti/kok_beceri
echo "== 2) cekirdek: 6 milyon is + kasitli bozuk uretici"; cikti/kok_beceri ozet 6000000; cikti/kok_beceri ozet 600000 1
echo "== 3) sual testi"; (cd cikti && python3 ../test/test_uret.py uret > sorular.txt)
echo "-- bos hafiza";      cikti/sor hafiza/hafiza_bos.txt < cikti/sorular.txt > cikti/cikti_bos.txt; (cd cikti && python3 ../test/test_uret.py puanla cikti_bos.txt | grep TOPLAM)
echo "-- duzeltilmis hafiza"; cikti/sor hafiza/hafiza.txt x; cikti/sor hafiza/hafiza.txt < cikti/sorular.txt > cikti/cikti.txt; (cd cikti && python3 ../test/test_uret.py puanla cikti.txt | grep TOPLAM)
echo "== 4) celisen kayit (iki satir antinomi olmali)"; printf "84'ü 12'ye böl\n4294967297 sayısını asal çarpanlarına ayır\n" | cikti/sor hafiza/hafiza_celiski.txt
echo "== 5) cikti ozeti (her derlemede ayni olmali)"; sha256sum cikti/cikti.txt | cut -c1-16
echo "== 6) Ingilizce dilbilgisi testi"; (cd cikti && python3 ../test/test_en.py uret > sorular_en.txt)
cikti/sor_en < cikti/sorular_en.txt > cikti/cikti_en.txt; (cd cikti && python3 ../test/test_en.py puanla cikti_en.txt); sha256sum cikti/cikti_en.txt | cut -c1-16
