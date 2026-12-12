# Sektör 10: İlaç üretimi

Tarih: 2026-12-12. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı toplu, en sonda.

## Yeni beceriler (0.1.0, ilk hakem koşusunda PASS, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| half-life | 40 | N = N0·(1/2)^(t/T½); r tam sayıysa kesin, değilse Decimal prec 50 ln/exp; r ≥ 200 → 0. Kaynak: U.S. NRC sözlüğü |
| dissolution-f2 | 37 | f1, f2 ve similar/not_similar (f1 ≤ 15, f2 ≥ 50, yuvarlanmamış değerle). FDA'nın nokta seçimi koşulları uygulanmaz. Kaynak: FDA IR çözünme kılavuzu (1997) |
| content-uniformity-av | 35 | AV = abs(M − X̄) + k·s; yalnız n = 10 (k 2.4) ve n = 30 (k 2.0); n = 30'da L2 (0.75M–1.25M); T ≤ 101.5 varsayımı. Kaynak: FDA ICH Q4B Annex 6 |

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

010-01 parti verim uzlaştırması, 010-02 stabilite çekim takvimi, 010-03 yarı ömür, 010-04 tablet formülasyonu, 010-05 çözünme analizi (tek profil),
010-06 çözünme f2 (çok parti), 010-07 içerik tekdüzeliği, 010-08 ortam izleme, 010-09 seri seyreltme, 010-10 kalibrasyon takvimi.

Taramadan sapma: 010-08'de table-threshold-flag iki kez (uyarı 25, aksiyon 50). 010-10'da bugün planda sabit 2026-12-12.

## Bozuk veri durdurma

- 010-03 yarı ömür 0 → `hesapla`.
- 010-07 9 birim (n 10 değil) → `av`.
- 010-05 aynı zaman noktası iki kez → `kiyasla`.

Kalite kapısı GECTI: 010-03, 010-06, 010-07.

## Açık noktalar

- dissolution-f2: karar yuvarlanmamış f2 ile verilir; 010-06'da f2 = 49.9957 ekranda 50.00 görünür ama not_similar.
- content-uniformity-av: 010-07'de girdi sınırı (12 satır) yüzünden yalnız n = 10 sınandı; n = 30 ve L2 yalnız vektörlerde sınandı.
- 010-04 ve 010-09: table-column-round listede yok; miktarlar 8 basamakta kalır (ör. 15.20833333).
- Üç sözleşme de isteğe bağlı alanın JSON null verilmesi konusunda sessiz; BABİL geçersiz saydı, vektör yazılmadı.
- table-threshold-flag yalnız upper verilince low yazılmaması açık değil; table-group-count ondalık deseninin hangi hücrelere uygulandığı açık değil.
- Kaynaklar ağsız ortamda bellekten yazıldı; ICH Q4B Annex 6 kılavuzunun yılı yazılmadı.
