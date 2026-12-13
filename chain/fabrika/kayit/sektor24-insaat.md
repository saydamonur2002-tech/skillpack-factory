# Sektör 24: İnşaat taahhüt

Tarih: 2026-12-13. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| progress-payment | 39 | Kümülatif tutar = q × P (half_up), dönem = kümülatif − önceki; q > Q geçersiz; önceki kümülatiften büyükse dönem negatif yazılır; önceki tutar decimals basamağında olmalı; vergi, stopaj, teminat, avans kapsam dışı |
| critical-path-method | 40 | Yalnız FS, gecikmesiz; öncüller `;` ile; ES, EF, LS, LF, toplam bolluk, kritik (true/false); döngü, bilinmeyen ya da kendine öncül, yinelenen kimlik geçersiz; değerler kesin, en kısa yazım |
| earned-value-metrics | 40 | CV, SV, CPI, SPI, EAC = BAC/CPI, VAC; BAC sütun ya da sabit; sıfır paydada hata değil boş hücre; tutar ve indeks için ayrı basamak |
| rebar-weight | 40 | π·d²·L·n·ρ / 4 000 000 kg; π 50 basamaklı sabit (blast-design-charge ile aynı); yoğunluk girdi, 7850 gömülü değil; adet tam sayı ≥ 1; bindirme, kanca, fire kapsam dışı |

Taramadaki price-escalation hiçbir uygulamada kullanılmadığı için üretilmedi. progress-payment taramada yeni beceri listesinde yoktu ama 024-01'de kullanılıyordu; tanımı beceriler.json'dan alındı.

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

024-01 metraj ve hakediş, 024-02 maliyet tahmini (join), 024-03 kritik yol (11 iş, T = 103), 024-04 kazanılmış değer, 024-05 donatı metrajı,
024-06 beton hacmi, 024-07 taşeron kesintileri, 024-08 sipariş takibi, 024-09 kalıp alanı, 024-10 hava kaybı.

Taramadan sapma:
- 024-06: table-column-multiply iki kez (en × boy, sonra × yükseklik).
- 024-07: sıra çarp → yuvarla → çıkar. Taramadaki çarp → çıkar → yuvarla sırasında tam yarı kuruşta kesinti ve net ikisi de yukarı yuvarlanıp toplamları brütü 1 kuruş aşıyordu (64321.50 × 0.07 = 4502.505).
- 024-04: eac ve vac boş hücre alabildiği için xlsx'te metin sütunu.

## Bozuk veri durdurma

- 024-01 gerçekleşen miktar sözleşme miktarından büyük → `hakedis`.
- 024-03 döngü (A'nın öncülü B, B'nin öncülü A) → `cpm`.
- 024-05 adet 0 → `agirlik`.

Kalite kapısı GECTI: 024-01, 024-03, 024-05.

## Açık noktalar (usta kararı)

- earned-value-metrics: tanımsız değer (AC = 0, PV = 0, EV = 0) hata yerine boş hücre. Tasarım seçimi; boş hücre sonraki sayısal adımda hata verir.
- progress-payment: önceki tutarın `decimals` basamağında olma kuralı Tasarım'ın eklemesi (dönem + önceki = kümülatif her satırda tam tutsun diye).
- 024-10: bölen 12 plana gömülü (dönemin planlı gün sayısı); girdi 12 satır değilse oran yanlış olur, hiçbir beceri yakalamaz.
- table-group-sum anahtarı metin olarak karşılaştırır: `8` ile `8.0` ayrı grup olur.
- Bütün metraj, fiyat, süre, EVM, donatı, kesinti, tarih ve hava verileri uydurma örnektir. Kaynaklar (FAR 52.232-5, GAO-16-89G, GAO-20-195G) ağsız doğrulanamadı.
