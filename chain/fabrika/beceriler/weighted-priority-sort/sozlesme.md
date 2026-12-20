# weighted-priority-sort 0.1.0 sözleşmesi

Görev: öğeleri ölçütlere verilen ağırlıklarla toplanan puana göre sıralar. Kaynak: ağırlıklı toplam (basit toplamlı ağırlıklandırma, SAW) yöntemi; özgün uygulama. Hesap kesindir (ondalık, yuvarlamasız).

Girdi: `{"items": [{"id": metin, "scores": {ölçüt: ondalık metin}}, ...], "weights": {ölçüt: ondalık metin}}`; ikisi zorunlu.

- Ondalık metin: `-?[0-9]{1,15}(\.[0-9]{1,8})?` (ör. `3`, `-0.25`, `12.50`); `-0` geçerlidir ve 0’dır.
- `weights` 1–20 ölçüt; ölçüt adı 1–100 karakter. `items` 1–1000 öğe; `id` 1–100 karakter, benzersiz; her öğenin `scores` anahtarları `weights` anahtarlarıyla birebir aynı olmalıdır.
- Toplam(öğe) = Σ ağırlık × puan, kesin ondalık aritmetikle.
- `total` yazımı: kesin değer; kesirli kısmın sondaki sıfırları ve gereksiz nokta atılır; sıfır `0` yazılır (`-0` yok); eksi değer `-` ile başlar (ör. `2.5`, `-3`, `0.125`).
- Sıra: toplama göre büyükten küçüğe, eşitlikte `items` sırası. `rank` = 1 + toplamı kesin olarak daha büyük öğe sayısı (eşitler aynı sırayı alır: 1, 2, 2, 4).
- Çıktı: `{"ok":true,"result":{"ranking": [{"id": metin,"total": metin,"rank": n}, ...]}}`.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

## Elle hesaplanmış örnek

`{"items":[{"id":"A","scores":{"etki":"8","maliyet":"2"}},{"id":"B","scores":{"etki":"6","maliyet":"0.5"}},{"id":"C","scores":{"etki":"7","maliyet":"1.25"}}],"weights":{"etki":"0.5","maliyet":"-1"}}`:
A 4 − 2 = 2; B 3 − 0,5 = 2,5; C 3,5 − 1,25 = 2,25 →
`{"ranking":[{"id":"B","total":"2.5","rank":1},{"id":"C","total":"2.25","rank":2},{"id":"A","total":"2","rank":3}]}`.

Geçersiz: puan `"1,5"`; eksik ölçüt; fazladan ölçüt; yinelenen `id` → INVALID_INPUT, çıkış 2.
