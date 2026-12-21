#!/system/bin/sh
# run-as kabuğunda, kos.sh'nin ortamıyla: önce her program tek tek, sonra bagla.sh "sh -x" ile (son satırlar).
K=/data/user/0/org.skillpack.mobil/files/zincir
L=$(dirname "$(readlink $K/bin/jq)")
export PATH="$K/bin:/system/bin" PYTHONHOME="$K/python" LD_LIBRARY_PATH="$L" CIKTI="$K/leibniz-cikti" TMPDIR="$K/tmp" HOME="$K" LC_ALL=C
cd "$K/oturum"
echo 1 | jq -c . ; echo "jq -c . çıkış $?"
jq --version; echo "jq --version çıkış $?"
jq -n '{a:1}|.a'; echo "jq -n çıkış $?"
python3 -B -c "import sys,json,re,pathlib,math,unicodedata,hashlib;print(sys.version)"; echo "python3 çıkış $?"
echo x | $K/leibniz-cikti/sor_leibniz /dev/null /dev/null > /dev/null; echo "sor_leibniz çıkış $?"
for c in sha256sum sed grep tr sort cut mktemp cat basename dirname wc head tail printf; do command -v $c >/dev/null; echo "$c: $(command -v $c) (bulundu $?)"; done
echo a | sha256sum >/dev/null; echo "sha256sum çıkış $?"
d=$(mktemp -d); echo "mktemp -d çıkış $? $d"; rmdir "$d" 2>/dev/null
P=$K/pnp-dil-2/dil-skillpack
echo '{"dil":"tr","tumce":"merhaba"}' | (cd $P/paketler/skillpack-dil-selamlama && python3 -B tool/main.py); echo "selamlama paketi çıkış $?"
echo "-- kos.sh --sohbet merhaba:"; sh $K/kos.sh --sohbet $K/tmp/olcum-s.json - merhaba; echo "kos.sh çıkış $?"
echo "-- sh -x bagla.sh --sohbet merhaba (son 40 satır):"
sh -x $P/bag/bagla.sh --sohbet $K/tmp/olcum-s2.json - merhaba > $K/tmp/olcum-x.out 2> $K/tmp/olcum-x.err; echo "bagla.sh çıkış $?"
tail -40 $K/tmp/olcum-x.err; echo "-- stdout:"; head -c 600 $K/tmp/olcum-x.out; echo
