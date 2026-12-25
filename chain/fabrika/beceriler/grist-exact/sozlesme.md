# grist-exact

Uygulamasız Linux (usta, 25 Aralık 2026). Aplikasyon: Grist (hesap tablosu), Apache-2.0. Beceri: hesap işlevi EXACT. Tek iş.

Komut, kaynakta yazdığı gibi: `EXACT(string1, string2)`.

Kaynaktaki açıklama:

```
Tests whether two strings are identical. Same as `string2 == string2`.

>>> EXACT("word", "word")
True
>>> EXACT("Word", "word")
False
>>> EXACT("w ord", "word")
False
```

Kaynak: gristlabs/grist-core, commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, sandbox/grist/functions/text.py satır 125.
