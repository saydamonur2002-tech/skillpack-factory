# grist-sumproduct

Uygulamasız Linux (usta, 25 Aralık 2026). Aplikasyon: Grist (hesap tablosu), Apache-2.0. Beceri: hesap işlevi SUMPRODUCT. Tek iş.

Komut, kaynakta yazdığı gibi: `SUMPRODUCT(array1, *more_arrays)`.

Kaynaktaki açıklama:

```
Multiplies corresponding components in two equally-sized arrays,
and returns the sum of those products.

>>> SUMPRODUCT([3,8,1,4,6,9], [2,6,5,7,7,3])
156
>>> SUMPRODUCT([], [], [])
0
>>> SUMPRODUCT([-0.25], [-2], [-3])
-1.5
>>> SUMPRODUCT([-0.25, -0.25], [-2, -2], [-3, -3])
-3.0
```

Kaynak: gristlabs/grist-core, commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, sandbox/grist/functions/math.py satır 819.
