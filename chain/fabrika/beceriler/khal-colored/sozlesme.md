# khal-colored sözleşmesi

Görev: Bir metni ANSI renk kodlarıyla sarmak (yazı rengi, zemin rengi, sondaki sıfırlama kodu). Paket yalnız bu işi yapar.

Kaynak: https://github.com/pimutils/khal commit b467fc89840acba578f86a532208415ad1207404 (etiket v0.13.0), dosya `khal/terminal.py`, sembol `colored` (satır 121-137).
Kaynak işlevin algoritması değiştirilmez; tanımlar dosyadan satır satır kopyalanır.

Çağrı: `colored(string, fg, bg, bold_for_light_color)`.

Girdi şeması: `{"additionalProperties": false, "properties": {"bg": {"type": "string"}, "bold_for_light_color": {"type": "boolean"}, "fg": {"type": "string"}, "string": {"type": "string"}}, "required": ["string"], "type": "object"}`

Girdi eşlemesi: Girdi alanları doğrudan argümandır: `islev(**girdi)`.

Sonuç (`result`) şeması: `{"type": "string"}`

Çıktı eşlemesi: İşlevin döndürdüğü metin aynen `result` olur.

Hata: girdi şemaya uymuyorsa ya da kaynak işlev (ya da girdi eşlemesi) `ValueError` atarsa yanıt `INVALID_INPUT`, çıkış kodu 2.

`perform` yalnız girdi-çıktı uyarlaması yapar: girdiyi yukarıdaki eşlemeyle argümana çevirir, kaynak işlevi çağırır, sonucu
yukarıdaki eşlemeyle JSON değerine çevirir. Başka hesap, denetim ya da varsayılan değer eklemez.

Örnekler: yalnız khal'ın kendi testindeki örnekler (`tests/terminal_test.py`, `test_colored`). Örnek uydurulmaz.
