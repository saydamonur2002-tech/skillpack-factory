#!/bin/sh
# Bir kaynak klasöründen Skillpack 3.0.0 function paketi kurar.
# Kullanım: sh paketle.sh <ad>   (kaynak/<ad> -> paketler/skillpack-dil-<ad>)
# Ana dosya = sablon/main_bas.py + kaynak/<ad>/islev.py + sablon/main_son.py
set -e
KOK=$(cd "$(dirname "$0")" && pwd)
AD=$1
K="$KOK/kaynak/$AD"
P="$KOK/paketler/skillpack-dil-$AD"
[ -f "$K/islev.py" ] || { echo "kaynak yok: $K"; exit 1; }
rm -rf "$P.yeni"; mkdir -p "$P.yeni/tool" "$P.yeni/schema" "$P.yeni/tests/oracle"
OZET=$(head -n1 "$K/ozet.txt")
sed "s|__AD__|skillpack-dil-$AD|; s|__OZET__|$OZET|" "$KOK/sablon/main_bas.py" > "$P.yeni/tool/main.py"
printf '\n\n' >> "$P.yeni/tool/main.py"
cat "$K/islev.py" >> "$P.yeni/tool/main.py"
printf '\n\n' >> "$P.yeni/tool/main.py"
cat "$KOK/sablon/main_son.py" >> "$P.yeni/tool/main.py"
cp "$K/schema/input.schema.json" "$K/schema/output.schema.json" "$P.yeni/schema/"
cp "$K/tests/vectors.json" "$P.yeni/tests/"
cp "$K/tests/oracle/elle-hesap.md" "$P.yeni/tests/oracle/"
cp "$KOK/sablon/test_contract.py" "$P.yeni/tests/"
cp "$K/SKILL.md" "$K/TEACHING.md" "$P.yeni/"
cp "$KOK/sablon/LICENSE" "$P.yeni/"
[ -d "$K/assets" ] && cp -r "$K/assets" "$P.yeni/"   # 21 Ara: kaynakta assets/ varsa (veri tablosu) pakete kopyalanır
: > "$P.yeni/SOURCE.md"
SURUM=$(jq -r .version "$K/meta.json")
if grep -q '"assets" / "diller"' "$K/islev.py"; then
  mkdir -p "$P.yeni/assets/diller"; cp "$KOK"/hafiza/diller/*.json "$P.yeni/assets/diller/"
  HAF="Hafıza: assets/diller/, hafiza/diller/ klasörünün bayt bayt kopyası (dil başına ayrı Leibniz kümesi, asallar her kümede 2'den; sözcükleri Claude yazdı, onay bekliyor)."
elif grep -q 'dil-hafizasi.json' "$K/islev.py"; then
  mkdir -p "$P.yeni/assets"; cp "$KOK/hafiza/dil-hafizasi.json" "$P.yeni/assets/"
  HAF="Hafıza: assets/dil-hafizasi.json, hafiza/dil-hafizasi.json dosyasının bayt bayt kopyası (Leibniz biçimi; sözcükleri Claude yazdı, onay bekliyor)."
else HAF="Bu paket hafıza dosyası okumaz."; fi
printf 'skillpack-dil-%s %s\nBirinci taraf: Skillpack contributors, MIT (LICENSE).\nÜçüncü taraf malzeme: Bu pakette üçüncü taraf malzeme bulunmaz.\nDeğişiklik kaydı: özgün uygulama. JSON ayrıştırma, JCS ve şema denetimi skillpack-sirala 0.1.0 tool/main.py dosyasından (o da skillpack-zincir-dogrulayici 6.2.2-b sürümünden) değiştirilmeden alındı.\n%s\n' "$AD" "$SURUM" "$HAF" > "$P.yeni/NOTICE"
( cd "$P.yeni" && find . -type f ! -name manifest.json | sed 's|^\./||' | LC_ALL=C sort | while read f; do printf '%s\t%s\n' "$f" "$(sha256sum "$f" | cut -d' ' -f1)"; done ) \
  | jq -R -s 'split("\n")|map(select(length>0)|split("\t")|{(.[0]):.[1]})|add' > "$P.sha.json"
jq -S -c --slurpfile m "$K/meta.json" --slurpfile s "$P.sha.json" \
  '. + $m[0] + {files_sha256:$s[0], implementation:{kind:"original",path:"tool/main.py",symbol:"islev_cagri"}, name:("skillpack-dil-"+$m[0].ad)} | del(.ad)' \
  "$KOK/sablon/manifest_ortak.json" > "$P.yeni/manifest.json"
rm "$P.sha.json"
rm -rf "$P"; mv "$P.yeni" "$P"
echo "kuruldu: $P"
