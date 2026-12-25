# grist-if

Uygulamasız Linux (usta, 25 Aralık 2026). Aplikasyon: Grist (hesap tablosu), Apache-2.0. Beceri: hesap işlevi IF. Tek iş.

Komut, kaynakta yazdığı gibi: `IF(logical_expression, value_if_true, value_if_false)`.

Kaynaktaki açıklama:

```
Returns one value if a logical expression is `True` and another if it is `False`.

The equivalent Python expression is:
```
value_if_true if logical_expression else value_if_false
```

Since Grist supports multi-line formulas, you may also use Python blocks such as:
```
if logical_expression:
  return value_if_true
else:
  return value_if_false
```

NOTE: Grist follows Excel model by only evaluating one of the value expressions, by
automatically wrapping the expressions to use lazy evaluation. This allows `IF(False, 1/0, 1)`
to evaluate to `1` rather than raise an exception.

>>> IF(12, "Yes", "No")
'Yes'
>>> IF(None, "Yes", "No")
'No'
>>> IF(True, 0.85, 0.0)
0.85
>>> IF(False, 0.85, 0.0)
0.0

More tests:
>>> IF(True, lambda: (1/0), lambda: (17))  # doctest: +IGNORE_EXCEPTION_DETAIL
Traceback (most recent call last):
...
ZeroDivisionError: integer division or modulo by zero
>>> IF(False, lambda: (1/0), lambda: (17))
17
```

Kaynak: gristlabs/grist-core, commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, sandbox/grist/functions/logical.py satır 35.
