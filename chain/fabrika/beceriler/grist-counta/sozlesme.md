# grist-counta

Uygulamasız Linux (usta, 25 Aralık 2026). Aplikasyon: Grist (hesap tablosu), Apache-2.0. Beceri: hesap işlevi COUNTA. Tek iş.

Komut, kaynakta yazdığı gibi: `COUNTA(value, *more_values)`.

Kaynaktaki açıklama:

```
Returns the count of all values in a dataset, including non-numerical values.

Each argument may be a value or an array.

>>> COUNTA([2, -1.0, 11])
3
>>> COUNTA([2, -1, 11, "Hello"])
4
>>> COUNTA([2, -1, "Hello", DATE(2015,1,1)], True, [False, "123", "", 11.5])
9
>>> COUNTA(False, True)
2
```

Kaynak: gristlabs/grist-core, commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, sandbox/grist/functions/stats.py satır 151.
