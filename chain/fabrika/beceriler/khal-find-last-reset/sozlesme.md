# khal-find-last-reset sözleşmesi

Görev: Bir metindeki son ANSI sıfırlama kodunun (ESC[0m) başlangıcını, bitişini ve metnini vermek. Paket yalnız bu işi yapar.

Kaynak: https://github.com/pimutils/khal commit b467fc89840acba578f86a532208415ad1207404 (etiket v0.13.0), dosya `khal/utils.py`, sembol `find_last_reset` (satır 62-68).
Kaynak işlevin algoritması değiştirilmez; tanımlar dosyadan satır satır kopyalanır.

Çağrı: `find_last_reset(string)`.

Girdi şeması: `{"additionalProperties": false, "properties": {"string": {"type": "string"}}, "required": ["string"], "type": "object"}`

Girdi eşlemesi: Girdi alanları doğrudan argümandır: `islev(**girdi)`.

Sonuç (`result`) şeması: `{"items": {"type": ["integer", "string"]}, "maxItems": 3, "minItems": 3, "type": "array"}`

Çıktı eşlemesi: İşlev üç öğeli demet (tuple) döndürür; `result` aynı öğelerin listesidir: `list(...)`.

Hata: girdi şemaya uymuyorsa ya da kaynak işlev (ya da girdi eşlemesi) `ValueError` atarsa yanıt `INVALID_INPUT`, çıkış kodu 2.

`perform` yalnız girdi-çıktı uyarlaması yapar: girdiyi yukarıdaki eşlemeyle argümana çevirir, kaynak işlevi çağırır, sonucu
yukarıdaki eşlemeyle JSON değerine çevirir. Başka hesap, denetim ya da varsayılan değer eklemez.

Örnekler: yalnız khal'ın kendi testindeki örnekler (`tests/utils_test.py`, `test_last_reset`). Örnek uydurulmaz.
