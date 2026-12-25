# grist-mina

Uygulamasız Linux (usta, 25 Aralık 2026). Aplikasyon: Grist (hesap tablosu), Apache-2.0. Beceri: hesap işlevi MINA. Tek iş.

Komut, kaynakta yazdığı gibi: `MINA(value, *more_values)`.

Kaynaktaki açıklama:

```
Returns the minimum numeric value in a dataset.

Each argument may be a value of an array. Values that are not numbers, including dates and text
representations of numbers, are counted as 0 (zero). Logical value of True is counted as 1, and
False as 0. Returns 0 if the arguments contain no numbers.

>>> MINA([2, -1.5, 11.5])
-1.5
>>> MINA([2, -1.5, "Hello", DATE(2015, 1, 1)], True, [False, "123", "", 11.5])
-1.5
>>> MINA(True, 123)
1
>>> MINA("-123", 123)
0
>>> MINA("Hello", "123", DATE(2015, 1, 1))
0
```

Kaynak: gristlabs/grist-core, commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, sandbox/grist/functions/stats.py satır 395.
