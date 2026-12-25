# khal-find-unmatched-sgr sözleşmesi

Görev: Bir metinde sıfırlama koduyla kapatılmamış son ANSI SGR kodunu vermek, yoksa null döndürmek. Paket yalnız bu işi yapar.

Kaynak: https://github.com/pimutils/khal commit b467fc89840acba578f86a532208415ad1207404 (etiket v0.13.0), dosya `khal/utils.py`, sembol `find_unmatched_sgr` (satır 80-86).
Kaynak işlevin algoritması değiştirilmez; tanımlar dosyadan satır satır kopyalanır.

Çağrı: `find_unmatched_sgr(string)`.

Girdi şeması: `{"additionalProperties": false, "properties": {"string": {"type": "string"}}, "required": ["string"], "type": "object"}`

Girdi eşlemesi: Girdi alanları doğrudan argümandır: `islev(**girdi)`.

Sonuç (`result`) şeması: `{"type": ["string", "null"]}`

Çıktı eşlemesi: İşlevin döndürdüğü değer aynen `result` olur; `None`, JSON `null` olur.

Hata: girdi şemaya uymuyorsa ya da kaynak işlev (ya da girdi eşlemesi) `ValueError` atarsa yanıt `INVALID_INPUT`, çıkış kodu 2.

`perform` yalnız girdi-çıktı uyarlaması yapar: girdiyi yukarıdaki eşlemeyle argümana çevirir, kaynak işlevi çağırır, sonucu
yukarıdaki eşlemeyle JSON değerine çevirir. Başka hesap, denetim ya da varsayılan değer eklemez.

Örnekler: yalnız khal'ın kendi testindeki örnekler (`tests/utils_test.py`, `test_find_unmatched_sgr`). Örnek uydurulmaz.
