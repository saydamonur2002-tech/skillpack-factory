# fuzzy-match-levenshtein 0.1.0 sözleşmesi

Görev: sorguya Levenshtein uzaklığı belli sınırı aşmayan adayları bulur. Kaynak: V. I. Levenshtein (1966) düzenleme uzaklığı, Wagner–Fischer dinamik programlaması; özgün uygulama.

Girdi: `{"query": metin, "candidates": [metin, ...], "max_distance": 0–100 tam sayı}`; hepsi zorunlu.

- `query` ve her aday en çok 200 Unicode kod noktası; `candidates` en çok 1000 öğe, boş olabilir. Karşılaştırma kod noktası düzeyinde, birebir (harf duyarlı, normalleştirmesiz).
- Uzaklık: bir kod noktası ekleme, silme ya da değiştirme 1 maliyet; en küçük toplam.
- Sonuç: uzaklığı `max_distance`’ı aşmayan adaylar, uzaklığa göre küçükten büyüğe, eşitlikte aday sırasıyla. Yinelenen adayların her biri ayrı satırdır.
- Çıktı: `{"ok":true,"result":{"matches": [{"candidate": metin,"distance": n,"index": aday sırası (0’dan)}, ...]}}`.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

## Elle hesaplanmış örnek

`{"query":"kitap","candidates":["kitab","kitaplık","katip","kitap"],"max_distance":2}`: uzaklıklar kitab 1 (p→b), kitaplık 3 (üç ekleme), katip 2 (i→a, a→i), kitap 0 →
`{"matches":[{"candidate":"kitap","distance":0,"index":3},{"candidate":"kitab","distance":1,"index":0},{"candidate":"katip","distance":2,"index":2}]}`.

Geçersiz: `max_distance` −1 ya da 101; aday metin değil → INVALID_INPUT, çıkış 2.
