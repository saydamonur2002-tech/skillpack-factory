# Sektör 75: Kurs ve eğitim merkezleri

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| exam-net-score | 40 (pytest 40 passed) | Yanlış götürülü net ve puan: net = doğru − yanlış / k, puan = taban + net × net başına puan; puan kesin netten hesaplanır, yuvarlanmış netten değil. Doğru ve yanlış hücresi `^(0|[1-9][0-9]{0,31})$` (baştaki sıfır, ondalık, işaret geçersiz). `wrong_per_correct` JSON tam sayı 1–10 ya da `null` (götürüsüz). İsteğe bağlı `question_count` denetim parametresi: doğru + yanlış > soru sayısı olan tek satır bütün girdiyi geçersiz yapar. Taban ≥ 0, net başına puan > 0. `net_decimals` ve `score_decimals` ayrı, 0–8, half_up; eksi net ve eksi puan kırpılmaz, -0 yazılmaz. Kaynak: çoktan seçmeli sınavlarda yaygın yanlış götürü hesabı (atıf bellekten, doğrulanmadı) |

## Zincirler

075-01 devam oranı, 075-02 kurs ücreti taksit planı, 075-03 sınıf doluluğu, 075-04 kurs tahsilatı, 075-05 deneme sınavı net puanı, 075-06 online sınav, 075-07 kayıt dönüşüm oranı, 075-08 sertifika hak kazanma, 075-09 ders programı çakışması, 075-10 dönem gelir özeti: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma ve veri tasarımı notları:
- 075-07'de tarama table-join içermediği için kampanyanın başvuru sayısı her kayıt satırında yinelenen bir sütunda tutuldu; kaydı sıfır olan kampanya tabloda görünmez.
- 075-01'de yalnız katılım satırları sayılır; hiç katılmayan kursiyer tabloda görünmez. Payda sabit 8 ders.
- 075-03 ve 075-08'de kapasite ya da kursiyer satırı olmayanlar ve hiç kaydı ya da modülü olmayanlar table-join'de sessizce düşer (beklenende yazılı).
- 075-08'de iki girdi için iki csv-table-read adımı var.
- 075-09'da çakışma derslik bazında; aynı eğitmenin iki derslikteki çakışması bu zincirde raporlanmaz.

## Bozuk veri durdurma

- 075-05 doğru + yanlış = 41, soru sayısı 40'ı aşıyor → `puanla` (exam-net-score).
- 075-05 doğru "021" (baştaki sıfır) → `puanla` (exam-net-score).
- 075-06 doğru "20.0" (ondalık) → `puanla` (exam-net-score).

Kalite kapısı GECTI (runs/075-kapi; yeni dosyalar git dizinine eklendikten sonra). Açık dört orta bulgu önceki sektörlerden; yeni bulgu yok.

## Açık noktalar (usta kararı)

- exam-net-score'da baştaki sıfır yasağı yalnız doğru ve yanlış hücrelerinde; taban ve net başına puan ortak ondalık desenle "002.0" kabul ediyor.
- Sıfır sayılı grup (hiç katılmayan kursiyer, kaydı olmayan kampanya) table-group-count çıktısında görünmez; 075-01, 075-07 ve 075-08'de bu yüzden bazı kişiler ve kampanyalar rapordan düşüyor.
- İç birleştirmede sessiz düşme 075-03 ve 075-08'de de sürüyor.
- table-threshold-flag sözleşmesi "yuvarlanmış değeri karşılaştırır" demiyor, yalnız sayısal karşılaştırma diyor; zincir notlarımdaki ifade bu beceri için kesin değil (zincir ajanı notu).
- Yeni becerinin kaynak atfı bellekten; yayınla karşılaştırılmadı.
- Hiçbir çıktı resmî sınav sonucu, yerleştirme puanı, sertifika kararı, kredi teklifi ya da mali tavsiye değildir; katsayılar, eşikler, oranlar ve tutarlar uydurma örnektir.
