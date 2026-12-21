#!/system/bin/sh
# 21 Ara ölçüm (usta "8. adım doğru"): emülatörde kos.sh'nin yerine geçici olarak konur; uygulama mesajı gelince
# UYGULAMANIN KENDİ SÜRECİNDE her parçayı tek tek koşar, sonuçları olcum-uygulama.txt'ye yazar. Sonra asıl kos.sh geri konur.
K=/data/user/0/org.skillpack.mobil/files/zincir
L=$(dirname "$(readlink $K/bin/jq)")
export PATH="$K/bin:/system/bin" PYTHONHOME="$K/python" LD_LIBRARY_PATH="$L" CIKTI="$K/leibniz-cikti" TMPDIR="$K/tmp" HOME="$K" LC_ALL=C
cd "$K/oturum"
PL=$K/pnp-dil-2/dil-skillpack/bag/sohbet-plani.json; PK=$K/pnp-dil-2/dil-skillpack/paketler
O=$K/olcum-uygulama.txt
{
echo "-- süreç: $(grep -E '^(Seccomp|Seccomp_filters|NoNewPrivs)' /proc/self/status | tr '\n' ' ')"
echo 1 | jq -c . ; echo "1 jq -c . çıkış $?"
jq --version; echo "2 jq --version çıkış $?"
jq -r .tanimlar "$PL" > /dev/null; echo "3 jq -r .tanimlar plan (sohbet.sh'nin ilk jq'su) çıkış $?"
jq -c '.adimlar[7]' "$PL"; echo "4 jq 8. adımı okuma çıkış $?"
TAN=$(jq -r .tanimlar "$PL")
echo '{"mesaj":"merhaba","gh":{}}' | jq -c "$TAN $(jq -r '.adimlar[7].kosul' "$PL")"; echo "5 jq 8. adımın koşulu çıkış $?"
echo '{"mesaj":"merhaba","gh":{}}' | jq -c "$TAN $(jq -r '.adimlar[7].girdi' "$PL")"; echo "6 jq 8. adımın girdisi çıkış $?"
python3 -B -c "print('py')"; echo "7 python3 çıkış $?"
echo '{"dil":"tr","kok":"ağaç","ekler":["iyelik_3t"]}' | (cd $PK/skillpack-dil-ad-cekimi && python3 -B tool/main.py); echo "8 ad-cekimi paketi (8. adımın programı) çıkış $?"
echo '{"dil":"tr","tumce":"merhaba"}' | (cd $PK/skillpack-dil-selamlama && python3 -B tool/main.py); echo "9 selamlama paketi çıkış $?"
sha256sum "$PK/skillpack-dil-ad-cekimi/manifest.json"; echo "10 sha256sum çıkış $?"
echo x | $K/leibniz-cikti/sor_leibniz /dev/null /dev/null > /dev/null; echo "11 sor_leibniz çıkış $?"
} > "$O" 2>&1
echo '{"tumce":"olcum bitti","tur":"olcum","iz":[]}'
