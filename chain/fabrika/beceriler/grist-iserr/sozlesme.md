# grist-iserr

Uygulamasız Linux (usta, 25 Aralık 2026). Aplikasyon: Grist (hesap tablosu), Apache-2.0. Beceri: hesap işlevi ISERR. Tek iş.

Komut, kaynakta yazdığı gibi: `ISERR(value)`.

Kaynaktaki açıklama:

```
Checks whether a value is an error. In other words, it returns true
if using `value` directly would raise an exception.

NOTE: Grist implements this by automatically wrapping the argument to use lazy evaluation.

A more Pythonic approach to checking for errors is:
```
try:
  ... value ...
except Exception, err:
  ... do something about the error ...
```

For example:

>>> ISERR("Hello")
False

More tests:
>>> ISERR(lambda: (1/0.1))
False
>>> ISERR(lambda: (1/0.0))
True
>>> ISERR(lambda: "test".bar())
True
>>> ISERR(lambda: "test".upper())
False
>>> ISERR(lambda: AltText("A"))
False
>>> ISERR(lambda: float('nan'))
False
>>> ISERR(lambda: None)
False
```

Kaynak: gristlabs/grist-core, commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, sandbox/grist/functions/info.py satır 32.
