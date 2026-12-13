# Sektör 27: Gayrimenkul satış

Tarih: 2026-12-13. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz).

## Yeni beceri (0.1.0, hakem PASS ilk koşuda, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| loan-amortization-schedule | 40 | Annüite A = P·i/(1−(1+i)^−n), i = 0 iken P/n; taksit ve faiz half_up; son dönem kalanı sıfırlar (son taksit farklı olabilir); oran dönem başına oran; 1 ≤ n ≤ 600, toplam ≤ 6000 satır; son dönemden önce kalan eksiye düşerse geçersiz; yeni tablo döner |

Taramadaki sales-comparison-adjust ve income-capitalization hiçbir uygulamada kullanılmadığı için üretilmedi.

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

027-01 m² birim fiyat, 027-02 kira getirisi, 027-03 kira çarpanı, 027-04 kredi taksit planı, 027-05 tapu masrafları,
027-06 kademeli komisyon, 027-07 fiyat tahmini (regresyon), 027-08 yatırım analizi, 027-09 bölge fiyat endeksi, 027-10 CRM.

Taramadan sapma:
- 027-08: npv-irr-calc bir çağrıda tek proje işliyor ve sonuçları birleştirecek beceri yok; zincir iki kola ayrıldı (iki okuma, iki hesap, iki xlsx). İkinci kitap beklenende `ek_kitaplar` altında; zincir denetim betiği bunu da karşılaştıracak biçimde genişletildi, iki kitap da ESIT.
- 027-03: adında "brüt getiri" geçiyor ama getiri 027-02'de; bu zincir yalnız çarpanı hesaplar.

## Bozuk veri durdurma

- 027-03 yıllık kira 0 (payda sıfır) → `carpan`.
- 027-04 vade 0 → `plan`.
- 027-09 tarih 2026-02-30 → `donem`.

Kalite kapısı GECTI: 027-03, 027-04, 027-09.

## Açık noktalar (usta kararı)

- loan-amortization-schedule: taksit yukarı yuvarlanınca küçük anapara ve uzun vadede kalan son dönemden önce eksiye düşer ve girdi geçersiz olur (ör. 1000 / %1 / 600 dönem). Gerçekçi konut kredilerinde sorun çıkmaz ama 600 dönem sınırı pratikte daha dardır. Seçenek: kalanı sıfıra kırpıp planı kısaltmak.
- npv-irr-calc'ın proje sütunu yok; birden çok yatırım tek tabloda işlenemiyor.
- table-column-divide: payın 0 olması açıkça geçerli yazılmamış (027-02'de kullanıldı, sonuç 0).
- Bütün fiyat, kira, faiz, vade, harç, komisyon, nakit akışı ve tarih verileri uydurma örnektir.
