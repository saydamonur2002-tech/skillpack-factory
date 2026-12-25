# grist-sum sözleşmesi

Görev: Grist `SUM` işlevini çağırmak. Girdi `values` dizisidir; her öğe bir sayı, bir mantıksal değer ya da bir dizidir
(dizinin öğeleri sayı, mantıksal değer, metin ya da null). Çağrı `SUM(*values)`. Sonuç tek sayıdır.
Kaynak: https://github.com/gristlabs/grist-core commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6,
`sandbox/grist/functions/math.py`, `SUM`. Örnek girdiler yalnız kaynak dosyadaki belge örnekleridir.
Hesap kodu ortak `grist-ortak` 1.0.0 dağıtımından (`grist_ortak` modülü) alınır; pakette kopyası yoktur.
