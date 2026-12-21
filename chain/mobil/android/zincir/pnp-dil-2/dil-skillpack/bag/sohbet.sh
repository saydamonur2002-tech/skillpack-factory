# sohbet.sh: bagla.sh --sohbet kipinin gövdesi (bagla.sh içinden . ile okunur; esle_bir, kayit_yaz, B, PK ondan gelir).
# Usta (21 Ara 09:09, 09:21): eşleştirme zincirini arayüz yürütsün; algoritma arayüzün kendisinde olsun.
# Usta (21 Ara 09:37): sıralılık nedensellik değildir; aday listelemek çalıştırmak değildir; kayıt incelenebilmeli.
# sohbet-plani.json'daki adımları sırayla yürütür. Paketleri kendi giriş noktalarıyla (python3 -B tool/main.py)
# çağırır, aralarındaki JSON'u jq taşır; dil kararı vermez. Adım türleri:
#   paket    : girdi = jq(durum); paketin manifest özeti plandakiyle tutmalı; sonuç durum[id]
#   yuvalar  : girdi metni dört yuvaya; her yuva eşleştirici + doğrulayıcıyla (esle_bir), kendi hafıza kopyasıyla,
#              ayrı süreç olarak birlikte başlar; sonuç durum[id] = {oyun, anlam, nesne, oznel} (geçen adayın çıktısı)
#   cagrilar : girdi [{paket, girdi, alan, ...}] listesi; her öğe sırayla çalışır, öğeye deger = sonuç[alan] eklenir
#   esle     : (21 Ara) girdi {sorgu, girdi, vektor}; eşleştirici sorgudaki hedef çıktıya giden zincirleri kendisi
#              listeler, doğrulayıcı sıralar, yürütücü (esle_bir, çok adımlıysa zincir_kos) geçen zinciri çalıştırır;
#              sonuç durum[id] = {durum:"cikti", deger} ya da {durum:"bilmiyorum"}. Plan paket adı vermez.
#   leibniz  : girdi sözcük listesi; Leibniz kimlik betiği her sözcüğün koordinatını verir
#   tanim    : girdi kayıttaki çalışmış adımlar; her paketin SKILL.md'sindeki "Tek işi:" satırı, yoksa description
#   dur      : koşul tutarsa cevap = jq(durum) yazılır, oturum = jq(durum) oturum dosyasına yazılır, biter
# Yürütme kaydı: her çalışan paket için bir satır (sıra, tur calistirildi, paket, sürüm, girdi ve çıktı sha256,
#   çıkış kodu, kaynaklar = girdisini hangi sıradaki adımın çıktısından aldığı; planın "kaynak" ifadesinden).
#   Eşleştiricinin listelediği adaylar "aday-listelendi" satırıdır, sırası yoktur, çalıştırma sayılmaz.
#   Tur bitince kayıt <oturum>.kayit/<tur>.jsonl dosyasına yazılır.
# Kullanım: sh bagla.sh --sohbet <oturum.json> <persona|-> <mesaj>      Çıktı (stdout): cevap JSON'u.
OT=$1; PERS=$2; MESAJ=$3
PL="$B/sohbet-plani.json"; W=$(mktemp -d); S="$W/s.json"; KY="$W/kayit.jsonl"; : > "$KY"; echo 0 > "$W/sira"
[ -f "$OT" ] || echo '{}' > "$OT"
TAN=$(jq -r .tanimlar "$PL")
jq -n -c --arg m "$MESAJ" --arg p "$PERS" --slurpfile o "$OT" --slurpfile pl "$PL" '
  ({baglam:null,kayit:[],tur_no:0} + $o[0]) as $ot |
  {mesaj:$m, oturum:$ot, persona:(if $p == "-" then ($ot.persona // $pl[0].varsayilan_persona) else $p end),
   plan:($pl[0]|{anlat,paragraf_hedef,grafik}), iz:[], ks:{}}' > "$S"
yeni_sira() { n=$(($(cat "$W/sira") + 1)); echo $n > "$W/sira"; echo $n; }
s_jq() { jq -c "$@" "$S" > "$W/s2" && mv "$W/s2" "$S"; }
koy() {   # $1 id, $2 değer dosyası
  s_jq --arg i "$1" --slurpfile v "$2" '.[$i] = $v[0]'
}
calisti() {   # $1 sıra, $2 paket, $3 kaynak sıraları (JSON dizi), $4 ks anahtarı
  s_jq --argjson s "$1" --arg p "$2" --argjson k "$3" --arg a "$4" '.iz += [{sira:$s, paket:$p, kaynaklar:$k}] | .ks[$a] = ((.ks[$a] // []) + [$s])'
}
paket() {   # $1 paket, $2 girdi dosyası, $3 çıktı (result) dosyası, $4 kaynak sıraları, $5 ks anahtarı
  OZ=$(jq -r --arg p "$1" '.paketler[$p] // ""' "$PL")
  if [ "$OZ" != "$(sha256sum "$PK/$1/manifest.json" | cut -d' ' -f1)" ]; then echo "{\"durum\":\"hata\",\"neden\":\"ozet-tutmuyor\",\"paket\":\"$1\"}" > "$3"; return; fi
  ( cd "$PK/$1" && python3 -B tool/main.py < "$2" > "$W/ham.json" ) && PKOD=0 || PKOD=$?
  jq -c '.result // .' "$W/ham.json" > "$3"
  N=$(yeni_sira)
  KAYIT="$W/tek.jsonl"; : > "$KAYIT"; kayit_yaz calistirildi "$PK/$1" "$2" "$W/ham.json" "$PKOD" "{\"sira\":$N,\"kaynaklar\":$4}"; cat "$KAYIT" >> "$KY"; KAYIT=""
  calisti "$N" "$1" "$4" "$5"
}
kaynak_sira() {   # $1 adım dosyası -> planın kaynak ifadesindeki adımların sıraları (JSON dizi)
  KX=$(jq -r '.kaynak // "[]"' "$1")
  jq -c "$TAN ($KX) as \$ids | [\$ids[] as \$i | (.ks[\$i] // [])[]] | unique" "$S"
}
yuva_kos() {   # $1 metin, $2 çıktı dosyası, $3 kaynak sıraları, $4 adım id
  for Y in $(jq -r '.yuva.yuvalar | keys_unsorted[]' "$PL"); do
    C=$(jq -r --arg y "$Y" '.yuva.yuvalar[$y]' "$PL"); mkdir -p "$W/y-$Y/h"; cp "$B"/hafiza/*.json "$W/y-$Y/h/" 2>/dev/null || true
    jq -c -n --arg t "$1" --arg c "$C" --slurpfile pl "$PL" '$pl[0].yuva as $y |
      {kume:$y.kume, sorgu:($y.sorgu + {cikti:$c}), ornek:{girdi:{dil:"tr",tumce:$t,metin:$t}, vektor:$y.vektor}}' > "$W/y-$Y/ornek.json"
    : > "$W/y-$Y/kayit.jsonl"
    ( HAFIZA="$W/y-$Y/h"; H="$W/y-$Y/h"; KAYIT="$W/y-$Y/kayit.jsonl"; esle_bir "yuva-$C" "$W/y-$Y/ornek.json" > "$W/y-$Y/log.txt" 2>&1 ) &
  done
  wait
  echo '{}' > "$W/yv.json"
  for Y in $(jq -r '.yuva.yuvalar | keys_unsorted[]' "$PL"); do
    # yuvanın kaydı sırayla genel kayda: çalışan her çağrı bir sıra alır; aday satırı eşleştiricinin sırasına bağlanır
    ES_S=0; ONC=0
    while IFS= read -r L; do
      if [ "$(echo "$L" | jq -r .tur)" = calistirildi ]; then
        N=$(yeni_sira)
        if [ "$(echo "$L" | jq -r '.kaynak // ""')" = onceki ]; then KA="[$ONC]"; elif [ "$(echo "$L" | jq -r 'has("aday")')" = true ]; then KA="$3"; else KA="[]"; fi
        echo "$L" | jq -c --argjson s "$N" --argjson k "$KA" --arg y "$Y" '. + {sira:$s, kaynaklar:$k, yuva:$y} | del(.kaynak)' >> "$KY"
        P=$(echo "$L" | jq -r .paket); calisti "$N" "$P" "$KA" "$4.$Y.$P"
        [ "$P" = skillpack-eslestirici-dil ] && ES_S=$N
        [ "$(echo "$L" | jq -r 'has("aday")')" = true ] && s_jq --arg a "$4.$Y" --argjson s "$N" '.ks[$a] = [$s]'
        ONC=$N
      else
        echo "$L" | jq -c --argjson s "$ES_S" --arg y "$Y" '. + {eslestirici_sira:$s, yuva:$y}' >> "$KY"
      fi
    done < "$W/y-$Y/kayit.jsonl"
    SATIR=$(grep '^aday [0-9]*: [^ ]* çıktı (çıkış [0-9]*): ' "$W/y-$Y/log.txt" | tail -1)
    echo "$SATIR" | sed 's/^aday [0-9]*: [^ ]* çıktı (çıkış [0-9]*): //' > "$W/y-$Y/c.json"
    [ -s "$W/y-$Y/c.json" ] || echo '{}' > "$W/y-$Y/c.json"
    jq -c --arg y "$Y" --slurpfile c "$W/y-$Y/c.json" '.[$y] = ($c[0].result // {})' "$W/yv.json" > "$W/yv2" && mv "$W/yv2" "$W/yv.json"
  done
  cp "$W/yv.json" "$2"
}
esle_kos() {   # $1 girdi ({sorgu, girdi, vektor}), $2 çıktı dosyası, $3 kaynak sıraları, $4 adım id
  E="$W/e-$4"; mkdir -p "$E"; : > "$E/kayit.jsonl"; rm -f "$E/deger.json"
  jq -c '{kume:"", sorgu:.sorgu, ornek:{girdi:.girdi, vektor:.vektor}}' "$1" > "$E/ornek.json"
  ( KAYIT="$E/kayit.jsonl"; SONUC_DOSYA="$E/deger.json"; esle_bir "esle-$4" "$E/ornek.json" > "$E/log.txt" 2>&1 )
  # kayıt sırayla genel kayda: eşleştirici planın kaynağından, doğrulayıcı bir önceki çağrıdan, zincir adımı kendi girdi
  # adımlarından (girdi_anahtarlari) ve başlangıç girdisi alıyorsa planın kaynağından beslenir.
  ES_S=0; ONC=0; : > "$E/anahtar.txt"
  while IFS= read -r L; do
    if [ "$(echo "$L" | jq -r .tur)" = calistirildi ]; then
      N=$(yeni_sira); P=$(echo "$L" | jq -r .paket)
      if [ "$P" = skillpack-eslestirici-dil ]; then KA="$3"; ES_S=$N
      elif [ "$(echo "$L" | jq -r '.zincir // false')" = true ]; then
        KA=$(echo "$L" | jq -c --rawfile m "$E/anahtar.txt" --argjson ks "$3" '($m | split("\n") | map(select(length > 0) | split(" ") | {key:.[0], value:(.[1]|tonumber)}) | from_entries) as $s |
          [.girdi_anahtarlari[] | $s[.]] + (if (.baslangic_girdisi // true) then $ks else [] end) | unique')
        echo "$(echo "$L" | jq -r .anahtar) $N" >> "$E/anahtar.txt"
      else KA="[$ONC]"; fi
      echo "$L" | jq -c --argjson s "$N" --argjson k "$KA" '. + {sira:$s, kaynaklar:$k} | del(.kaynak)' >> "$KY"
      calisti "$N" "$P" "$KA" "$4.$P"; ONC=$N
    else
      echo "$L" | jq -c --argjson s "$ES_S" '. + {eslestirici_sira:$s}' >> "$KY"
    fi
  done < "$E/kayit.jsonl"
  if [ -s "$E/deger.json" ]; then jq -c '{durum:"cikti", deger:.}' "$E/deger.json" > "$2"; else echo '{"durum":"bilmiyorum"}' > "$2"; fi
  s_jq --arg a "$4" --argjson s "$ONC" '.ks[$a] = [$s]'
  cp "$E/log.txt" "$OT.esle-$4.log" 2>/dev/null || true
}
leibniz() {   # $1 sözcük listesi dosyası (JSON dizi), $2 çıktı dosyası, $3 kaynak sıraları, $4 adım id
  LB=$(jq -r .leibniz.betik "$PL"); MS=$(jq -r .leibniz.massive "$PL")
  jq -r '.[]' "$1" | sed 's/[.,?!«»]//g; s/Ç/ç/g; s/Ş/ş/g; s/Ğ/ğ/g; s/Ü/ü/g; s/Ö/ö/g; s/İ/i/g; s/I/ı/g' | tr 'A-Z' 'a-z' > "$W/lw.txt"
  MASSIVE="$MS" sh "$B/$LB" tr < "$W/lw.txt" > "$W/lo.txt" && LK=0 || LK=$?
  jq -R -s -c 'split("\n") | map(select(length > 0) | capture("^(?<w>[^ ]+) (?<k>.*)$")) | map({key:.w,value:.k}) | from_entries' "$W/lo.txt" > "$2"
  N=$(yeni_sira)
  jq -c -n --argjson s "$N" --arg gs "$(sha256sum "$W/lw.txt" | cut -d' ' -f1)" --arg cs "$(sha256sum "$W/lo.txt" | cut -d' ' -f1)" \
     --argjson k "$LK" --argjson ka "$3" '{sira:$s, tur:"calistirildi", paket:"leibniz-kimlik.sh", surum:"betik (paket değil; Leibniz okuyucu sor_leibniz her küme dosyası için ayrı süreç)", girdi_sha256:$gs, cikti_sha256:$cs, cikis:$k, kaynaklar:$ka}' >> "$KY"
  s_jq --arg a "$4" --argjson s "$N" '.ks[$a] = [$s]'
}
N_AD=$(jq '.adimlar | length' "$PL"); i=0
while [ $i -lt "$N_AD" ]; do
  jq -c ".adimlar[$i]" "$PL" > "$W/a.json"; i=$((i + 1))
  ID=$(jq -r .id "$W/a.json"); TR=$(jq -r .tur "$W/a.json"); KO=$(jq -r '.kosul // "true"' "$W/a.json")
  [ "$(jq -r "$TAN ($KO) | if . then 1 else 0 end" "$S")" = 1 ] || continue
  if [ "$TR" = dur ]; then
    TN=$(jq -r '.oturum.tur_no + 1' "$S")
    jq -c "$TAN ($(jq -r .oturum "$W/a.json")) + {tur_no:$TN}" "$S" > "$W/ot.json" && cp "$W/ot.json" "$OT"
    mkdir -p "$OT.kayit"; cp "$KY" "$OT.kayit/$(printf %04d "$TN").jsonl"
    jq -c "$TAN ($(jq -r .cevap "$W/a.json")) + {arketip:.persona, iz:.iz, adim:\"$ID\", kayit:\"$(basename "$OT").kayit/$(printf %04d "$TN").jsonl\"}" "$S"
    rm -rf "$W"; return 0
  fi
  jq -c "$TAN $(jq -r .girdi "$W/a.json")" "$S" > "$W/g.json"
  KS=$(kaynak_sira "$W/a.json")
  case "$TR" in
    paket) P=$(jq -r .paket "$W/a.json"); paket "$P" "$W/g.json" "$W/r.json" "$KS" "$ID"; koy "$ID" "$W/r.json" ;;
    yuvalar) yuva_kos "$(jq -r . "$W/g.json")" "$W/r.json" "$KS" "$ID"; koy "$ID" "$W/r.json" ;;
    leibniz) leibniz "$W/g.json" "$W/r.json" "$KS" "$ID"; koy "$ID" "$W/r.json" ;;
    esle) esle_kos "$W/g.json" "$W/r.json" "$KS" "$ID"; koy "$ID" "$W/r.json" ;;
    cagrilar) echo '[]' > "$W/r.json"; n=$(jq length "$W/g.json"); j=0
      while [ $j -lt "$n" ]; do
        jq -c ".[$j]" "$W/g.json" > "$W/o.json"; jq -c .girdi "$W/o.json" > "$W/og.json"; P=$(jq -r .paket "$W/o.json")
        paket "$P" "$W/og.json" "$W/oc.json" "$KS" "$ID"
        jq -c --slurpfile o "$W/o.json" --slurpfile c "$W/oc.json" '. + [$o[0] + {deger:($c[0][$o[0].alan] // null)}]' "$W/r.json" > "$W/r2" && mv "$W/r2" "$W/r.json"
        j=$((j + 1))
      done; koy "$ID" "$W/r.json" ;;
    tanim) echo '[]' > "$W/r.json"
      jq -c '.[]' "$W/g.json" > "$W/tl.txt"
      while IFS= read -r A; do
        P=$(echo "$A" | jq -r .paket)
        case "$P" in skillpack-eslestirici-dil|skillpack-zincir-dogrulayici-dil) F="$B/$P/SKILL.md" ;; *) F="$PK/$P/SKILL.md" ;; esac
        T=""
        if [ -f "$F" ]; then
          T=$(sed -n 's/^Tek işi: //p' "$F" | head -1)
          [ -n "$T" ] || T=$(sed -n 's/^description: "\{0,1\}\(.*\)$/\1/p' "$F" | head -1 | sed 's/"$//')
        fi
        jq -c --argjson a "$A" --arg t "$T" '. + [$a + {tanim:(if $t == "" then null else $t end)}]' "$W/r.json" > "$W/r2" && mv "$W/r2" "$W/r.json"
      done < "$W/tl.txt"; koy "$ID" "$W/r.json" ;;
  esac
done
echo '{"tumce":null,"neden":"plan-bitti-dur-yok"}'; rm -rf "$W"; return 1
