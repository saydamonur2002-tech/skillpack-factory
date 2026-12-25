# khal-timedelta2str sözleşmesi

Görev: Bir süreyi '5d 21h 9m 57s' biçiminde kısa metne çevirmek. Paket yalnız bu işi yapar.

Kaynak: https://github.com/pimutils/khal commit b467fc89840acba578f86a532208415ad1207404 (etiket v0.13.0), dosya `khal/parse_datetime.py`, sembol `timedelta2str` (satır 256-283).
Kaynak işlevin algoritması değiştirilmez; tanımlar dosyadan satır satır kopyalanır.

Çağrı: `timedelta2str(delta)`.

Girdi şeması: `{"additionalProperties": false, "properties": {"days": {"type": "integer"}, "hours": {"type": "integer"}, "minutes": {"type": "integer"}, "seconds": {"type": "integer"}}, "type": "object"}`

Girdi eşlemesi: Girdi alanları (`days`, `hours`, `minutes`, `seconds`) süreye çevrilir: `islev(datetime.timedelta(**girdi))`.

Sonuç (`result`) şeması: `{"type": "string"}`

Çıktı eşlemesi: İşlevin döndürdüğü metin aynen `result` olur.

Hata: girdi şemaya uymuyorsa ya da kaynak işlev (ya da girdi eşlemesi) `ValueError` atarsa yanıt `INVALID_INPUT`, çıkış kodu 2.

`perform` yalnız girdi-çıktı uyarlaması yapar: girdiyi yukarıdaki eşlemeyle argümana çevirir, kaynak işlevi çağırır, sonucu
yukarıdaki eşlemeyle JSON değerine çevirir. Başka hesap, denetim ya da varsayılan değer eklemez.

Örnekler: yalnız khal'ın kendi testindeki örnekler (`tests/parse_datetime_test.py`, `TestTimeDelta2Str` sınıfı). Örnek uydurulmaz.
