# Bağımlılık klasörü

grist paketlerinin çalışma zamanı bağımlılıkları yalnız burada durur; paketlerin içinde kopyası yoktur.
Paket künyesi bunları `runtime.dependencies` içinde sürüm ve SHA-256 ile, `path: null` olarak bildirir (Standart v3.0.0 §3:
önceden sağlanan çevrimdışı depo). Paket bu klasörün yerini bilmez; işçi ortamı bu klasörden kurulur.

| Dosya | Sürüm | Lisans | Kaynak |
| --- | --- | --- | --- |
| `fastjsonschema-2.22.3-py3-none-any.whl` | 2.22.3 | BSD-3-Clause (`licenses/fastjsonschema-2.22.3-LICENSE`) | https://github.com/horejsek/python-fastjsonschema `9d3f5ee74d0749ef4abf695f370437aca5f9d56c` (etiket `v2.22.3`) |
| `rfc8785-0.1.4-py3-none-any.whl` | 0.1.4 | Apache-2.0 (`licenses/rfc8785-0.1.4-LICENSE`) | https://github.com/trailofbits/rfc8785.py `4d9b161f6054301d98d0566e813d020fb019ee10` (etiket `v0.1.4`) |

Arşivler PyPI'dan alınmış, değiştirilmemiştir; özetleri `SHA256SUMS` içindedir. Lisans metinleri arşivlerin içinden alınmıştır.

Kurulum (ağsız, özet denetimli): `sh ortam.sh <işçi ortamının python'u>`
