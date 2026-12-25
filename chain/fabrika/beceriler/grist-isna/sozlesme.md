# grist-isna

Uygulamasız Linux (usta, 25 Aralık 2026). Aplikasyon: Grist (hesap tablosu), Apache-2.0. Beceri: hesap işlevi ISNA. Tek iş.

Komut, kaynakta yazdığı gibi: `ISNA(value)`.

Kaynaktaki açıklama:

```
Checks whether a value is the error `#N/A`.

>>> ISNA(float('nan'))
True
>>> ISNA(0.0)
False
>>> ISNA('text')
False
>>> ISNA(float('-inf'))
False
```

Kaynak: gristlabs/grist-core, commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, sandbox/grist/functions/info.py satır 126.
