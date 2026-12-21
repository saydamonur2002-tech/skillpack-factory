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

Telefonda (sunucuya 3 sn içinde ulaşılamazsa) mesaj cihazda karşılanır (`internet/Cihazda.kt`): mesajın ilk
sözcüğü `skillpack-dil-internet-esle` 0.1.0'ın kaynak listesiyle (paketin `assets/kaynak-katmanlari.txt` dosyası,
değiştirilmeden `app/src/main/assets/internet-esle/` altında) internetten eşlenir. İşlev paketin `islev_cagri`'sıyla
aynıdır (`internet/InternetEsle.kt`); birim testi paketin vektör girdilerinde paketin kendi çıktısıyla bayt bayt
karşılaştırır. 1-5. katmanda bulunmazsa 6. katman genel internettir: sözcük için Google araması bağlantısı verilir
(gündelik), dokununca telefonun tarayıcısında açılır.

Durum (prototip 0.1.0, 21 Ara 2026): bu ortamda Android SDK indirilemiyor ve KVM yok; uygulama burada derlenmedi.
Derleme ve emülatör taraması `.github/workflows/android-prototip.yml` ile GitHub'da koşar.

    ./gradlew assembleDebug -PskillpackAnahtar=<anahtar>
