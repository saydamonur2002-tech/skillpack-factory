# Sektör 5 Kimya (2026-12-12)

11 yeni beceri (0.1.0), hakemde PASS, `uret.py --denetle` ayni:
recipe-scale 40, table-column-round 40, solution-preparation 40, dilution-calc 34,
molar-mass-from-formula 40, chemical-equation-balance 39, titration-calc 40,
clp-mixture-classify 40, storage-compatibility-check 31, blend-ratio-two-component 39, batch-yield-reconciliation 39.

10 zincir (005-01..10): hepsi GEÇERLİ, completed, xlsx beklenenle ESIT.
Bozuk veri durdurma: 005-04 (bilinmeyen element → hesapla), 005-10 (denkleşmeyen tepkime → denklestir),
005-06 (C2 > C1 → seyrelt). Kalite kapısı GECTI: 005-02, 005-07, 005-10.

## Kaynak denetimi
- molar-mass-from-formula: sözleşmedeki 84 atom ağırlığı ciaaw.org kısaltılmış tablosuyla (sayfa 2024 sürümü) karşılaştırıldı.
  83'ü aynı. Fark: Zr sözleşmede 91.224 (2021 tablosu), 2024 tablosunda 91.222. Sözleşme kaynağını 2021 diye
  gösteriyor; 0.1.0 olduğu gibi bırakıldı. 2024'e geçiş ayrı bir sürüm kararı.
- storage-compatibility-check: tablo 49 CFR §177.848 (taşımada yükleme ayrıştırması, kamu malı). Depo/ambar
  mevzuatı değil; uygulama bunu "taşıma ayrıştırma tablosuna göre" diye okumalı.
- clp-mixture-classify: yalnız deri aşındırma/tahriş toplama kuralı (CLP Ek I 3.2.3.3); hesap yardımcısıdır,
  resmî sınıflandırma yerine geçmez.
- titration, chemical-equation-balance künyeleri (EPA 310.1, Blakley 1982) bellekten; doğrulanmadı.

## Zincir notları
- 005-07: sınıfı bilinmeyen madde iç birleşimde düşer, yani hiç denetlenmez. Sol birleştirme gerekli (bkz. sektör 1-2 kaydı).
- 005-06: iki hacim ayrı yuvarlanınca toplam V2'den 0.01 sapabilir (sözleşmede yazılı).
