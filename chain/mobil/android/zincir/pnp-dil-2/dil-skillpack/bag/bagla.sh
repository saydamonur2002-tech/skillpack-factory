#!/bin/sh
# Yürütücü (zincir doğrulayıcı 6.2.2-b SKILL.md "Kullanım akışı" adımları). Paketleri kendi giriş noktalarıyla
# (python3 -B tool/main.py) çağırır; aralarındaki JSON'u jq taşır. Kod değiştirmez.
# Kullanım: sh bagla.sh <ad> [<ad> ...]   Örnek: ornekler/<ad>.json. Hafıza: hafiza/<küme>.json (küme başına ayrı).
#           sh bagla.sh --sohbet <oturum.json> <persona|-> <mesaj>   (21 Ara) sohbet turu: sohbet-plani.json'u yürütür (sohbet.sh)
set -e
B=$(cd "$(dirname "$0")" && pwd)
ES="$B/skillpack-eslestirici-dil"; DG="$B/skillpack-zincir-dogrulayici-dil"; PK="$B/../paketler"
H=${HAFIZA:-$B/hafiza}   # 21 Ara: sohbet kipinde her yuva hafızanın kendi geçici kopyasıyla çalışır
mkdir -p "$H" "$B/kayit"
hafiza_oku() { jq -n 'reduce inputs as $h ({}; . + $h)' "$H"/*.json 2>/dev/null || echo '{}'; }
# 21 Ara (usta 09:37: "aday zincirleri listelemesi, paketlerin gerçekten çalıştırıldığı anlamına gelmez"): KAYIT
# verilmişse her çağrı yürütme kaydına bir satır yazar: tur (calistirildi / aday-listelendi), paket, sürüm, girdi ve
# çıktı sha256, çıkış kodu.
kayit_yaz() {   # $1 tur, $2 paket klasörü, $3 girdi, $4 çıktı, $5 çıkış kodu, $6 ek alanlar (JSON)
  [ -n "$KAYIT" ] || return 0
  jq -c -n --arg t "$1" --arg p "$(basename "$2")" --arg v "$(jq -r '.version // ""' "$2/manifest.json")" \
     --arg gs "$(sha256sum "$3" | cut -d' ' -f1)" --arg cs "$(sha256sum "$4" | cut -d' ' -f1)" --argjson k "$5" --argjson e "$6" \
     '{tur:$t, paket:$p, surum:$v, girdi_sha256:$gs, cikti_sha256:$cs, cikis:$k} + $e' >> "$KAYIT"
}
zincir_kos() {   # $1 adım (eşleştirici planındaki "adim"), $2 örnek, $3 değer dosyası, $4 çalışma dizini, $5 aday sırası
  # 21 Ara: iç içe planı derinlik önce yürütür. Her girdi alanı ya örneğin başlangıç girdisinden ya alt adımın çıktı
  # alanından gelir. Aynı alt adım (aynı paket ve girdiler) bir zincirde birden çok kez geçerse bir kez çalışır; anahtar:
  # adımın çıktı alanı dışındaki planının sha256'sı, çıktı alanı her kullanımda paketin aynı sonucundan okunur.
  # Her adımın künye özeti plandakiyle tutmalı. Kayıtta her adım bir satır: anahtar ve girdi_anahtarlari (kaynaklar).
  ( K=$(jq -cS 'del(.cikti_alani)' "$1" | sha256sum | cut -c1-16)
    PAKET=$(jq -r .paket "$1"); CALAN=$(jq -r .cikti_alani "$1"); OZET=$(jq -r '.manifest_sha256 // .archive_sha256' "$1")
    if [ -f "$4/c-$K.json" ]; then
      jq -e --arg c "$CALAN" '.ok == true and (.result | has($c))' "$4/c-$K.json" >/dev/null || exit 1
      jq -c --arg c "$CALAN" '.result[$c]' "$4/c-$K.json" > "$3"; exit 0
    fi
    if [ "$(sha256sum "$PK/$PAKET/manifest.json" | cut -d' ' -f1)" != "$OZET" ]; then echo "aday $5: $PAKET özeti tutmuyor"; exit 1; fi
    echo '{}' > "$4/g-$K.json"; echo '[]' > "$4/k-$K.json"; BG=false
    for ALAN in $(jq -r '.girdiler | keys[]' "$1"); do
      jq -c --arg a "$ALAN" '.girdiler[$a]' "$1" > "$4/a-$K.json"
      if [ "$(jq -r 'has("baslangic")' "$4/a-$K.json")" = true ]; then
        jq -c --slurpfile o "$2" '$o[0].ornek.girdi[.baslangic]' "$4/a-$K.json" > "$4/v-$K.json"; BG=true
      else
        jq -c .adim "$4/a-$K.json" > "$4/s-$K-$ALAN.json"
        zincir_kos "$4/s-$K-$ALAN.json" "$2" "$4/v-$K.json" "$4" "$5" || exit 1
        jq -c --arg k "$(jq -cS 'del(.cikti_alani)' "$4/s-$K-$ALAN.json" | sha256sum | cut -c1-16)" '. + [$k] | unique' "$4/k-$K.json" > "$4/k2-$K.json" && mv "$4/k2-$K.json" "$4/k-$K.json"
      fi
      jq -c --arg a "$ALAN" --slurpfile v "$4/v-$K.json" '.[$a] = $v[0]' "$4/g-$K.json" > "$4/g2-$K.json" && mv "$4/g2-$K.json" "$4/g-$K.json"
    done
    ( cd "$PK/$PAKET" && python3 -B tool/main.py < "$4/g-$K.json" > "$4/c-$K.json" ) && KOD=0 || KOD=$?
    echo "aday $5: $PAKET girdi: $(cat "$4/g-$K.json" | head -c 600)"
    echo "aday $5: $PAKET çıktı (çıkış $KOD): $(cat "$4/c-$K.json" | head -c 600)"
    kayit_yaz calistirildi "$PK/$PAKET" "$4/g-$K.json" "$4/c-$K.json" "$KOD" "{\"aday\":$5,\"zincir\":true,\"anahtar\":\"$K\",\"girdi_anahtarlari\":$(cat "$4/k-$K.json"),\"baslangic_girdisi\":$BG}"
    jq -e --arg c "$CALAN" '.ok == true and (.result | has($c))' "$4/c-$K.json" >/dev/null || exit 1
    jq -c --arg c "$CALAN" '.result[$c]' "$4/c-$K.json" > "$3"
  )
}
esle_bir() {   # $1 ad, $2 örnek dosyası
  AD=$1; O=$2; T=$(mktemp -d)
  echo "=== $AD"
  # 1. eşleştirici: aday zincirler
  jq -c .sorgu "$O" > "$T/sorgu.json"; echo "eşleştirici girdi: $(cat "$T/sorgu.json")"
  ( cd "$ES" && python3 -B tool/main.py < "$T/sorgu.json" > "$T/es.json" ) && EK=0 || EK=$?
  echo "eşleştirici çıktı: $(cat "$T/es.json")"
  jq -c '.result.adaylar' "$T/es.json" > "$T/adaylar.json"
  kayit_yaz calistirildi "$ES" "$T/sorgu.json" "$T/es.json" "$EK" '{}'
  [ -z "$KAYIT" ] || jq -c '(.result.adaylar // []) | to_entries[] | {tur:"aday-listelendi", aday:.key, paket:.value.plan.adim.paket, surum:.value.plan.adim.surum}' "$T/es.json" >> "$KAYIT"
  ls "$H"/*.json >/dev/null 2>&1 || echo '{}' > "$H/_bos.json"
  # 2. doğrulayıcı sıra çağrısı
  hafiza_oku > "$T/hafiza.json"
  jq -c -n --slurpfile a "$T/adaylar.json" --slurpfile o "$O" --slurpfile h "$T/hafiza.json" \
     '{adaylar: $a[0], ornek: $o[0].ornek, hafiza: $h[0]}' > "$T/sira_girdi.json"
  ( cd "$DG" && python3 -B tool/main.py < "$T/sira_girdi.json" > "$T/sira.json" ) && EK=0 || EK=$?
  echo "doğrulayıcı sıra çıktısı: $(cat "$T/sira.json")"
  kayit_yaz calistirildi "$DG" "$T/sira_girdi.json" "$T/sira.json" "$EK" '{"cagri":"sira"}' 
  SONUC=bilmiyorum
  for I in $(jq -r '.result.sira[]?' "$T/sira.json"); do
    jq -c ".[$I]" "$T/adaylar.json" > "$T/aday.json"
    if [ "$(jq -r .adim_sayisi "$T/aday.json")" -gt 1 ]; then
      # 21 Ara: çok adımlı aday (eşleştiricinin iç içe planı) adım adım yürütülür (zincir_kos); tek adımlı yol değişmedi.
      mkdir -p "$T/z$I"; jq -c .plan.adim "$T/aday.json" > "$T/z$I/kok.json"
      if zincir_kos "$T/z$I/kok.json" "$O" "$T/z$I/deger.json" "$T/z$I" "$I"; then
        jq -c '{durum: "cikti", deger: .}' "$T/z$I/deger.json" > "$T/sonuc.json"
      else echo '{"durum":"hata"}' > "$T/sonuc.json"; fi
      echo "aday $I: zincir ($(jq -r .adim_sayisi "$T/aday.json") adım) sonuç: $(cat "$T/sonuc.json")"
    else
    PAKET=$(jq -r .plan.adim.paket "$T/aday.json"); CALAN=$(jq -r .plan.adim.cikti_alani "$T/aday.json")
    OZET=$(jq -r .plan.adim.manifest_sha256 "$T/aday.json")
    # 3. yürütücü: özeti denetle, paketi örneğin girdisiyle çalıştır
    if [ "$(sha256sum "$PK/$PAKET/manifest.json" | cut -d' ' -f1)" != "$OZET" ]; then
      echo "aday $I: $PAKET özeti tutmuyor"; echo '{"durum":"hata"}' > "$T/sonuc.json"
    else
      jq -c --slurpfile o "$O" '.plan.adim.girdiler | with_entries(.value = $o[0].ornek.girdi[.value.baslangic])' "$T/aday.json" > "$T/pg.json"
      ( cd "$PK/$PAKET" && python3 -B tool/main.py < "$T/pg.json" > "$T/pc.json" ) && KOD=0 || KOD=$?
      echo "aday $I: $PAKET girdi: $(cat "$T/pg.json")"
      kayit_yaz calistirildi "$PK/$PAKET" "$T/pg.json" "$T/pc.json" "$KOD" "{\"aday\":$I}"
      echo "aday $I: $PAKET çıktı (çıkış $KOD): $(cat "$T/pc.json")"
      jq -c --arg c "$CALAN" 'if .ok == true and (.result | has($c)) then {durum: "cikti", deger: .result[$c]} else {durum: "hata"} end' "$T/pc.json" > "$T/sonuc.json"
    fi
    fi
    # 4. doğrulayıcı zincir çağrısı
    hafiza_oku > "$T/hafiza.json"
    jq -c -n --slurpfile a "$T/aday.json" --slurpfile s "$T/sonuc.json" --slurpfile o "$O" --slurpfile h "$T/hafiza.json" \
       '{aday: $a[0], sonuc: $s[0], ornek: $o[0].ornek, hafiza: $h[0]}' > "$T/zg.json"
    ( cd "$DG" && python3 -B tool/main.py < "$T/zg.json" > "$T/zc.json" ) && EK=0 || EK=$?
    echo "doğrulayıcı zincir çıktısı: $(cat "$T/zc.json")"
    kayit_yaz calistirildi "$DG" "$T/zg.json" "$T/zc.json" "$EK" '{"cagri":"zincir","kaynak":"onceki"}' 
    # dönen kümelerin hafızası kendi dosyasına yazılır
    for KM in $(jq -r '.result.hafiza // {} | keys[]' "$T/zc.json"); do
      jq -c --arg k "$KM" '{($k): .result.hafiza[$k]}' "$T/zc.json" > "$H/$(echo "$KM" | tr '/' '_').json"
    done
    D=$(jq -r '.result.durum // "hata"' "$T/zc.json")
    if [ "$D" = "gecti" ]; then SONUC=gecti; [ -z "$SONUC_DOSYA" ] || jq -c .deger "$T/sonuc.json" > "$SONUC_DOSYA"; break; fi
  done
  rm -f "$H/_bos.json"
  echo "sonuç: $AD $SONUC"
  rm -rf "$T"
}
if [ "$1" = "--sohbet" ]; then shift; . "$B/sohbet.sh"; exit $?; fi
for AD in "$@"; do esle_bir "$AD" "$B/ornekler/$AD.json"; done
