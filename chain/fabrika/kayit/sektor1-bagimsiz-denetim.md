# Sektör 1 bağımsız sonuç denetimi (12 Aralık 2026)

Ayrı bir ajan, tool/main.py ve fabrika/ altındaki perform.py, tablo.py, tanim.py ile hat.py dosyalarını açmadan,
yalnız arşivdeki SKILL.md, şemalar ve vectors.json üzerinden her beklenen sonucu kendi aritmetiğiyle yeniden hesapladı.

| Paket | Denetlenen | Uyuşan | Karar |
|---|---|---|---|
| csv-table-read | 16 | 16 | PASS |
| table-column-multiply | 17 | 17 | PASS |
| table-group-sum | 13 | 13 | PASS |
| oee-calc | 18 | 18 | PASS |
| table-xlsx-write | 16 | 16 | PASS (içerik); bayt düzeyi UNDETERMINED |
| imalat-oee-xlsx zinciri | 1 | 1 | PASS |

Sözleşmede yazılı olmayıp vektörlerin varsaydığı kurallar (düzeltilmedi, usta kararı bekler):
1. Ortak hata metni "Girdi koşulları karşılanmadı." SKILL.md'de yok.
2. "Her satır başlık genişliğinde" kuralı yalnız şema açıklamasında; JSON Schema zorlamıyor.
3. table-column-multiply: half_up'ın negatif tam yarıdaki yönü yazılı değil.
4. oee-calc: girdi hücrelerinin sayı dilbilgisi, `720.0`'ın tam sayı sayılması, eşlenen sütunun tabloda olma şartı ve iki rolün aynı sütuna eşlenmesi yazılı değil.
5. table-xlsx-write: beklenen baytlar SKILL.md'de olmayan XML şablonu ve ZIP alanlarına dayanıyor (yalnız references/expected-results.md'de); anlamlı basamak sayımı, sayı hücresine yazım biçimi, 31 karakterin birimi ve boş metin hücresi tanımsız.
6. csv-table-read: kapanış tırnağından sonra karakter, sondaki çift satır sonu ve tek CR tanımsız.
