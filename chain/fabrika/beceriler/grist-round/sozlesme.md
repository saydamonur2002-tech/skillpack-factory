# grist-round

Uygulamasız Linux (usta, 25 Aralık 2026). Aplikasyon: Grist (hesap tablosu), Apache-2.0. Beceri: hesap işlevi ROUND. Tek iş.

Komut, kaynakta yazdığı gibi: `ROUND(value, places=0)`.

Kaynaktaki açıklama:

```
Rounds a number to a certain number of decimal places,
by default to the nearest whole number if the number of places is not given.

Rounds away from zero ('up' for positive numbers)
in the case of a tie, i.e. when the last digit is 5.

>>> ROUND(1.4)
1.0
>>> ROUND(1.5)
2.0
>>> ROUND(2.5)
3.0
>>> ROUND(-2.5)
-3.0
>>> ROUND(2.15, 1)
2.2
>>> ROUND(-1.475, 2)
-1.48
>>> ROUND(21.5, -1)
20.0
>>> ROUND(626.3,-3)
1000.0
>>> ROUND(1.98,-1)
0.0
>>> ROUND(-50.55,-2)
-100.0
>>> ROUND(0)
0.0
```

Kaynak: gristlabs/grist-core, commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, sandbox/grist/functions/math.py satır 622.
