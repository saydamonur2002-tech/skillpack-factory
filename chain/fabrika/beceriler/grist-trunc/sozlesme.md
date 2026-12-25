# grist-trunc

Uygulamasız Linux (usta, 25 Aralık 2026). Aplikasyon: Grist (hesap tablosu), Apache-2.0. Beceri: hesap işlevi TRUNC. Tek iş.

Komut, kaynakta yazdığı gibi: `TRUNC(value, places=0)`.

Kaynaktaki açıklama:

```
Truncates a number to a certain number of significant digits by omitting less significant
digits.

>>> TRUNC(8.9)
8
>>> TRUNC(-8.9)
-8
>>> TRUNC(0.45)
0
```

Kaynak: gristlabs/grist-core, commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, sandbox/grist/functions/math.py satır 868.
