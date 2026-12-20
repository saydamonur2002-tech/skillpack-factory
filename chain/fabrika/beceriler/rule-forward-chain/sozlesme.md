# rule-forward-chain 0.1.0 sözleşmesi

Görev: olgular ve "eğer … ise …" kurallarıyla ileri zincirleme çıkarım yapar. Kaynak: Horn cümleleri üzerinde ileri zincirleme (Russell ve Norvig, AIMA, 7.5.4); özgün uygulama.

Girdi: `{"facts": [olgu, ...], "rules": [{"if": [olgu, ...], "then": olgu}, ...]}`; ikisi zorunlu.

- Olgu: 1–100 karakterlik metin, birebir karşılaştırılır (harf duyarlı, kırpmasız). `facts` en çok 1000, `rules` en çok 1000 öğe; bir kuralın `if` listesi en çok 50 olgu ve boş olabilir (koşulsuz kural).
- Başlangıç bilgisi `facts`’ın yinelenmeler atılmış hâlidir (ilk geçiş sırası korunur).
- Çıkarım: kurallar listedeki sırayla taranır; `if` olgularının hepsi o an biliniyorsa ve `then` bilinmiyorsa `then` bilgiye eklenir (aynı turda sonraki kurallar onu görür). Bir turda hiç olgu eklenmezse durulur; eklenirse tarama baştan yinelenir.
- Çıktı: `{"ok":true,"result":{"facts": [bütün bilinen olgular, ekleniş sırasıyla],"derived": [{"fact": olgu,"rule": kuralın 0’dan sıra numarası}, ...]}}`.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

## Elle hesaplanmış örnek

`{"facts":["yağmur"],"rules":[{"if":["ıslak"],"then":"kaygan"},{"if":["yağmur"],"then":"ıslak"},{"if":[],"then":"gün"}]}`:
1. tur: kural 0 (ıslak bilinmiyor) atlanır; kural 1 ıslak ekler; kural 2 gün ekler. 2. tur: kural 0 kaygan ekler. 3. tur: değişiklik yok →
`{"facts":["yağmur","ıslak","gün","kaygan"],"derived":[{"fact":"ıslak","rule":1},{"fact":"gün","rule":2},{"fact":"kaygan","rule":0}]}`.

Geçersiz: boş olgu `""`; 101 karakterlik olgu; kuralda `then` yok → INVALID_INPUT, çıkış 2.
