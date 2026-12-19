# text-search-bm25 0.1.0 sözleşmesi

Görev: belge kümesinde sorguya göre Okapi BM25 sıralaması yapar. Kaynak: Robertson ve Zaragoza, "The Probabilistic Relevance Framework: BM25 and Beyond" (2009); IDF biçimi Lucene BM25Similarity ile aynı (eksi değer vermeyen). Özgün uygulama.

Girdi: `{"documents": [{"id": metin, "text": metin}, ...], "query": metin, "top": 1–100 tam sayı}`; hepsi zorunlu.

- `documents` 1–500 öğe; `id` 1–100 karakter, benzersiz; `text` boş olabilir.
- Sözcükleme: metin, Unicode 15.0.0 genel kategorisi L (harf) ya da N (rakam/sayı) olan karakterlerin en uzun kesintisiz dizilerine bölünür; her sözcüğe Python 3.12 `str.casefold()` uygulanır (yerel ayara bağlı değil: `İ` → `i̇`).
- N = belge sayısı; dl = belgenin sözcük sayısı; avgdl = dl ortalaması; q = sorgunun yinelenmesiz sözcükleri (ilk geçiş sırası); n(t) = t’yi içeren belge sayısı; f(t, d) = t’nin d’deki sayısı.
- IDF(t) = ln(1 + (N − n(t) + 0,5) / (n(t) + 0,5)). Puan(d) = Σ_t∈q IDF(t) · f(t,d) · (k1 + 1) / (f(t,d) + k1 · (1 − b + b · dl / avgdl)), k1 = 1,2, b = 0,75. avgdl 0 ise bütün puanlar 0’dır.
- Hesap Python `float` (IEEE 754 çift duyarlık) ve `math.log` ile, toplam q sırasıyla yapılır.
- Sonuç: puanı 0’dan büyük belgeler, puana göre büyükten küçüğe, eşitlikte belge sırası; ilk `top` tanesi. `score` = `format(puan, ".6f")`.
- Çıktı: `{"ok":true,"result":{"results": [{"id": metin,"score": metin}, ...]}}`.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

## Elle hesaplanmış örnek

`{"documents":[{"id":"a","text":"kedi süt"},{"id":"b","text":"köpek"}],"query":"Kedi","top":5}`: N=2, avgdl=1,5, n(kedi)=1, IDF = ln(1 + 1,5/1,5) = ln 2 = 0,693147…; a için dl=2: 0,693147 · 2,2 / (1 + 1,2 · (0,25 + 0,75 · 2/1,5)) = 0,693147 · 2,2 / 2,5 = 0,609970 →
`{"results":[{"id":"a","score":"0.609970"}]}`.

Geçersiz: `documents` boş; yinelenen `id`; `top` 0 → INVALID_INPUT, çıkış 2.
