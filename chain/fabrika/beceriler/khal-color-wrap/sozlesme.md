# khal-color-wrap sözleşmesi

Görev: ANSI renk kodlu bir metni verilen genişlikte satırlara bölmek. Paket yalnız bu işi yapar.

Kaynak: https://github.com/pimutils/khal commit b467fc89840acba578f86a532208415ad1207404 (etiket v0.13.0), dosya `khal/utils.py`, sembol `color_wrap` (satır 89-104).
Kaynak işlevin algoritması değiştirilmez; tanımlar dosyadan satır satır kopyalanır.

Çağrı: `color_wrap(text, width)`.

Girdi şeması: `{"additionalProperties": false, "properties": {"text": {"type": "string"}, "width": {"type": "integer"}}, "required": ["text"], "type": "object"}`

Girdi eşlemesi: Girdi alanları doğrudan argümandır: `islev(**girdi)`.

Sonuç (`result`) şeması: `{"items": {"type": "string"}, "type": "array"}`

Çıktı eşlemesi: İşlevin döndürdüğü metin listesi aynen `result` olur.

Hata: girdi şemaya uymuyorsa ya da kaynak işlev (ya da girdi eşlemesi) `ValueError` atarsa yanıt `INVALID_INPUT`, çıkış kodu 2.

`perform` yalnız girdi-çıktı uyarlaması yapar: girdiyi yukarıdaki eşlemeyle argümana çevirir, kaynak işlevi çağırır, sonucu
yukarıdaki eşlemeyle JSON değerine çevirir. Başka hesap, denetim ya da varsayılan değer eklemez.

Örnekler: yalnız khal'ın kendi testindeki örnekler (`tests/utils_test.py`, `test_color_wrap`, `test_color_wrap_256`, `test_color_wrap_multiple_colors_and_tabs` (son testte her satır ayrı bir çağrıdır)). Örnek uydurulmaz.
