# grist-count

Uygulamasız Linux (usta, 25 Aralık 2026). Aplikasyon: Grist (hesap tablosu), Apache-2.0. Beceri: hesap işlevi COUNT. Tek iş.

Komut, kaynakta yazdığı gibi: `COUNT(value, *more_values)`.

Kaynaktaki açıklama:

```
Returns the count of numerical and date/datetime values in a dataset,
ignoring other types of values.

Each argument may be a value or an array. Values that are not numbers or dates, including logical
and blank values, and text representations of numbers, are ignored.

>>> COUNT([2, -1.0, 11])
3
>>> COUNT([2, -1, 11, "Hello"])
3
>>> COUNT([DATE(2000, 1, 1), DATE(2000, 1, 2), DATE(2000, 1, 3), "Hello"])
3
>>> COUNT([2, -1, "Hello", DATE(2015,1,1)], True, [False, "123", "", 11.5])
4
>>> COUNT(False, True)
0
```

Kaynak: gristlabs/grist-core, commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, sandbox/grist/functions/stats.py satır 129.
