# LLM standardı: standart bir LLM'in işleri ve skillpack karşılıkları

Sürüm 0.1.0, 19 Aralık 2026. Dal: `llm-standart`. Usta onayı bekliyor.

Amaç: standart bir LLM'in yaptığı işleri sınıflandırmak, her sınıfın deterministik bir skillpack (Standart v3.0.0, ortak tablo sözleşmesi) olarak yapılıp yapılamayacağını dürüstçe yazmak, mevcut 291 beceriyle eşlemek ve yeni gereken becerileri saymak.

## Kaynaklar

- OpenAI, "How people are using ChatGPT" (2025) ve NBER w34255 "How People Use ChatGPT": mesajların %49'u Sorma (Asking), %40'ı Yapma (Doing: metin taslağı, planlama, programlama), %11'i İfade etme (Expressing). En sık üç konu pratik rehberlik, bilgi arama ve yazma; birlikte konuşmaların yaklaşık %80'i. Programlama ve kendini ifade küçük paylar. https://openai.com/index/how-people-are-using-chatgpt/ , https://www.nber.org/papers/w34255
- HELM (Liang ve ark., 2022): 16 çekirdek senaryo; soru cevaplama, bilgi getirme, özetleme, duygu analizi, toksisite tespiti, çeşitli metin sınıflandırma. Hedefli değerlendirmeler: dil, bilgi, akıl yürütme, ezber/telif, dezenformasyon, yanlılık, toksisite. https://huggingface.co/papers/2211.09110
- "A Survey on Large Language Model Benchmarks" (2025, 283 benchmark): genel yetenekler (dil çekirdeği, bilgi, akıl yürütme: mantıksal, sağduyu, uygulamalı), alana özgü (matematik GSM8K/MATH, fizik, kimya, biyoloji, hukuk, finans, yazılım HumanEval/MBPP/SWE-bench, Spider), hedefe özgü (güvenlik, halüsinasyon, sağlamlık, ajan). https://arxiv.org/html/2508.15361v1

## Yapılabilirlik ölçütü

- **Tam**: iş, açık girdi ve yazılı kuralla tek doğru sonuca iner. Skillpack bayt bayt aynı sonucu verir; LLM'den daha güvenilir olur.
- **Kısmen**: işin kurala inen parçası skillpack olur (kalıp, onaylı sözlük, onaylı kayıt). Anlamaya dayanan kalan parça yapılmaz; beceri bilmediğinde hata ya da boş sonuç verir, uydurmaz.
- **Yapılamaz**: iş anlam üretmeyi, üslubu, yaratıcılığı ya da açık dünya bilgisini ister. Deterministik bir paket buna bir cevap verirse o cevap uydurma olur.

## Kategoriler

| # | Kategori | LLM işi örnekleri | Yapılabilirlik | Mevcut beceriler | Yeni beceri |
|---|---|---|---|---|---|
| 1 | Hesap ve matematik | aritmetik ifade, yüzde, kesir, EBOB/EKOK, asal çarpanlar, taban çevirme, denklem ve doğrusal sistem çözme | Tam (biçimsel ifade). Kelime problemi metinden okunacaksa kısmen | table-column-*, table-column-stats, unit-convert, compound-interest, linear-regression-baseline, chi-square-test, percentile-rank, npv-irr-calc | 8 |
| 2 | Yapılandırılmış veri dönüştürme | CSV, JSON, Markdown arası çevirme, tabloyu biçimlendirme, uzun/geniş tablo | Tam | csv-table-read, table-xlsx-write, table-filter/sort/join/group-*, edifact-delfor-parse | 5 |
| 3 | Temel metin işleme | sayma, normalleştirme (Türkçe i/İ dahil), satır farkı, tekrar silme, kısa ad, şablon doldurma | Tam | readability-index | 6 |
| 4 | Kalıpla bilgi çıkarma | metinden e-posta, URL, tarih, tutar ayıklama | Tam (tanımlı kalıplar). Kişi, kurum gibi adlar yalnız onaylı listeyle, kısmen | utm-parse, gs1-element-string-parse, edifact-delfor-parse | 4 |
| 5 | Biçimsel mantık | doğruluk tablosu, önerme mantığı doyurulabilirlik, sonlu kısıt bulmacası, onaylı kurallardan ileri çıkarım | Tam (biçimsel). Sağduyu akıl yürütmesi yapılamaz | yok | 4 |
| 6 | Arama ve getirme | verilen belgelerde sıralı arama, yakın eşleşme, bağlam içinde anahtar sözcük | Tam (verilen derlem içinde). Açık web bilgisi yok | table-filter-rows, table-join | 3 |
| 7 | Doğrulama ve denetim | kimlik ve kod denetimi, biçim denetimi | Tam | iban-validate, isbn-check, vin-check-digit, tax-id-check, imei-luhn-check, cve-id-validate, icd10-validate, hs-code-validate, ewc-code-validate, spdx-license-check, gs1-check-digit, awb-check-digit, uic-wagon-check-digit, semver-sort ve diğerleri | 2 |
| 8 | Planlama ve çizelge | boş zaman bulma, öncelik sıralama, rota, iş sırası | Tam (girdi açıksa) | critical-path-method, schedule-conflict-check, single-machine-schedule, route-nearest-neighbor, line-balancing, timezone-convert, date-* | 2 |
| 9 | Kod işleri | JSON biçimleme, kod metrikleri, düzenli ifade sınama, cron zamanları, tablodan SQL şeması | Kısmen: ayrıştırma, biçimleme, şablondan üretim tam; serbest kod yazma, açıklama, hata ayıklama yapılamaz | semver-sort, spdx-license-check, subnet-calc, dora-metrics | 5 |
| 10 | Sınıflandırma ve moderasyon | konu, duygu, istenmeyen ileti, zararlı içerik etiketi | Kısmen: onaylı sözlük ve kuralla etiket; anlam kavrayışı yok, sözlükte olmayanı tanımaz | table-bucketize, table-threshold-flag | 2 |
| 11 | Çeviri ve yerelleştirme | terim çevirisi, sayıyı yazıyla yazma, tarih biçimi | Kısmen: onaylı terimce ve kural; akıcı serbest metin çevirisi yapılamaz | timezone-convert, unit-convert | 3 |
| 12 | Özetleme | uzun metni kısaltma | Kısmen: yalnız çıkarımsal (metnin kendi cümlelerini seçme). Yeniden yazarak özet yapılamaz | readability-index | 2 |
| 13 | Soru cevaplama | olgu sorusu, SSS | Kısmen: onaylı kayıttan kesin cevap ya da "bilmiyorum" (kök skillpack X şemasının yaptığı). Hafızada olmayan dünya bilgisi yapılamaz | kök skillpack (skillpack kanalında, bu depoda değil) | 1 |
| 14 | Yazı üretme | e-posta, mektup, rapor taslağı | Kısmen: şablonla ve veriden sabit cümleli metin. Özgün yazı, üslup, ikna yapılamaz | yok | 1 |
| 15 | Görsel ve medya | grafik çizme, görsel tanıma, görsel üretme | Kısmen: veriden SVG grafik tam. Genel görsel tanıma ve üretme yapılamaz (rakam-tanima-skillpack dar bir örnek) | yok | 2 |
| 16 | Araç kullanma ve ajan işi | API çağırma, zincir kurma, dosya işleme | Tam (mimari): zincir planı, Skill Runner, API skillpack'i. Doğal dilden araç seçme kısmen | github-blob-read 0.2.0, zincir planları | 0 |
| 17 | Tavsiye, sohbet, yaratıcı yazı, rol yapma | kişisel öneri, sohbet, şiir, hikâye | Yapılamaz. Alan hesaplarının kendisi (ör. bmi-class, egfr-ckd-epi) 100 sektör kataloğunda zaten var | 100 sektör kataloğundaki alan becerileri | 0 |

