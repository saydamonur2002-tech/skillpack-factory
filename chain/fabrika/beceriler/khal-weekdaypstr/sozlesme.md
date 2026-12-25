# khal-weekdaypstr sözleşmesi

Görev: İngilizce gün adını ya da üç harfli kısaltmasını gün numarasına çevirmek (pazartesi 0, pazar 6). Paket yalnız bu işi yapar.

Kaynak: https://github.com/pimutils/khal commit b467fc89840acba578f86a532208415ad1207404 (etiket v0.13.0), dosya `khal/parse_datetime.py`, sembol `weekdaypstr` (satır 104-125).
Kaynak işlevin algoritması değiştirilmez; tanımlar dosyadan satır satır kopyalanır.

Çağrı: `weekdaypstr(dayname)`.

Girdi şeması: `{"additionalProperties": false, "properties": {"dayname": {"type": "string"}}, "required": ["dayname"], "type": "object"}`

Girdi eşlemesi: Girdi alanları doğrudan argümandır: `islev(**girdi)`.

Sonuç (`result`) şeması: `{"type": "integer"}`

Çıktı eşlemesi: İşlevin döndürdüğü tamsayı aynen `result` olur.

Hata: girdi şemaya uymuyorsa ya da kaynak işlev (ya da girdi eşlemesi) `ValueError` atarsa yanıt `INVALID_INPUT`, çıkış kodu 2.

`perform` yalnız girdi-çıktı uyarlaması yapar: girdiyi yukarıdaki eşlemeyle argümana çevirir, kaynak işlevi çağırır, sonucu
yukarıdaki eşlemeyle JSON değerine çevirir. Başka hesap, denetim ya da varsayılan değer eklemez.

Örnekler: yalnız khal'ın kendi testindeki örnekler (`tests/parse_datetime_test.py`, `test_weekdaypstr` ve `test_weekdaypstr_invalid`). Örnek uydurulmaz.
