# Skillpack mobil (Android, deneme)

Sohbet arayüzü Google'ın Jetchat örneğinden alındı (android/compose-samples, Apache 2.0; yazı tipleri SIL OFL 1.1,
bkz. `ASSETS_LICENSE`). Adı ve örnek konuşmaları, kişileri, resimleri ve videoyu çıkarıldı; örnek içeriğe bağlı
cihaz testleri (androidTest) de çıkarıldı.

Cevaplar DivKit ile çizilir (com.yandex.div:div, Apache 2.0, Copyright 2022 YANDEX LLC). Görünüm sunucudaki
şablonlardadır (`chain/mobil/sablonlar.json`: sohbet_balonu, kart, tablo); `divkit-cevap` paketi cevabı K/Z/B ya da
"sayılmaz" etiketiyle şablona yerleştirir, uygulama gelen belgeyi `Div2View` ile çizer.

Mesaj `POST /v1/dil` ile dil katmanına gider (sunucu `--dil-katmani <dil-skillpack> --dil-python <python3 klasörü>`
ile açılırsa). Zinciri dil katmanı seçer (eşleştirici, zincir doğrulayıcı, kendi yürütücüsü `bag/bagla.sh`); cevap
en çok Z, cevap yoksa B etiketiyle karta yerleşir.

Sunucu (`python -m skillchain.sunucu calistir ...`) yalnız bilgisayarın geri döngü adresinde dinler. Emülatör bu
adrese 10.0.2.2 üzerinden ulaşır; şifresiz HTTP yalnız bu adres için açık. Sunucu dışarı açılmaz.

Durum: derlenmedi, cihazda ya da emülatörde denenmedi (bu ortamda Android SDK yok).

    ./gradlew assembleDebug -PskillpackAnahtar=<anahtar>
