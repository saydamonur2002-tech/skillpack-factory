# grist-trim

Uygulamasız Linux (usta, 25 Aralık 2026). Aplikasyon: Grist (hesap tablosu), Apache-2.0. Beceri: hesap işlevi TRIM. Tek iş.

Komut, kaynakta yazdığı gibi: `TRIM(text)`.

Kaynaktaki açıklama:

```
Removes all spaces from text except for single spaces between words. Note that TRIM does not
remove other whitespace such as tab or newline characters.

>>> TRIM(" First Quarter\n    Earnings     ")
'First Quarter\n Earnings'
>>> TRIM("")
''
```

Kaynak: gristlabs/grist-core, commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, sandbox/grist/functions/text.py satır 680.
