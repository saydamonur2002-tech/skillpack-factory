# Sektör 87: Yazılım

- Tarih: 2026-12-18
- Dal: katalog-100-sektor
- Roller: Tasarım (sözleşme), KUDÜS (vektör, perform görmeden), BABİL (perform, tanım görmeden), hakem, zincir yazarı (iki ayrı ajan: 01–05, 06–10), kapı.
- Paketler imzasız (usta-1 kararı).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| dora-metrics | 40 | Dağıtım, commit, durum ve geri gelme sütunları, iki etiketli durum nesnesi, dönem başı ve sonu (iki uç dahil), decimals. Çıktı tek satır: deployment_frequency (dönem içi dağıtım / gün), lead_time_minutes (ortanca), change_failure_rate, time_to_restore_minutes (ortanca). Dönem dışı satırlar sayılmaz ama doğrulanır; commit ≤ dağıtım ≤ geri gelme zorunlu; başarılı satırda geri gelme hücresi tam boş. Kesin kesir, half_up. Kaynak: DORA tanımları, Forsgren ve diğ. 2018 (atıf bellekten, doğrulanmadı). |
| pert-estimate | 40 | te = (o + 4m + p)/6, σ = (p − o)/6, isteğe bağlı varyans (p − o)²/36 kesin değerden (yuvarlanmış σ'dan değil). o ≤ m ≤ p zorunlu, bozulursa bütün girdi geçersiz. Kaynak: Malcolm ve diğ. 1959 (atıf bellekten, doğrulanmadı). |
| semver-sort | 40 | SemVer 2.0.0 önceliğiyle asc/desc kararlı sıralama; isteğe bağlı sıra ve ayrıştırma sütunları. Tek geçersiz sürüm (ör. baştaki "v", baştaki sıfır, 33 basamak) bütün girdiyi geçersiz yapar; derleme eki önceliği etkilemez. Kaynak: semver.org 2.0.0 (atıf bellekten, doğrulanmadı). |
| spdx-license-check | 40 | SPDX lisans ifadesi (AND, OR, WITH, parantez, `+`, LicenseRef/DocumentRef) izinli listelere karşı; üç etiket (izinli, izinsiz, geçersiz) ve isteğe bağlı normalize sütunu. İşleçler büyük harf, kimlikler ASCII harf duyarsız; `+` yalnız listede aynı yazımla varsa izinli; derinlik 64 sınırı. Bozuk ifade satır etiketi olur, girdiyi geçersiz yapmaz. Lisans listesi gömülü değil, istekten gelir. Kaynak: SPDX 2.3 Ek D (atıf bellekten, doğrulanmadı). |

## Zincirler

| Uygulama | Zincir | Sonuç |
|---|---|---|
| 087-01 Hata kaydı SLA | oku → date-diff-days → threshold-flag (upper 5) → group-count [onem, sla_durum] → xlsx | ESIT |
| 087-02 Sprint hızı | oku → group-sum [sprint] → column-stats → xlsx | ESIT |
| 087-03 Sürüm sıralaması | oku → semver-sort (desc) → xlsx | ESIT |
| 087-04 Lisans uyumluluğu | oku → spdx-license-check → xlsx | ESIT |
| 087-05 Hata yoğunluğu | oku ×2 → group-sum [modul] → join → divide (hata/KLOC) → xlsx | ESIT |
| 087-06 DORA metrikleri | oku → dora-metrics → xlsx | ESIT |
| 087-07 Bulut maliyet dağılımı | oku → allocate-by-weight → xlsx | ESIT |
| 087-08 Test kapsama eşiği | oku ×2 → join → threshold-flag (lower 80) → xlsx | ESIT |
| 087-09 Görev tahmini | oku → pert-estimate (varyanslı) → xlsx | ESIT |
| 087-10 Burndown | oku → date-to-period (iso_week) → group-sum → running-total → xlsx | ESIT |

Sapma ve veri notları:
- 087-02: zincirde süzme yok; girdi yalnız tamamlanan görevleri taşıyor.
- 087-05: KLOC tablosunda olmayan modül ve hatası olmayan KLOC satırı join'de düşüyor.
- 087-08: sahibi olmayan modül ve kapsam satırı olmayan sahip join'de düşüyor.
- 087-10: katalog "burndown" diyor; zincir kapanan puanın birikimini (burn-up) veriyor, kalan puan için çıkarma adımı listede yok. Haftaların sırası girdi sırasına bağlı (running-total sıralamıyor). 2027-01-01 → 2026-W53.
- Veriler uydurma; çıktılar hukuki lisans görüşü, SLA sözleşmesi, fatura, performans değerlendirmesi ya da ticari karar değildir.

## Bozuk veri durdurma

| Uygulama | Bozulan hücre | Durduğu adım |
|---|---|---|
| 087-03 | SR-11 sürüm 1.9.0 → v1.9.0 | sirala (semver-sort) |
| 087-06 | DG-22 dağıtım 00:00 → 24:00 | olc (dora-metrics) |
| 087-09 | GR-22 iyimser 2 → 5 (o > m) | tahmin (pert-estimate) |
| 087-04 | BL-11 ifade MIT → "MIT AND" | durmadı (tasarım gereği): koşu tamamlandı, satır "gecersiz", normal boş |

Kapı: GECTI, orta açık 4 (taban: titration-calc ×2, benford-first-digit ×2), yeni bulgu yok.

## Açık noktalar (usta kararı)

- Dört yeni becerinin kaynakları bellekten, doğrulanmadı.
- Etiket ve ad kurallarında "yalnız boşluk" yalnız U+0020, sekme, LF, CR sayıyor; U+00A0 gibi boşluklardan oluşan ad ya da etiket geçerli. Tablo başlıklarına bu kural uygulanmıyor (dört beceride de aynı yorum).
- dora-metrics: kapanmamış olay kapsam dışı; dönem tarihlerine de 0001–9999 yılı uygulandı (sözleşme yalnız hücreler için yazıyor); etiketler harf duyarlı farklı sayılıyor.
- pert-estimate: σ = 0 yazımı decimals basamağıyla; variance_column verilmezse varyans taşması denetlenmiyor (KUDÜS sınamadı); null variance_column geçersiz.
- semver-sort: harf-sayılı ön sürüm ve derleme tanımlayıcılarında uzunluk sınırı yok.
- spdx-license-check: listede AND/OR/WITH yazımlı öğe kabul ediliyor (o zaman ifadedeki küçük harfli "and" izinli kimlik olur); tek başına "-" ya da "." geçerli kimlik; istisna listesinde LicenseRef- kabul; hücre içeriği hiçbir zaman zinciri durdurmuyor.
- table-xlsx-write boş metin hücresi ve "80.00" gibi sayı metninin normalleştirilmesi tanımsız (087-03, 087-04, 087-08).
- threshold-flag: output_column zorunluluğu ve ondalık hücre şartı sözleşmede açık yazılı değil.
- join sessiz düşürme (087-05, 087-08); burndown için çıkarma ya da kalan puan becerisi yok (087-10).
