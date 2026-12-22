#!/bin/sh
# Dış kaynaklı (upstream_direct) bir kaynak klasöründen Skillpack 3.0.0 function paketi kurar.
# Kullanım: sh paketle-dis.sh <ad>   (kaynak/<ad> -> paketler/<meta.json'daki name>)
# paketle.sh'tan farkı: paket adı meta.json'dan gelir; kaynak kanıtı (references/), lisans metinleri (licenses/),
# NOTICE ve SOURCE.md kaynak klasöründen kopyalanır; künyenin source alanı ve lisans bileşeni meta.json'dandır.
# Ana dosya yine sablon/main_bas.py + kaynak/<ad>/islev.py + sablon/main_son.py.
set -e
KOK=$(cd "$(dirname "$0")" && pwd)
K="$KOK/kaynak/$1"
[ -f "$K/islev.py" ] || { echo "kaynak yok: $K"; exit 1; }
AD=$(jq -r .name "$K/meta.json")
P="$KOK/paketler/$AD"
rm -rf "$P.yeni"; mkdir -p "$P.yeni/tool" "$P.yeni/tests"
OZET=$(head -n1 "$K/ozet.txt")
sed "s|__AD__|$AD|; s|__OZET__|$OZET|" "$KOK/sablon/main_bas.py" > "$P.yeni/tool/main.py"
printf '\n\n' >> "$P.yeni/tool/main.py"
cat "$K/islev.py" >> "$P.yeni/tool/main.py"
printf '\n\n' >> "$P.yeni/tool/main.py"
cat "$KOK/sablon/main_son.py" >> "$P.yeni/tool/main.py"
cp -r "$K/schema" "$K/references" "$K/licenses" "$P.yeni/"
cp "$K"/tests/*.json "$K"/tests/*.py "$KOK/sablon/test_contract.py" "$P.yeni/tests/"
cp "$K/SKILL.md" "$K/TEACHING.md" "$K/SOURCE.md" "$K/NOTICE" "$P.yeni/"
{ cat "$KOK/sablon/LICENSE"; printf '\nÜçüncü taraf lisansları: licenses/ dizini ve NOTICE.\n'; } > "$P.yeni/LICENSE"
( cd "$P.yeni" && find . -type f ! -name manifest.json | sed 's|^\./||' | LC_ALL=C sort | while read f; do printf '%s\t%s\n' "$f" "$(sha256sum "$f" | cut -d' ' -f1)"; done ) \
  | jq -R -s 'split("\n")|map(select(length>0)|split("\t")|{(.[0]):.[1]})|add' > "$P.sha.json"
jq -S -c --slurpfile m "$K/meta.json" --slurpfile s "$P.sha.json" \
  '. + ($m[0] | del(.bilesen)) + {files_sha256:$s[0]} | .license.components = ((.license.components + [$m[0].bilesen]) | sort_by(.id))' \
  "$KOK/sablon/manifest_ortak.json" > "$P.yeni/manifest.json"
rm "$P.sha.json"
rm -rf "$P"; mv "$P.yeni" "$P"
echo "kuruldu: $P"
