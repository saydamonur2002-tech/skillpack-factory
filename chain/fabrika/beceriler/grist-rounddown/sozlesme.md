# grist-rounddown

Uygulamasız Linux (usta, 25 Aralık 2026). Aplikasyon: Grist (hesap tablosu), Apache-2.0. Beceri: hesap işlevi ROUNDDOWN. Tek iş.

Komut, kaynakta yazdığı gibi: `ROUNDDOWN(value, places=0)`.

Kaynaktaki açıklama:

```
Rounds a number to a certain number of decimal places, always rounding down towards zero.

>>> ROUNDDOWN(3.2, 0)
3
>>> ROUNDDOWN(76.9,0)
76
>>> ROUNDDOWN(3.14159, 3)
3.141
>>> ROUNDDOWN(-3.14159, 1)
-3.1
>>> ROUNDDOWN(31415.92654, -2)
31400
```

Kaynak: gristlabs/grist-core, commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, sandbox/grist/functions/math.py satır 660.
