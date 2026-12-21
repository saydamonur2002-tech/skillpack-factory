#!/bin/sh
# Emülatörde tarama (GitHub Actions, .github/workflows/android-prototip.yml).
# 1) APK kurulur, açılır; tam zincir telefona açılınca (files/zincir/.hazir) zincir uygulamanın ortamıyla koşar ve
#    çıktılar ci/ref'teki başvuru çıktılarıyla bayt bayt karşılaştırılır.
# 2) Mesajlar arayüzden gönderilir, cevaplar ekrandan okunur. 3) Sabit tohumlu monkey (500 olay); çökme ve ANR aranır.
set -u
P=org.skillpack.mobil
mkdir -p tarama/cihaz
orta() { grep -o "<node[^>]*$1[^>]*>" tarama/ekran.xml | head -1 | grep -o 'bounds="[^"]*"' | tr -c '0-9\n' ' ' | awk '{print int(($1+$3)/2), int(($2+$4)/2)}'; }
ekran() { adb shell uiautomator dump /sdcard/ekran.xml >/dev/null; adb pull /sdcard/ekran.xml tarama/ekran.xml >/dev/null; }
rc() { adb exec-out run-as $P "$@"; }

adb install -r app/build/outputs/apk/debug/app-debug.apk
adb logcat -c
adb shell am start -W -n $P/.NavActivity
sleep 5; adb exec-out screencap -p > tarama/1-acilis.png
s=$(date +%s)
var() { [ "$(adb shell run-as $P sh -c "'[ -f $1 ] && echo var'" | tr -d '\r')" = var ]; }
for i in $(seq 1 120); do var files/zincir/.hazir && break; var files/zincir-hazirlik-hata.txt && break; sleep 5; done
echo "-- hazırlık hatası:"; var files/zincir-hazirlik-hata.txt && rc cat files/zincir-hazirlik-hata.txt | head -20
echo "-- ortam denemesi:"
adb push ci/cihazda-ortam.sh /data/local/tmp/cihazda-ortam.sh >/dev/null
adb shell run-as $P sh /data/local/tmp/cihazda-ortam.sh
echo "zincir açıldı: $(rc cat files/zincir/.hazir 2>&1) ($(( $(date +%s) - s )) sn)"
rc du -sh files/zincir 2>&1 | tail -1

echo "== telefonda zincir"
adb push ci/cihazda-zincir.sh /data/local/tmp/cihazda-zincir.sh >/dev/null
adb shell run-as $P sh /data/local/tmp/cihazda-zincir.sh
echo "== başvuruyla karşılaştırma (ci/ref: Linux x86_64, Python 3.13.18, jq 1.7)"
ayni=0; farkli=0
for f in r-merhaba.json r-zephyrnedeme.json r-MK14nvergisi.json s8-cikti.txt $(cd ci/ref && ls o1.json.kayit/* o-zephyrnedeme.json.kayit/* o-MK14nvergisi.json.kayit/* s8.json.kayit/*) s8.json; do
  mkdir -p "tarama/cihaz/$(dirname "$f")"; rc cat "files/zincir/ci/$f" > "tarama/cihaz/$f" 2>/dev/null
  if cmp -s "ci/ref/$f" "tarama/cihaz/$f"; then echo "aynı   $f"; ayni=$((ayni+1)); else echo "FARKLI $f"; farkli=$((farkli+1)); fi
done
echo "aynı $ayni, farklı $farkli"
for f in r-merhaba.json r-zephyrnedeme.json r-MK14nvergisi.json; do echo "-- telefon $f:"; head -c 600 tarama/cihaz/$f; echo; done
echo "-- telefon 8 tur:"; cut -c1-160 tarama/cihaz/s8-cikti.txt
for f in e-merhaba.txt e-zephyr.txt e-mk14.txt s8-hata.txt; do rc cat files/zincir/ci/$f > tarama/cihaz/$f 2>/dev/null; echo "-- hata $f (son 15):"; tail -15 tarama/cihaz/$f; done

gonder() {
  ekran; g=$(orta 'text="Send a message"'); [ -n "$g" ] || g=$(orta 'content-desc="Text input"'); adb shell input tap $g; sleep 1
  adb shell input text "$1"; sleep 1
  ekran; d=$(orta 'content-desc="Send"'); if [ -n "$d" ]; then adb shell input tap $d; else adb shell input keyevent 66; fi
  sleep 60
}
gonder "merhaba"
gonder "zephyr%sne%sdemek?"
adb exec-out screencap -p > tarama/2-mesaj.png
ekran; cp tarama/ekran.xml tarama/2-mesaj.xml
echo "== arayüzde mesajlardan sonra ekrandaki metinler"; grep -o 'text="[^"]*"' tarama/2-mesaj.xml | grep -v 'text=""'

adb shell monkey -p $P -s 42 --throttle 100 --pct-syskeys 0 -v 500 > tarama/monkey.txt 2>&1 || true
sleep 2; adb exec-out screencap -p > tarama/3-monkey-sonrasi.png
adb logcat -d > tarama/logcat.txt
adb logcat -b crash -d > tarama/crash.txt || true
grep -nE "FATAL EXCEPTION|ANR in $P" tarama/logcat.txt > tarama/hatalar.txt || true
echo "hata satırı: $(wc -l < tarama/hatalar.txt)"; cat tarama/hatalar.txt
echo "== monkey (son 6)"; tail -6 tarama/monkey.txt
echo "== crash tamponu"; head -80 tarama/crash.txt
n=$(grep -n "ANR in $P" tarama/logcat.txt | head -1 | cut -d: -f1); [ -n "$n" ] && { echo "== ANR ayrıntısı"; sed -n "$n,$((n+25))p" tarama/logcat.txt; }
exit 0
