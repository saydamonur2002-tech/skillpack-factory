# khal-delete-last-word sözleşmesi

Görev: Bir metnin sonundan verilen sayıda sözcüğü silmek. Paket yalnız bu işi yapar.

Kaynak: https://github.com/pimutils/khal commit b467fc89840acba578f86a532208415ad1207404 (etiket v0.13.0), dosya `khal/ui/widgets.py`, sembol `delete_last_word` (satır 40-48).
Kaynak işlevin algoritması değiştirilmez; tanımlar dosyadan satır satır kopyalanır.

Çağrı: `delete_last_word(text, number)`.

Girdi şeması: `{"additionalProperties": false, "properties": {"number": {"type": "integer"}, "text": {"type": "string"}}, "required": ["text"], "type": "object"}`

Girdi eşlemesi: Girdi alanları doğrudan argümandır: `islev(**girdi)`.

Sonuç (`result`) şeması: `{"type": "string"}`

Çıktı eşlemesi: İşlevin döndürdüğü metin aynen `result` olur.

Hata: girdi şemaya uymuyorsa ya da kaynak işlev (ya da girdi eşlemesi) `ValueError` atarsa yanıt `INVALID_INPUT`, çıkış kodu 2.

`perform` yalnız girdi-çıktı uyarlaması yapar: girdiyi yukarıdaki eşlemeyle argümana çevirir, kaynak işlevi çağırır, sonucu
yukarıdaki eşlemeyle JSON değerine çevirir. Başka hesap, denetim ya da varsayılan değer eklemez.

Örnekler: yalnız khal'ın kendi testindeki örnekler (`tests/ui/test_widgets.py`, `test_delete_last_word`). Örnek uydurulmaz.
