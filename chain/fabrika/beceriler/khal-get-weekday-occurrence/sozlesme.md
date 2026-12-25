# khal-get-weekday-occurrence sözleşmesi

Görev: Bir tarihin hafta gününü ve o hafta gününün ay içinde kaçıncı kez geldiğini vermek. Paket yalnız bu işi yapar.

Kaynak: https://github.com/pimutils/khal commit b467fc89840acba578f86a532208415ad1207404 (etiket v0.13.0), dosya `khal/utils.py`, sembol `get_weekday_occurrence` (satır 107-113).
Kaynak işlevin algoritması değiştirilmez; tanımlar dosyadan satır satır kopyalanır.

Çağrı: `get_weekday_occurrence(day)`.

Girdi şeması: `{"additionalProperties": false, "properties": {"day": {"pattern": "^[0-9]{4}-[0-9]{2}-[0-9]{2}$", "type": "string"}}, "required": ["day"], "type": "object"}`

Girdi eşlemesi: `day` alanı `YYYY-MM-DD` metnidir ve tarihe çevrilir: `islev(datetime.date.fromisoformat(girdi["day"]))`. Testte `dt.datetime(y, a, g)` olarak yazılan örnekler aynı günün tarihi olarak verilir.

Sonuç (`result`) şeması: `{"items": {"type": "integer"}, "maxItems": 2, "minItems": 2, "type": "array"}`

Çıktı eşlemesi: İşlev iki öğeli demet (tuple) döndürür; `result` aynı öğelerin listesidir: `list(...)`.

Hata: girdi şemaya uymuyorsa ya da kaynak işlev (ya da girdi eşlemesi) `ValueError` atarsa yanıt `INVALID_INPUT`, çıkış kodu 2.

`perform` yalnız girdi-çıktı uyarlaması yapar: girdiyi yukarıdaki eşlemeyle argümana çevirir, kaynak işlevi çağırır, sonucu
yukarıdaki eşlemeyle JSON değerine çevirir. Başka hesap, denetim ya da varsayılan değer eklemez.

Örnekler: yalnız khal'ın kendi testindeki örnekler (`tests/utils_test.py`, `test_get_weekday_occurrence`). Örnek uydurulmaz.
