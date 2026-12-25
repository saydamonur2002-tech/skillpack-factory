# grist-and

Uygulamasız Linux (usta, 25 Aralık 2026). Aplikasyon: Grist (hesap tablosu), Apache-2.0. Beceri: hesap işlevi AND. Tek iş.

Komut, kaynakta yazdığı gibi: `AND(logical_expression, *logical_expressions)`.

Kaynaktaki açıklama:

```
Returns True if all of the arguments are logically true, and False if any are false.
Same as `all([value1, value2, ...])`.

>>> AND(1)
True
>>> AND(0)
False
>>> AND(1, 1)
True
>>> AND(1,2,3,4)
True
>>> AND(1,2,3,4,0)
False
```

Kaynak: gristlabs/grist-core, commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, sandbox/grist/functions/logical.py satır 5.
