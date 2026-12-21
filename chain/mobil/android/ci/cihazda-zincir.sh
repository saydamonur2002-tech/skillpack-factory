#!/system/bin/sh
# Telefonda (adb run-as org.skillpack.mobil) zinciri uygulamanın kendi ortamıyla (files/zincir/kos.sh) koşar.
# Başvuru koşusunun aynısı: üç tek mesaj ve 8 turluk sohbet; çıktılar files/zincir/ci altına, oturum adları başvurudakiyle aynı.
K=/data/user/0/org.skillpack.mobil/files/zincir
C=$K/ci; rm -rf "$C"; mkdir -p "$C"; cd "$C"
s=$(date +%s)
sh $K/kos.sh --sohbet $C/o1.json bilge "merhaba" > $C/r-merhaba.json 2> $C/e-merhaba.txt; echo "merhaba çıkış $?"
sh $K/kos.sh --sohbet $C/o-zephyrnedeme.json bilge "zephyr ne demek?" > $C/r-zephyrnedeme.json 2> $C/e-zephyr.txt; echo "zephyr çıkış $?"
sh $K/kos.sh --sohbet $C/o-MK14nvergisi.json bilge "MK-14'ün vergisi" > $C/r-MK14nvergisi.json 2> $C/e-mk14.txt; echo "MK-14 çıkış $?"
: > $C/s8-cikti.txt
for pm in "bilge:merhaba" "bilge:dosyayı sil" "asi:dosyayı sildin mi?" "soytari:kitabı okudun mu?" "kahraman:çalışma mekaniğini anlat" "sevgili:onu yaz" "yonetici:kitabı okudum" "bakici:bugün çok yoruldum"; do
  p=${pm%%:*}; m=${pm#*:}
  sh $K/kos.sh --sohbet $C/s8.json "$p" "$m" >> $C/s8-cikti.txt 2>> $C/s8-hata.txt; echo "tur [$p] $m çıkış $?"; echo >> $C/s8-cikti.txt
done
echo "süre $(( $(date +%s) - s )) sn"
