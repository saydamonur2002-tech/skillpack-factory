# grist-len

Uygulamasız Linux (usta, 25 Aralık 2026). Aplikasyon: Grist (hesap tablosu), Apache-2.0. Beceri: hesap işlevi LEN. Tek iş.

Komut, kaynakta yazdığı gibi: `LEN(text)`.

Kaynaktaki açıklama:

```
Returns the number of characters in a text string, or the number of items in a list. Same as
[`len`](https://docs.python.org/3/library/functions.html#len) in python.
See [Record Set](#recordset) for an example of using `len` on a list of records.

>>> LEN("Phoenix, AZ")
11
>>> LEN("")
0
>>> LEN("     One   ")
11
```

Kaynak: gristlabs/grist-core, commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, sandbox/grist/functions/text.py satır 218.
