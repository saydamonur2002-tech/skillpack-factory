# khal-merge-columns sözleşmesi

Görev: İki satır listesini satır satır yan yana tek listede birleştirmek. Paket yalnız bu işi yapar.

Kaynak: https://github.com/pimutils/khal commit b467fc89840acba578f86a532208415ad1207404 (etiket v0.13.0), dosya `khal/terminal.py`, sembol `merge_columns` (satır 140-153).
Kaynak işlevin algoritması değiştirilmez; tanımlar dosyadan satır satır kopyalanır.

Çağrı: `merge_columns(lcolumn, rcolumn, width)`.

Girdi şeması: `{"additionalProperties": false, "properties": {"lcolumn": {"items": {"type": "string"}, "type": "array"}, "rcolumn": {"items": {"type": "string"}, "type": "array"}, "width": {"type": "integer"}}, "required": ["lcolumn", "rcolumn"], "type": "object"}`

Girdi eşlemesi: Girdi alanları doğrudan argümandır: `islev(**girdi)`.

Sonuç (`result`) şeması: `{"items": {"type": "string"}, "type": "array"}`

Çıktı eşlemesi: İşlevin döndürdüğü metin listesi aynen `result` olur.

Hata: girdi şemaya uymuyorsa ya da kaynak işlev (ya da girdi eşlemesi) `ValueError` atarsa yanıt `INVALID_INPUT`, çıkış kodu 2.

`perform` yalnız girdi-çıktı uyarlaması yapar: girdiyi yukarıdaki eşlemeyle argümana çevirir, kaynak işlevi çağırır, sonucu
yukarıdaki eşlemeyle JSON değerine çevirir. Başka hesap, denetim ya da varsayılan değer eklemez.

Örnekler: yalnız khal'ın kendi testindeki örnekler (`tests/terminal_test.py`, `TestMergeColumns` sınıfı). Örnek uydurulmaz.
