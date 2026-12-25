# grist-ceiling

Uygulamasız Linux (usta, 25 Aralık 2026). Aplikasyon: Grist (hesap tablosu), Apache-2.0. Beceri: hesap işlevi CEILING. Tek iş.

Komut, kaynakta yazdığı gibi: `CEILING(value, factor=1)`.

Kaynaktaki açıklama:

```
Rounds a number up to the nearest multiple of factor, or the nearest integer if the factor is
omitted or 1.

>>> CEILING(2.5, 1)
3
>>> CEILING(-2.5, -2)
-4
>>> CEILING(-2.5, 2)
-2
>>> CEILING(1.5, 0.1)
1.5
>>> CEILING(0.234, 0.01)
0.24
```

Kaynak: gristlabs/grist-core, commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, sandbox/grist/functions/math.py satır 165.
