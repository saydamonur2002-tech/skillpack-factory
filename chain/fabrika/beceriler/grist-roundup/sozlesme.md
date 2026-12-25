# grist-roundup

Uygulamasız Linux (usta, 25 Aralık 2026). Aplikasyon: Grist (hesap tablosu), Apache-2.0. Beceri: hesap işlevi ROUNDUP. Tek iş.

Komut, kaynakta yazdığı gibi: `ROUNDUP(value, places=0)`.

Kaynaktaki açıklama:

```
Rounds a number to a certain number of decimal places, always rounding up away from zero.

>>> ROUNDUP(3.2,0)
4
>>> ROUNDUP(76.9,0)
77
>>> ROUNDUP(3.14159, 3)
3.142
>>> ROUNDUP(-3.14159, 1)
-3.2
>>> ROUNDUP(31415.92654, -2)
31500
```

Kaynak: gristlabs/grist-core, commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, sandbox/grist/functions/math.py satır 678.
