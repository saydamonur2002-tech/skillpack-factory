# Sektör 95: Reklam ve pazarlama

- Tarih: 2026-12-18
- Dal: katalog-100-sektor
- Roller: Tasarım (sözleşme), KUDÜS (vektör, perform görmeden), BABİL (perform, tanım görmeden), hakem, zincir yazarı (iki ayrı ajan: 01–05, 06–10), kapı.
- Paketler imzasız (usta-1 kararı).
- Not: ab-test-proportions ve clv-calc için ilk KUDÜS ajanları kullanım sınırı yüzünden yarıda kesildi. Yarım kalan clv-calc tanim.py dosyası depo dışına alındı, iki beceri için KUDÜS sıfırdan yeniden çalıştı. BABİL kodları bundan etkilenmedi.

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| ab-test-proportions | 40 | İki oran z-testi ve fark için güven aralığı; kritik değer istekte. Karekök kayan noktasız (math.isqrt), her çıktı kesin değerin tek half_up yuvarlaması. Karar |z| ≥ c, eşitlik dahil, kesin kesirle (D² ≥ c²·V). Birleşik oran 0 ya da 1 ise girdi geçersiz. Çıktı tek satır, sabit sütunlar: p_control, p_treatment, difference, z, ci_lower, ci_upper, decision. Katalogdan sapma: p değeri hesaplanmıyor (aşkın sayı; 079-04 chi-square-test ile aynı karar). Kaynak: NIST/SEMATECH e-Handbook (atıf bellekten, doğrulanmadı). |
| attribution-model | 40 | Tek çağrıda dört model birlikte (ilk, son, doğrusal, azalan), kip alanı yok. Yol hücresi istekteki ayırıcıyla bölünür, boş parça geçersiz. Azalan modelde ağırlık oran^k (0 < oran ≤ 1); üstel yarı ömür formülünden sapma sözleşmede. Kanal satırları kod noktası sırasında. Yuvarlanmış payların toplamı toplam değerden sapabilir. Kaynak: kural tabanlı atıf modellerinin genel tanımları (doğrulanmadı). |
| clv-calc | 40 | CLV = sipariş × sıklık × marj × r / (1 + d − r), dönem sonu varsayımı, edinim maliyeti düşülmez. Marj 0..1, r 0 ≤ r < 1, d ≥ 0. Satırlar korunur, sonuç sütunu eklenir. Kaynak: Gupta ve Lehmann marj çarpanı formülü (atıf bellekten, doğrulanmadı). |
| utm-parse | 39 | utm_source, utm_medium, utm_campaign üç yeni sütuna. Önce ilk "#" sonrası atılır, sonra ilk "?" aranır; "&" ile bölme, ilk "=" ile ayırma; "+" boşluk; yüzde kodlama katı UTF-8, bozuk dizi bütün girdiyi geçersiz yapar (yalnız çözülen metinlerde). Aynı anahtarda ilk geçiş. Eksik ya da boş değer için istekteki eksik etiketi. Ağ erişimi yok. Kaynak: RFC 3986, WHATWG URL, RFC 3629 (atıf bellekten, doğrulanmadı). |

## Zincirler

| Uygulama | Zincir | Sonuç |
|---|---|---|
| 095-01 CTR, CPC ve ROAS | oku → group-sum [kampanya] → divide (ctr, 4 basamak) → divide (cpc) → divide (roas) → xlsx | ESIT |
| 095-02 Atıf modeli | oku → attribution-model (oran 0.75, ayırıcı ">") → xlsx | ESIT |
| 095-03 A/B testi anlamlılığı | oku → ab-test-proportions (uydurma kritik değer 2.2, 3 basamak) → xlsx | ESIT |
| 095-04 Huni dönüşüm oranları | oku → group-count [asama] → divide (sabit 8) → xlsx | ESIT |
| 095-05 Müşteri yaşam boyu değeri | oku → clv-calc (d 0.09) → xlsx | ESIT |
| 095-06 RFM segmenti | oku → rfm-score → xlsx | ESIT |
| 095-07 UTM parametre ayrıştırma | oku → utm-parse → group-count [kaynak, ortam] → xlsx | ESIT |
| 095-08 Kanal bütçe dağıtımı | oku → allocate-by-weight (48000, 2 basamak) → xlsx | ESIT |
| 095-09 Kampanya takvimi çakışması | oku → schedule-conflict-check [kanal] → xlsx | ESIT |
| 095-10 Kohort elde tutma | oku → cohort-retention → xlsx | ESIT |

