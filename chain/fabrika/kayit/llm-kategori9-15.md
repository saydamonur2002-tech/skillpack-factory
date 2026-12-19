# LLM standardı, kategori 9–15 (2026-12-19)

Kullanıcı "hepsini bitir", sonra "bitene kadar devam" dedi. Hat aynı: sözleşme → KUDÜS ve BABİL ayrı → kilit → hakem (gerçek CLI + pytest) → `--denetle` → kapı.

| Kategori | Beceri | Vektör | Hakem |
|---|---|---|---|
| 9 kod | json-pretty-format | 81 | PASS ilk koşu |
| 9 | python-ast-metrics | 39 | PASS ilk koşu |
| 9 | regex-test | 67 | PASS ilk koşu |
| 9 | cron-next-runs | 91 | PASS ilk koşu |
| 9 | table-sql-create | 38 | PASS ilk koşu |
| 10 sınıflandırma | lexicon-label | 40 | PASS ilk koşu |
| 10 | keyword-route | 46 | PASS ilk koşu |
| 11 çeviri | glossary-replace | 47 | PASS ilk koşu |
| 11 | number-to-words | 98 | PASS ilk koşu |
| 11 | date-format-localize | 141 | PASS ilk koşu |
| 12 özet | sentence-split | 43 | PASS ilk koşu |
| 12 | extractive-summary | 32 | PASS ilk koşu |
| 13 soru cevap | faq-match | 54 | PASS ilk koşu |
| 14 yazı | data-to-text | 49 | PASS ilk koşu |
| 15 görsel | table-svg-bar-chart | 43 | PASS ilk koşu |
| 15 | table-svg-line-chart | 42 | PASS ilk koşu |

Hepsi özgün, doğruluk bağımsız, yalnız standart kütüphane; yeniden üretim ayni. Kapı GECTI; orta açık bulgu 224’ten 239’a çıktı (test verisindeki e-posta biçimli metinler). İstisna eklenmedi. Bu kategoriler "kısmen" yapılabilir işlerdir: beceri LLM işinin belirlenimli dar parçasını yapar (özet cümle seçer, yeniden yazmaz; soru cevap listeden seçer).

## Ajanların işaret ettiği, sözleşmenin harfiyle çözülen yerler

- Sözcükleme (lexicon, route, faq, özet): `İ` casefold ile `i̇` olur, `İSTANBUL` ile `istanbul` eşleşmez; ayrık yazılmış birleşen işaret sözcüğü böler.
- python-ast-metrics: elif AST'de iç içe If sayılır (if/elif/elif derinlik 3); çok derin kaynakta ayrıştırıcı özyineleme hatası INTERNAL_ERROR olabilir.
- regex-test: aşırı geri izleme süre sınırına takılabilir; derleme özyineleme sınırı yığın derinliğine bağlı.
- cron-next-runs: adım da alan aralığına bağlı (`*/60` dakikada geçersiz); 400 yıl takvim yılıyla sayılır.
- faq-match: üst düzey soruya uzunluk sınırı uygulanması iki tarafta farklı okundu (vektörde yok).
- SVG: etiketteki satır sonu kaçırılmaz. table-sql-create: SKILL.md örneğindeki tek tırnak kabuk örneğini bozar.
- date-format-localize: fr ayın 1'i `1` yazılır (CLDR `1er` der).
