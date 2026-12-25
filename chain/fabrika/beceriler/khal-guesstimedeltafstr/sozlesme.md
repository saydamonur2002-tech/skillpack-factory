# khal-guesstimedeltafstr sözleşmesi

Görev: '1h 15m' gibi bir süre metnini çözüp süreyi vermek. Paket yalnız bu işi yapar.

Kaynak: https://github.com/pimutils/khal commit b467fc89840acba578f86a532208415ad1207404 (etiket v0.13.0), dosya `khal/parse_datetime.py`, sembol `guesstimedeltafstr` (satır 286-321).
Kaynak işlevin algoritması değiştirilmez; tanımlar dosyadan satır satır kopyalanır.

Çağrı: `guesstimedeltafstr(delta_string)`.

Girdi şeması: `{"additionalProperties": false, "properties": {"delta_string": {"type": "string"}}, "required": ["delta_string"], "type": "object"}`

Girdi eşlemesi: Girdi alanları doğrudan argümandır: `islev(**girdi)`.

Sonuç (`result`) şeması: `{"type": "number"}`

Çıktı eşlemesi: İşlev `datetime.timedelta` döndürür; `result` bu değerin `total_seconds()` sonucudur (saniye, sayı).

Hata: girdi şemaya uymuyorsa ya da kaynak işlev (ya da girdi eşlemesi) `ValueError` atarsa yanıt `INVALID_INPUT`, çıkış kodu 2.

`perform` yalnız girdi-çıktı uyarlaması yapar: girdiyi yukarıdaki eşlemeyle argümana çevirir, kaynak işlevi çağırır, sonucu
yukarıdaki eşlemeyle JSON değerine çevirir. Başka hesap, denetim ya da varsayılan değer eklemez.

Örnekler: yalnız khal'ın kendi testindeki örnekler (`tests/parse_datetime_test.py`, `TestGuessTimedeltafstr` sınıfı). Örnek uydurulmaz.
