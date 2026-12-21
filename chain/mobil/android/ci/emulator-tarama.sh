#!/bin/sh
# Emülatörde hata taraması (GitHub Actions, .github/workflows/android-prototip.yml): APK kurulur, açılır, bir mesaj
# yazılıp gönderilir, cevap ekrandan okunur, sabit tohumlu monkey (500 olay) koşar; logcat'te çökme ve ANR aranır.
set -u
mkdir -p tarama
orta() { grep -o "<node[^>]*$1[^>]*>" tarama/ekran.xml | head -1 | grep -o 'bounds="[^"]*"' | tr -c '0-9\n' ' ' | awk '{print int(($1+$3)/2), int(($2+$4)/2)}'; }
ekran() { adb shell uiautomator dump /sdcard/ekran.xml >/dev/null; adb pull /sdcard/ekran.xml tarama/ekran.xml >/dev/null; }

adb install -r app/build/outputs/apk/debug/app-debug.apk
adb logcat -c
adb shell am start -W -n org.skillpack.mobil/.NavActivity
sleep 5; adb exec-out screencap -p > tarama/1-acilis.png

ekran; g=$(orta 'text="Send a message"'); echo "giriş alanı: $g"; adb shell input tap $g; sleep 1
adb shell input text "zephyr%sne%sdemek"; sleep 1
ekran; d=$(orta 'content-desc="Send"'); [ -n "$d" ] || d=$(orta 'text="Send"')
echo "ekrandaki düğme adları:"; grep -o 'content-desc="[^"]*"' tarama/ekran.xml | grep -v 'content-desc=""' | sort -u
if [ -n "$d" ]; then echo "gönder: $d"; adb shell input tap $d; else echo "gönder düğmesi yok, klavyenin Gönder tuşu"; adb shell input keyevent 66; fi
sleep 20
adb exec-out screencap -p > tarama/2-mesaj.png
ekran; cp tarama/ekran.xml tarama/2-mesaj.xml
echo "== mesajdan sonra ekrandaki metinler"; grep -o 'text="[^"]*"' tarama/2-mesaj.xml | grep -v 'text=""'

adb shell monkey -p org.skillpack.mobil -s 42 --throttle 100 --pct-syskeys 0 -v 500 > tarama/monkey.txt 2>&1 || true
sleep 2; adb exec-out screencap -p > tarama/3-monkey-sonrasi.png
adb logcat -d > tarama/logcat.txt
adb logcat -b crash -d > tarama/crash.txt || true
grep -nE "FATAL EXCEPTION|ANR in org.skillpack" tarama/logcat.txt > tarama/hatalar.txt || true
echo "hata satırı: $(wc -l < tarama/hatalar.txt)"; cat tarama/hatalar.txt
echo "== monkey (son 15)"; tail -15 tarama/monkey.txt
echo "== crash tamponu"; head -120 tarama/crash.txt
echo "== AndroidRuntime"; grep -n "AndroidRuntime" tarama/logcat.txt | head -60 || true
exit 0
