# grist-concat

Uygulamasız Linux (usta, 25 Aralık 2026). Aplikasyon: Grist (hesap tablosu), Apache-2.0. Beceri: hesap işlevi CONCAT. Tek iş.

Komut, kaynakta yazdığı gibi: `CONCAT(string, *more_strings)`.

Kaynaktaki açıklama:

```
Joins together any number of text strings into one string. Also available under the name
`CONCATENATE`. Similar to the Python expression `"".join(array_of_strings)`.

>>> CONCAT("Stream population for ", "trout", " ", "species", " is ", 32, "/mile.")
u'Stream population for trout species is 32/mile.'
>>> CONCAT("In ", 4, " days it is ", datetime.date(2016,1,1))
u'In 4 days it is 2016-01-01'
>>> CONCAT("abc")
u'abc'
>>> CONCAT(0, "abc")
u'0abc'
>>> assert CONCAT(2, u" crème ", u"brûlée") == u'2 crème brûlée'
```

Kaynak: gristlabs/grist-core, commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, sandbox/grist/functions/text.py satır 84.