Toplam yeni beceri: 50. Tam yapılabilir 8 kategoride 34, kısmen yapılabilir 7 kategoride 16, yapılamaz 1 kategoride 0.

Paylara göre okuma: OpenAI çalışmasında en büyük üç konu pratik rehberlik, bilgi arama ve yazma. Bu üçünün ağırlığı 13, 14 ve 17. kategorilere düşüyor ve deterministik olarak en zayıf yer burası. Tam yapılabilen kategoriler (hesap, veri, metin işleme, mantık, arama, doğrulama, planlama) LLM kullanımının küçük ama iş açısından en çok hata affetmeyen kısmı.

## Yeni beceriler (üretim sırası)

Sıra: önce tam yapılabilen kategoriler, kategori içinde bağımlılık sırası. Her beceri ortak tablo sözleşmesini alır ve verir, tek iş yapar (Standart §3).

1. Hesap ve matematik (8): expression-evaluate, percent-change, fraction-reduce, gcd-lcm, prime-factorize, number-base-convert, linear-system-solve, quadratic-solve
2. Yapılandırılmış veri dönüştürme (5): json-table-read, table-json-write, table-csv-write, table-markdown-write, table-pivot
3. Temel metin işleme (6): text-stats, text-normalize, text-diff-lines, text-dedupe-lines, text-slugify, template-fill
4. Kalıpla bilgi çıkarma (4): text-extract-emails, text-extract-urls, text-extract-dates, text-extract-amounts
5. Biçimsel mantık (4): truth-table, cnf-sat-check, finite-csp-solve, rule-forward-chain
6. Arama ve getirme (3): text-search-bm25, fuzzy-match-levenshtein, keyword-in-context
7. Doğrulama (2): email-syntax-check, date-validate
8. Planlama (2): calendar-free-slots, weighted-priority-sort
9. Kod işleri (5): json-pretty-format, python-ast-metrics, regex-test, cron-next-runs, table-sql-create
10. Sınıflandırma (2): lexicon-label, keyword-route
11. Çeviri (3): glossary-replace, number-to-words, date-format-localize
12. Özetleme (2): sentence-split, extractive-summary
13. Soru cevaplama (1): faq-match
14. Yazı üretme (1): data-to-text
15. Görsel (2): table-svg-bar-chart, table-svg-line-chart

## Açık sorular (usta kararı)

- Kategori 13 (soru cevaplama) için asıl parça kök skillpack. Onu bu fabrikaya taşıyıp taşımamak senin kararın; bu çalışmada dokunulmadı.
- "Dynamik taklit" paketiyle ilişkisi: bu katalog fabrikanın tek işlevli becerilerini üretir; Dynamik taklit'e bağlanıp bağlanmayacağına sen karar verirsin.
