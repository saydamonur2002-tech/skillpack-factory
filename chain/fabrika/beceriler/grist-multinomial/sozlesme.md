# grist-multinomial

Uygulamasız Linux (usta, 25 Aralık 2026). Aplikasyon: Grist (hesap tablosu), Apache-2.0. Beceri: hesap işlevi MULTINOMIAL. Tek iş.

Komut, kaynakta yazdığı gibi: `MULTINOMIAL(value1, *more_values)`.

Kaynaktaki açıklama:

```
Returns the factorial of the sum of values divided by the product of the values' factorials.

>>> MULTINOMIAL(2, 3, 4)
1260
>>> MULTINOMIAL(3)
1
>>> MULTINOMIAL(1,2,3)
60
>>> MULTINOMIAL(0,2,4,6)
13860
```

Kaynak: gristlabs/grist-core, commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, sandbox/grist/functions/math.py satır 469.
