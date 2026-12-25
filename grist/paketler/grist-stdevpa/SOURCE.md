# grist-stdevpa kaynak kaydı

## Çalışan sembol

| Alan | Değer |
| --- | --- |
| Depo | https://github.com/gristlabs/grist-core |
| Commit | `feea36f89ac0a73d72fe7e2e952f8122e7408fc6` |
| Dosya | `sandbox/grist/functions/stats.py` (satır 613) |
| Sembol | `STDEVPA` |
| Paketteki giriş | `tool/main.py` içindeki `run` |

## Kaynak eşlemesi

| Kaynak yolu | Paket yolu | Yürütülen tanımlar |
| --- | --- | --- |
| `sandbox/grist/functions/stats.py` | `references/upstream/sandbox/grist/functions/stats.py` | `STDEVPA`, `_mean`, `_ss`, `_stddev` |
| `sandbox/grist/functions/math.py` | `references/upstream/sandbox/grist/functions/math.py` | `_chain`, `_chain_numeric_a` |
| `sandbox/grist/functions/info.py` | `references/upstream/sandbox/grist/functions/info.py` | `ISLOGICAL`, `ISNUMBER`, `numbers` |
| `LICENSE.txt` | `licenses/grist-core-LICENSE.txt` | — |
| `NOTICE.txt` | `licenses/grist-core-NOTICE.txt` | — |

## Değişiklikler ve kapsam

Kaynak dosyalar değiştirilmemiştir; baytları commit'teki baytlarla aynıdır ve çalışan kod bu dosyalardan okunur.

`tool/main.py` dosyaları modül olarak içe aktarmaz. Her dosyayı ayrıştırır ve yalnız yukarıdaki tabloda adı geçen üst düzey
tanımları (işlev, sabit, standart kitaplık içe aktarması) dosyadaki sırayla, ortak bir ad alanında yürütür. Dosyaların öteki
satırları yürütülmez. Bunun nedeni: bu dosyalar modül olarak yüklendiğinde Grist veri motorunun modüllerini ve `STDEVPA`
işlevinin kullanmadığı kitaplıkları ister. Tablodaki adlar, işlevin gövdesinden başlayarak kullanılan adların izlenmesiyle
bulunmuştur; hepsi kaynak dosyalarda ya da Python standart kitaplığında tanımlıdır.

Aynı dosyalardaki öteki işlevler bu paketin kapsamında değildir.

## Girdi ve çıktı eşlemesi

- Çağrı: `islev(*(girdi[a] for a in ['value']), *girdi.get('more_values', ()))`; `girdi` stdin'deki JSON nesnesidir.
- JSON sayısı Python `int` ya da `float` olur; `true`/`false` `bool`, `null` `None`, metin `str`, dizi `list`, nesne `dict` olur.
- Dönen değer RFC 8785 ile yazılır. Bu yazım `int` ile aynı değerdeki `float` arasında ayrım taşımaz.
- İşlev hata yükseltirse ya da dönen değer RFC 8785 ile yazılamıyorsa yanıt `INVALID_INPUT` olur.

## Referans davranış

`tests/vectors.json` içindeki `upstream` vektörlerinin girdileri kaynak dosyadaki `STDEVPA` belge örneklerinde geçen
çağrılardır; beklenen değerleri yukarıdaki commit'te gerçek `functions.stats.STDEVPA` sembolünün ayrı bir süreçte
doğrudan çağrısından alınmıştır. `contract` vektörleri kaynaktan gelmez; çağrı sözleşmesine ve girdi şemasına dayanır.
Yeniden çalıştırma:

```sh
git init g && cd g
git fetch --depth 1 https://github.com/gristlabs/grist-core feea36f89ac0a73d72fe7e2e952f8122e7408fc6
git checkout FETCH_HEAD
python3.12 -m venv v && v/bin/pip install --no-deps -r sandbox/requirements.txt
cd sandbox/grist
../../v/bin/python -I - <<'KOD'
import json, sys
sys.path.insert(0, ".")
from functions.stats import STDEVPA as islev
girdi = json.loads('{"value":[2,5,8,13,10]}')
print(repr(islev(*(girdi[a] for a in ['value']), *girdi.get('more_values', ()))))
KOD
```

`girdi` satırındaki değer vektörün `input` alanıdır (burada `ornek-1`).

## Üçüncü taraf bileşenler

Pakette Grist dosyaları dışında üçüncü taraf kod yoktur. Çalışma zamanı bağımlılıkları pakete katılmaz; ortamdan gelir:

| Bileşen | Sürüm | Dağıtım ve SHA-256 | Kaynak commit'i |
| --- | --- | --- | --- |
| fastjsonschema | 2.22.3 | `fastjsonschema-2.22.3-py3-none-any.whl` `f670b443830b75aca3f00b75949efa20f4b2a80302ec7a21505c28dd54cffd43` | https://github.com/horejsek/python-fastjsonschema `9d3f5ee74d0749ef4abf695f370437aca5f9d56c` (etiket `v2.22.3`) |
| rfc8785 | 0.1.4 | `rfc8785-0.1.4-py3-none-any.whl` `520d690b448ecf0703691c76e1a34a24ddcd4fc5bc41d589cb7c58ec651bcd48` | https://github.com/trailofbits/rfc8785.py `4d9b161f6054301d98d0566e813d020fb019ee10` (etiket `v0.1.4`) |

Dağıtımlar PyPI'da yayımlanan arşivlerdir. İçlerindeki Python dosyaları yukarıdaki commit'lerdeki dosyalarla bayt bayt
aynıdır (`fastjsonschema/`, `src/rfc8785/`). fastjsonschema girdi şemasını, rfc8785 yanıtın yazımını yapar.
fastjsonschema şemayı Draft 2019-09 üreticisiyle derler; girdi şeması yalnız Draft 2020-12 ile aynı anlamı taşıyan
anahtarları kullanır (`type`, `required`, `properties`, `additionalProperties`, `items`).
