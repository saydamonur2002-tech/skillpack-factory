# grist-rept

Uygulamasız Linux (usta, 25 Aralık 2026). Aplikasyon: Grist (hesap tablosu), Apache-2.0. Beceri: hesap işlevi REPT. Tek iş.

Komut, kaynakta yazdığı gibi: `REPT(text, number_times)`.

Kaynaktaki açıklama:

```
Returns specified text repeated a number of times. Same as `text * number_times`.

The result of the REPT function cannot be longer than 32767 characters, or it raises a
ValueError.

>>> REPT("*-", 3)
'*-*-*-'
>>> REPT('-', 10)
'----------'
>>> REPT('-', 0)
''
>>> len(REPT('---', 10000))
30000
>>> REPT('---', 11000)
Traceback (most recent call last):
...
ValueError: number_times invalid
>>> REPT('-', -1)
Traceback (most recent call last):
...
ValueError: number_times invalid
```

Kaynak: gristlabs/grist-core, commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, sandbox/grist/functions/text.py satır 470.
