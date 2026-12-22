# Skillpack mobil (Android, deneme)

Sohbet arayüzü Google'ın Jetchat örneğinden alındı (android/compose-samples, Apache 2.0; yazı tipleri SIL OFL 1.1,
bkz. `ASSETS_LICENSE`). Adı ve örnek konuşmaları, kişileri, resimleri ve videoyu çıkarıldı; örnek içeriğe bağlı
cihaz testleri (androidTest) de çıkarıldı.

Mesaj `POST /v1/dil` ile dil arayüzüne gider (sunucu `--dil-katmani chain/dil/katalog --dil-python <python3.13>`
ile açılırsa). İleti en çok 4.096 bayttır; taşan ileti kesilmez, 413 ile reddedilir. İleti önce genel katmandan
(text-normalize 0.1.1) geçer, sonra dört yuva aynı anda başlar; yürütücü (`skillchain/yurutucu.py`) S1–S9'u işletir
ve her paketi beceri çalıştırıcısından çağırır. Küme hafızası `<--veri>/dil-hafiza` altında kalıcıdır. Yanıt arayüzün
gösterdiği sonuçtur (`baslik`, `metin`, `satirlar`, `yuvalar`); geçmeyen yuva için yalnız "bilmiyorum" yazılır.

Bu klasördeki uygulama eski yanıtı (divkit-cevap koşusu) bekler; yeni yanıta uyarlanmadı.

Sunucu (`python -m skillchain.sunucu calistir ...`) yalnız bilgisayarın geri döngü adresinde dinler. Emülatör bu
adrese 10.0.2.2 üzerinden ulaşır; şifresiz HTTP yalnız bu adres için açık. Sunucu dışarı açılmaz.

Durum: derlenmedi, cihazda ya da emülatörde denenmedi (bu ortamda Android SDK yok).

    ./gradlew assembleDebug -PskillpackAnahtar=<anahtar>
