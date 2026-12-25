# grist-sum kaynak kaydı

## Çalışan sembol

| Alan | Değer |
| --- | --- |
| Depo | https://github.com/gristlabs/grist-core |
| Commit | `feea36f89ac0a73d72fe7e2e952f8122e7408fc6` |
| Dosya | `sandbox/grist/functions/math.py` |
| Sembol | `SUM` |
| Paketteki giriş | `tool/main.py` içindeki `run` |

## Kaynak eşlemesi

| Kaynak yolu | Paket yolu | Kullanılan tanımlar |
| --- | --- | --- |
| `sandbox/grist/functions/math.py` | `references/upstream/sandbox/grist/functions/math.py` | `SUM`, `_chain`, `_chain_numeric_a` |
| `sandbox/grist/functions/info.py` | `references/upstream/sandbox/grist/functions/info.py` | `ISNUMBER`, `ISLOGICAL` |
| `LICENSE.txt` | `licenses/grist-core-LICENSE.txt` | — |
| `NOTICE.txt` | `licenses/grist-core-NOTICE.txt` | — |

## Değişiklikler ve kapsam

Kaynak dosyalar değiştirilmemiştir; baytları commit'teki baytlarla aynıdır ve çalışan kod bu dosyalardan okunur.

`tool/main.py` iki dosyayı modül olarak içe aktarmaz. Dosyayı ayrıştırır ve yalnız yukarıdaki tabloda adı geçen beş işlev
tanımını yürütür. Dosyaların modül düzeyindeki öteki satırları, bu arada `import` satırları, yürütülmez. Bunun nedeni:
`math.py` modül olarak yüklendiğinde `roman` kitaplığını ve `functions.info` modülünü, o da `chardet`, `dateutil` ve Grist
veri motorunun modüllerini ister. `SUM` bunların hiçbirini kullanmaz. `ISNUMBER` ve `ISLOGICAL` için gereken tek ad,
standart kitaplıktaki `numbers` modülüdür ve `info.py` dosyasındaki gibi aynı adla verilir.

Aynı dosyalardaki öteki işlevler bu paketin kapsamında değildir.

## Girdi ve çıktı eşlemesi

- Çağrı: `SUM(*values)`. `values` dizisinin her öğesi sırayla bir argümandır.
- JSON sayısı Python `int` ya da `float` olur; `true`/`false` `bool`, `null` `None`, metin `str`, dizi `list` olur.
- Dönen sayı RFC 8785 ile yazılır. Bu yazım `int` ile aynı değerdeki `float` arasında ayrım taşımaz (`52.0` → `52`).
- Dönen değer RFC 8785 ile yazılamıyorsa (sonlu değil ya da mutlak değeri 2^53−1'den büyük tamsayı) yanıt `INVALID_INPUT` olur.

## Referans davranış

`tests/vectors.json` içindeki `upstream` vektörlerinin beklenen değerleri, yukarıdaki commit'te gerçek
`functions.math.SUM` sembolünün ayrı bir süreçte doğrudan çağrısından alınmıştır. Girdileri `ornek-1` … `ornek-5` için
`math.py` dosyasındaki `SUM` belge örnekleridir (satır 789–800). Yeniden çalıştırma:

```sh
git init g && cd g
git fetch --depth 1 https://github.com/gristlabs/grist-core feea36f89ac0a73d72fe7e2e952f8122e7408fc6
git checkout FETCH_HEAD
python3.12 -m venv v && v/bin/pip install --no-deps -r sandbox/requirements.txt
cd sandbox/grist
../../v/bin/python -I -c "import sys; sys.path.insert(0, '.'); from functions.math import SUM; print(repr(SUM(*[[5, 15, 30]])))"
```

Son satırdaki argüman listesi vektörün `values` alanıdır. `contract` vektörleri çağrı sözleşmesine dayanır.

## Üçüncü taraf bileşenler

Pakette Grist dosyaları dışında üçüncü taraf kod yoktur. Çalışma zamanı bağımlılıkları pakete katılmaz; ortamdan gelir:

| Bileşen | Sürüm | Dağıtım ve SHA-256 | Kaynak commit'i |
| --- | --- | --- | --- |
| fastjsonschema | 2.22.3 | `fastjsonschema-2.22.3-py3-none-any.whl` `f670b443830b75aca3f00b75949efa20f4b2a80302ec7a21505c28dd54cffd43` | https://github.com/horejsek/python-fastjsonschema `9d3f5ee74d0749ef4abf695f370437aca5f9d56c` (etiket `v2.22.3`) |
| rfc8785 | 0.1.4 | `rfc8785-0.1.4-py3-none-any.whl` `520d690b448ecf0703691c76e1a34a24ddcd4fc5bc41d589cb7c58ec651bcd48` | https://github.com/trailofbits/rfc8785.py `4d9b161f6054301d98d0566e813d020fb019ee10` (etiket `v0.1.4`) |

Dağıtımlar PyPI'da yayımlanan arşivlerdir. İçlerindeki Python dosyaları yukarıdaki commit'lerdeki dosyalarla bayt bayt
aynıdır (`fastjsonschema/`, `src/rfc8785/`). fastjsonschema girdi şemasını, rfc8785 yanıtın yazımını yapar.
fastjsonschema şemayı Draft 2019-09 üreticisiyle derler; girdi şeması yalnız Draft 2020-12 ile aynı anlamı taşıyan
anahtarları kullanır (`type`, `required`, `properties`, `additionalProperties`, `items`, `minItems`, `anyOf`).
