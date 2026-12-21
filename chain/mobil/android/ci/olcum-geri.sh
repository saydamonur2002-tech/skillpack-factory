#!/bin/sh
# 159 ölçümü (21 Ara, usta "Geriye doğru git"): 0.2.1 APK (Linux jq 1.7) emülatörde. Paket, plan, uygulama değişmez; yalnız ölçer.
# A) Uygulamanın kendi süreciyle: arayüzden "merhaba" gönderilir; cevap ekrandan, zincirin bıraktığı geçici klasör
#    (files/zincir/tmp) ve son-hata.txt olduğu gibi okunur.
# B) adb run-as kabuğuyla (uygulamanın kullanıcısı, kos.sh'nin ortamı): her program tek tek, sonra bagla.sh sh -x ile.
set -u
P=org.skillpack.mobil
rc() { adb exec-out run-as $P "$@"; }
var() { [ "$(adb shell run-as $P sh -c "'[ -f $1 ] && echo var'" | tr -d '\r')" = var ]; }
orta() { grep -o "<node[^>]*$1[^>]*>" ekran.xml | head -1 | grep -o 'bounds="[^"]*"' | tr -c '0-9\n' ' ' | awk '{print int(($1+$3)/2), int(($2+$4)/2)}'; }
ekran() { adb shell uiautomator dump /sdcard/ekran.xml >/dev/null; adb pull /sdcard/ekran.xml ekran.xml >/dev/null; }
adb install -r skillpack-prototip-apk/app-debug.apk
adb shell am start -W -n $P/.NavActivity
for i in $(seq 1 120); do var files/zincir/.hazir && break; var files/zincir-hazirlik-hata.txt && break; sleep 5; done
echo "== .hazir: $(rc cat files/zincir/.hazir 2>&1)"; echo "== hazırlık hatası:"; rc cat files/zincir-hazirlik-hata.txt 2>&1 | head -20
echo "== kos.sh (telefondaki, olduğu gibi):"; rc cat files/zincir/kos.sh
echo "== bin bağları:"; rc ls -l files/zincir/bin files/zincir/leibniz-cikti 2>&1
echo "== A) uygulama süreci: arayüzden merhaba"
ekran; g=$(orta 'text="Send a message"'); [ -n "$g" ] || g=$(orta 'content-desc="Text input"'); adb shell input tap $g; sleep 1
adb shell input text merhaba; sleep 1
ekran; d=$(orta 'content-desc="Send"'); if [ -n "$d" ]; then adb shell input tap $d; else adb shell input keyevent 66; fi
sleep 60; ekran
echo "-- ekrandaki metinler:"; grep -o 'text="[^"]*"' ekran.xml | grep -v 'text=""'
echo "-- son-hata.txt:"; rc cat files/zincir/son-hata.txt 2>&1
echo "-- tmp (zincirin bıraktığı geçici klasör):"; rc ls -la files/zincir/tmp 2>&1
for w in $(rc ls files/zincir/tmp 2>/dev/null | tr -d '\r'); do
  echo "--- tmp/$w:"; rc ls -la files/zincir/tmp/$w 2>&1
  for f in sira a.json g.json; do echo "---- $f:"; rc cat files/zincir/tmp/$w/$f 2>&1 | head -c 800; echo; done
done
echo "-- logcat (SIGSYS, seccomp, audit):"; adb logcat -d | grep -iE 'sigsys|seccomp|audit|bad system|signal 31' | tail -30
echo "== C) uygulama süreci, parça parça (kos.sh geçici olarak ölçüm betiğiyle değiştirildi)"
adb push ci/olcum-uygulama.sh /data/local/tmp/olcum-uygulama.sh >/dev/null
adb shell run-as $P cp files/zincir/kos.sh files/zincir/kos.sh.asil
adb shell run-as $P cp /data/local/tmp/olcum-uygulama.sh files/zincir/kos.sh
ekran; g=$(orta 'text="Send a message"'); [ -n "$g" ] || g=$(orta 'content-desc="Text input"'); adb shell input tap $g; sleep 1
adb shell input text olcum; sleep 1
ekran; d=$(orta 'content-desc="Send"'); if [ -n "$d" ]; then adb shell input tap $d; else adb shell input keyevent 66; fi
sleep 90; ekran
echo "-- ekrandaki metinler:"; grep -o 'text="[^"]*"' ekran.xml | grep -v 'text=""'
echo "-- olcum-uygulama.txt:"; rc cat files/zincir/olcum-uygulama.txt 2>&1
echo "-- son-hata.txt:"; rc cat files/zincir/son-hata.txt 2>&1
adb shell run-as $P cp files/zincir/kos.sh.asil files/zincir/kos.sh
echo "-- asıl kos.sh geri kondu: $(rc cmp files/zincir/kos.sh files/zincir/kos.sh.asil && echo aynı)"
echo "-- run-as kabuğunun süreci: $(adb shell run-as $P grep -E '^(Seccomp|Seccomp_filters|NoNewPrivs)' /proc/self/status | tr '\r\n' '  ')"
echo "== B) run-as kabuğu"
adb push ci/olcum-cihazda.sh /data/local/tmp/olcum-cihazda.sh >/dev/null
adb shell run-as $P sh /data/local/tmp/olcum-cihazda.sh
exit 0
