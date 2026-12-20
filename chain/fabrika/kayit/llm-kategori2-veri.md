# LLM standardı, kategori 2: Yapılandırılmış veri dönüştürme

- Tarih: 2026-12-19, dal llm-standart (main'e birleştirilmedi)
- Roller: Tasarım (sözleşme), KUDÜS (ayrı ajan), BABİL (ayrı ajan), hakem, kapı.

| Beceri | Vektör | Hakem (gerçek CLI) |
|---|---|---|
| json-table-read | 45 | PASS ilk koşu |
| table-json-write | 35 | PASS ilk koşu |
| table-csv-write | 31 | PASS ilk koşu |
| table-markdown-write | 29 | PASS ilk koşu |
| table-pivot | 35 | PASS ilk koşu |

`uret.py --denetle` ayni; kapı GECTI. pytest ortamda yok.

Ajan yorumları (sözleşmeye kural eklenmedi, usta kararı):
- table-json-write: `007` gibi öncü sıfırlı ondalık desene uyuyor ama aynen yazılırsa geçerli JSON olmaz. BABİL reddediyor, KUDÜS vektör koymadı. Sözleşme karara bağlamalı.
- json-table-read: binary64 dışı sayılar (`1e400`) geçerli ve aynen; eşsiz vekil (`\ud800`) kodda geçersiz, vektör yok; yinelenen anahtar kaçış çözüldükten sonra karşılaştırılır.
- table-csv-write: baştaki/sondaki boşluk ve sekme için tırnak (Python csv.writer bunu yapmaz); başlık adları da aynı tırnak kuralıyla.
- table-pivot: pivot değeri value/pivot sütun adıyla aynı olabilir (yalnız index adları yasak).