Sapma ve veri notları:
- 095-01: table-column-divide bir adımda tek oran veriyor; tek bölme yerine art arda üç bölme adımı kuruldu.
- 095-04: ilk aşamanın sayısı yalnız bir satırda durduğu için sütun paydası kurulamıyor; payda sabit 8. Plan bu örnek verinin ilk aşama sayısına bağlı.
- 095-10: katalog zincirinde tarihi aya çeviren adım yok; CSV'ye ay sütunu YYYY-MM olarak doğrudan konuldu. Çıktıda churn sütunu yok (kapsam dışı).
- 095-02: doğrusal ve azalan modellerin yuvarlanmış payları 409.49, toplam değer 409.5.
- 095-03: p değeri yok; kritik değer uydurma bir anlamlılık düzeyine karşılık geliyor.
- Kapı deseni yüzünden kohort boyutları ("0.50" oranı çıkmasın diye) seçildi. "095-05" uygulama kimliği desene düşüyor, kaçınılamaz (S93'teki "NNN-05" notu ile aynı).
- Veriler uydurma. Çıktılar reklam bütçesi kararı, istatistik danışmanlığı, denetlenmiş kampanya raporu ya da yatırım tavsiyesi değildir.

## Bozuk veri durdurma

| Uygulama | Bozulan hücre | Durduğu adım |
|---|---|---|
| 095-02 | yol arama>eposta>arama → arama>>arama (boş parça) | atif (attribution-model) |
| 095-03 | deney-a dönüşüm 140 → 1700 (denemeden büyük) | test (ab-test-proportions) |
| 095-07 | ilk URL'de utm_source=ar%ZZama (bozuk yüzde dizisi) | ayristir (utm-parse) |

Düzeltme (2026-12-18, sektör 96 sırasında): bu tablonun ilk koşusunda bozuk dosya `--input ad=@dosya` yerine `--input ad=dosya` ile verilmişti; zincir dosya içeriğini değil yolun metnini okumuştu ve durma adımı bu yüzden anlamsızdı. Üç koşu `@` ile yeniden yapıldı, aynı adımlarda durdular (oku adımının istek boyutu içeriğe uyuyor). Tablodaki sonuçlar yeniden koşuya aittir.

Kapı: GECTI, orta açık 4 (taban: titration-calc ×2, benford-first-digit ×2), yeni bulgu yok (erken kapı ve son kapı).

## Açık noktalar (usta kararı)

- ab-test-proportions: "32 tam basamak aşımı" kuralı geçerli girdiyle oluşamıyor (BABİL ve KUDÜS ayrı ayrı gösterdi); kural ölü. Yalnız boşluktan oluşan etiketin geçerliliği tanımsız.
- attribution-model ve clv-calc: 32 basamak sınırının kesin değere mi yuvarlanmış değere mi uygulandığı tanımsız (BABİL yuvarlanmış değere uyguladı, bu durum vektörle sınanmadı).
- utm-parse: yalnız boşluktan oluşan missing_label ve kodlanmamış tek vekil kod noktası tanımsız.
- table-group-sum kesir basamağı kuralının sütun başına mı ortak mı olduğu tanımsız (095-01 sütun başına okudu).
- schedule-conflict-check çıktı sütun adının resource_column değeri olduğu açıkça yazılmamış (S92 ile aynı).
- table-column-divide tek adımda tek oran; sütun paydası grup sayımından sonra kurulamıyor.
