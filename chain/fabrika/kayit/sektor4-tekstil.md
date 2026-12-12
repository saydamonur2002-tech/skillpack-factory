# Sektör 4 Tekstil ve hazır giyim (2026-12-12)

6 yeni beceri (0.1.0), hakemde PASS, `uret.py --denetle` ayni:
fabric-requirement 40, yarn-count-convert 40, dye-recipe-owf 39, aql-sampling-plan 40,
knitting-production-rate 40, size-ratio-cut-plan 38.

10 zincir (004-01..10): hepsi GEÇERLİ, completed, xlsx beklenenle ESIT.
Bozuk veri durdurma: 004-06 (AQL 3.0 tabloda yok → plan), 004-01 (siparişli bedende oran 0 → planla),
004-04 (Ne 0 → cevir). Kalite kapısı GECTI: 004-02, 004-06, 004-09.

## Doğrulanmamış noktalar
- aql-sampling-plan: kaynak kamu malı MIL-STD-105E Tablo I ve II-A. Tablonun temiz bir metin kopyası ağdan
  okunamadı; genel yapı ve bilinen değerler tuttu, ama iki kenar hücre Tasarım'ın okumasıdır:
  A/10 → ↓ (C, n=5, 1/2) ve R/0.015 → ↑ (P, n=800, 0/1). Temiz kopyayla karşılaştırılmalı.
- fabric-requirement (FED-STD-191A 5041), yarn-count-convert (NIST SP 811, HTSUS 52), dye-recipe-owf
  (EPA/625/R-96/004) künyeleri bellekten yazıldı; ağdan doğrulanmadı.
- yarn-count-convert sözleşmesindeki "en büyük sonuç ≈ 5.3 × 10^11" notu yanlış (32 basamak kuralı yine bağlayıcı).

## Zincir kararları
- 004-03: mevcut dakika CSV'de hazır (ikinci çarpma adımı taramada yok).
- 004-05: numune alanı 100 cm² ve 180 g/m² ±%5 bandı planda sabit.
- 004-07: tampon gün = termin − plan sevk (sabit "bugün" yok).
- 004-09: join anahtarı [model, operasyon]; ücreti olmayan satır iç birleşimde düşer.
