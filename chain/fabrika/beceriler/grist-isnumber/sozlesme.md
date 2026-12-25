# grist-isnumber

Uygulamasız Linux (usta, 25 Aralık 2026). Aplikasyon: Grist (hesap tablosu), Apache-2.0. Beceri: hesap işlevi ISNUMBER. Tek iş.

Komut, kaynakta yazdığı gibi: `ISNUMBER(value)`.

Kaynaktaki açıklama:

```
Checks whether a value is a number.

>>> ISNUMBER(17)
True
>>> ISNUMBER(-123.123423)
True
>>> ISNUMBER(False)
True
>>> ISNUMBER(float('nan'))
True
>>> ISNUMBER(float('inf'))
True
>>> ISNUMBER('17')
False
>>> ISNUMBER(None)
False
>>> ISNUMBER(datetime.date(2011, 1, 1))
False

More tests:
>>> ISNUMBER(AltText("text"))
False
>>> ISNUMBER('')
False
```

Kaynak: gristlabs/grist-core, commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, sandbox/grist/functions/info.py satır 162.
