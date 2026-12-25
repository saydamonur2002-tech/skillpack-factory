# khal-getweeknumber sözleşmesi

Görev: Bir tarihin ISO hafta numarasını vermek. Paket yalnız bu işi yapar.

Kaynak: https://github.com/pimutils/khal commit b467fc89840acba578f86a532208415ad1207404 (etiket v0.13.0), dosya `khal/calendar_display.py`, sembol `getweeknumber` (satır 46-51).
Kaynak işlevin algoritması değiştirilmez; tanımlar dosyadan satır satır kopyalanır.

Çağrı: `getweeknumber(date)`.

Girdi şeması: `{"additionalProperties": false, "properties": {"date": {"pattern": "^[0-9]{4}-[0-9]{2}-[0-9]{2}$", "type": "string"}}, "required": ["date"], "type": "object"}`

Girdi eşlemesi: `date` alanı `YYYY-MM-DD` metnidir ve tarihe çevrilir: `islev(datetime.date.fromisoformat(girdi["date"]))`.

Sonuç (`result`) şeması: `{"type": "integer"}`

Çıktı eşlemesi: İşlevin döndürdüğü tamsayı aynen `result` olur.

Hata: girdi şemaya uymuyorsa ya da kaynak işlev (ya da girdi eşlemesi) `ValueError` atarsa yanıt `INVALID_INPUT`, çıkış kodu 2.

`perform` yalnız girdi-çıktı uyarlaması yapar: girdiyi yukarıdaki eşlemeyle argümana çevirir, kaynak işlevi çağırır, sonucu
yukarıdaki eşlemeyle JSON değerine çevirir. Başka hesap, denetim ya da varsayılan değer eklemez.

Örnekler: yalnız khal'ın kendi testindeki örnekler (`tests/cal_display_test.py`, `test_getweeknumber`). Örnek uydurulmaz.
