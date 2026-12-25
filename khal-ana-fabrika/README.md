# khal v0.13.0 işlevleri: fabrikanın referans üretimi (1.1.0)

Kaynak: https://github.com/pimutils/khal, etiket `v0.13.0`, commit `b467fc89840acba578f86a532208415ad1207404`, MIT (`COPYING`).

12 paket artık fabrikanın kendi dizinlerinde, fabrikanın kendisiyle üretiliyor; fabrikanın kopyası ve ayrı koşu betiği yok.
Durum: usta onayı bekliyor (`usta_onayi: pending`), ana dala birleştirilmedi, imza yok.

| Yol | İçerik |
| --- | --- |
| `chain/fabrika/beceriler/khal-*/` | `sozlesme.md` (tasarım), `tanim.py` (tasarım + KUDÜS testi), `perform.py` (BABİL). |
| `chain/fabrika/kaynaklar/khal-<commit>/` | khal'dan değişmeden alınan kaynak, test ve lisans dosyaları. |
| `chain/fabrika/kayit/khal-*/` | Kilit ve hüküm kayıtları (1.1.0). |
| `chain/catalog/khal-*-1.1.0.zip` | Fabrikanın ürettiği 12 paket (46–88 KB). |
| `khal-ana-fabrika/kanit/` | 1.1.0 için ham hakem, Runner, belirlenim, köken/lisans ve kapı çıktıları. |
| `khal-ana-fabrika/surum-1.0.0/` | İlk üretim olduğu gibi korunur: 12 arşiv, tanım dosyaları, kayıtlar, kanıt. |

## Giderilen beş sapma

| # | 1.0.0'daki sapma | 1.1.0'da |
| --- | --- | --- |
| 1 | `perform` içinde yeni kod | `perform` yalnız girdi-çıktı uyarlamasıdır: `islev = <sembol>` ve tek `return`. Eşleme `sozlesme.md` ve `SOURCE.md` içinde yazılı. 12 pakette `perform`'dan önceki her satırın khal git nesnesindeki satırla aynı olduğu ve başka satır bulunmadığı denetlendi (`kanit/koken-lisans.txt`). |
| 2 | Fabrikanın kopyası ve `kosu.py` | Kopya ve betik silindi. Tanımlar `chain/fabrika/` altında, arşivler `chain/catalog/` içinde; Runner kendi komut satırıyla çağrıldı. |
| 3 | `SOURCE.md`'de khal için yanlış iki cümle | `uret.py`'de cümleler isteğe bağlı iki tanım alanından okunur (`UPSTREAM['calisma_yolu']`, `['kiyas_ortami']`); alan yoksa eski metin yazılır. |
| 4 | Lisans kaydı kopyanın bulunduğu `tool/main.py` yolunu göstermiyordu | `UPSTREAM['kopya_yollari']` ile `license.components[].paths` içine yazılır. `implementation.kind: upstream_adapted` değişmedi: çalışan sembol `perform` bir uyarlamadır, özgün kanıt ayrı yolda durur (standart §3, §4.3); bu bir sapma değildir. |
| 5 | Tanım ve kod aynı oturumda yazılmıştı | `ROLLER.md` uygulandı: sözleşmeyi yürütücü oturum yazdı; testleri (kapsam kimlikleri, vektörler, kıyas betiği) KUDÜS ajanı, `perform.py` dosyalarını BABİL ajanı ayrı dizinlerde, birbirinin çıktısını görmeden yazdı. Kilit koddan önce alındı; hakem ilk koşuda 12/12 PASS verdi. |

Fabrika değişikliği yalnız `chain/fabrika/uret.py` içindedir (8 satır eklendi, 3 satır değişti) ve geriye uyumludur: mevcut 367
beceri `--denetle` ile değişiklikten önce ve sonra aynı özetleri verdi.

## Paketler ve test sonuçları

| Paket | khal sembolü | Vektör | Hakem | Runner (2 koşu) |
| --- | --- | --- | --- | --- |
| khal-guesstimedeltafstr | `parse_datetime.guesstimedeltafstr` | 16 | PASS | 17/17 |
| khal-timedelta2str | `parse_datetime.timedelta2str` | 6 | PASS | 7/7 |
| khal-weekdaypstr | `parse_datetime.weekdaypstr` | 11 | PASS | 12/12 |
| khal-find-last-reset | `utils.find_last_reset` | 7 | PASS | 8/8 |
| khal-find-last-sgr | `utils.find_last_sgr` | 7 | PASS | 8/8 |
| khal-find-unmatched-sgr | `utils.find_unmatched_sgr` | 10 | PASS | 11/11 |
| khal-color-wrap | `utils.color_wrap` | 10 | PASS | 11/11 |
| khal-get-weekday-occurrence | `utils.get_weekday_occurrence` | 20 | PASS | 21/21 |
| khal-colored | `terminal.colored` | 12 | PASS | 13/13 |
| khal-merge-columns | `terminal.merge_columns` | 5 | PASS | 6/6 |
| khal-getweeknumber | `calendar_display.getweeknumber` | 8 | PASS | 9/9 |
| khal-delete-last-word | `ui.widgets.delete_last_word` | 16 | PASS | 17/17 |

- Hakem (`hat.py hakem`): doğrudan çağrı, arşivden açılan gerçek CLI ve paketin kendi pytest'i. `kanit/fabrika-hakem.txt`.
- Runner: her vektör ve bir bozuk JSON, `python -m skillchain.runner run <ad> <sürüm> <sha256>` ile. Yanıt baytları beklenen
  zarfla ve doğrudan `tool/main.py` çağrısıyla, çıkış kodu beklenenle karşılaştırıldı. `kanit/runner-1.txt`, `runner-2.txt`;
  döngünün metni `kanit/runner-dongu.py` (kanıt kaydı; fabrikanın parçası değil).
- Örnekler khal'ın kendi testlerindeki 85 örneğin tamamıdır; uydurma örnek yok. Beklenen değerler paket koşmadan önce
  gerçek khal 0.13.0 çağrısından alındı ve khal testlerindeki değerlerle uyuşuyor.

## Köken ve lisans doğrulaması

`kanit/koken-lisans.txt`: paketler, bağımsız alınan khal deposunun git nesneleriyle karşılaştırıldı; 12 paket × 14 denetim.

- Uzak `v0.13.0` etiketi künyedeki commit'e çözülüyor.
- `source.files` özetleri = git nesnesi = paketteki bayt; envanter her dosyayı kapsıyor.
- `tool/main.py` içindeki kopya satırlar git nesnesindeki satırlarla aynı.
- `licenses/khal-COPYING` = depodaki `COPYING`; gövdesi SPDX MIT metniyle aynı; altı kaynak dosyanın başlığı, `pyproject.toml`
  ve PyPI üst verisi MIT.
- `LICENSE` birinci taraf MIT + üçüncü taraf göndermesi; `NOTICE` khal'ı, hak sahibini, depoyu, commit'i ve lisans dosyasını
  bağlıyor; künyede `khal` bileşeni MIT, kapsam `skill`.
- Ana dalın lisans ve güvenlik kapısı (`kalite/kapi.py`): sonuç `kanit/kapi.md`.

## Deterministik arşiv

`kanit/belirlenim.txt`: (1) `uret.py --denetle` dört farklı saat dilimi, yerel ayar ve hash tohumuyla 12 arşivi aynı özetle
kurdu; (2) fabrika dosyaları başka bir yola kopyalanıp sıfırdan kuruldu, özetler aynı; (3) arşivler sıkıştırmasız, adlar
sıralı, tarih 1980-01-01, kip 0644, tek kök.

## Yeniden çalıştırma

```
cd chain
$PY fabrika/uret.py --denetle $(ls fabrika/beceriler | grep '^khal-')
$PY fabrika/hat.py hakem khal-guesstimedeltafstr
printf '%s' '{"delta_string":"10m"}' | SKILLCHAIN_WORKER_PYTHON=$PY $PY -m skillchain.runner run khal-guesstimedeltafstr 1.1.0 <arşiv sha256>
```

`$PY`, DEMO.md adım 2'deki işçi ortamıdır; hakemin paket testleri için ayrıca `pytest` kurulur. Runner kök kullanıcı ister.

## Bilinen sınırlar

- `khal-timedelta2str`: alanlar `datetime.timedelta` aralığını aşarsa kaynak `OverflowError` verir; yanıt `INTERNAL_ERROR`.
- `khal-guesstimedeltafstr`: kaynak, bozuk sayı için `ValueError` olmayan `DateTimeParseError` atar; bu durumda yanıt
  `INTERNAL_ERROR` olur. khal'da örneği yok, vektörü de yok.
- `khal-get-weekday-occurrence`: khal testindeki `datetime` örnekleri aynı günün tarihi olarak verildi.
- Hiçbir khal örneği `width` ve `number` alanlarını boş bırakmadığı için bu varsayılanlar test edilmedi.
- Standardın §8 dış doğrulayıcısı, Agent Skills doğrulayıcısı, imza ve usta onayı yapılmadı.
- Kıyas betiği khal'ı PyPI dağıtımından çağırır; kullanılan kaynak dosyaların özeti commit ile aynıdır.

Paketlenmeyen khal işlevlerinin listesi ve nedenleri değişmedi: `surum-1.0.0/README.md` (ilk üretimin belgesi).

## Tam regresyon (`kalite/regresyon.py`)

Aynı ortamda iki koşu: bu dal (`f5061e8d`) ve ana dalın temiz kopyası (`51de2970`). Ham özetler ve düşen iki takımın
günlükleri `kanit/regresyon/` içinde.

| | Bu dal | Ana dal |
| --- | --- | --- |
| Karar | KALDI | KALDI |
| Geçen takım | 8 / 10 (199 test) | 8 / 10 (199 test) |
| Altın dosyalar | 22 / 22 tamam | 22 / 22 tamam |
| Kapı | GECTI, 263 bulgu kimliği | GECTI, aynı 263 kimlik |
| `test_kapi` | 1 düştü: `391 != 12` | 1 düştü: `379 != 12` |
| `test_f7` | 1 düştü: `test_reproducible_archive` | aynı test, aynı özetle düştü |

On takımın sonuçları ve vaka listeleri iki koşuda aynı. Düşen iki test ana dalda da düşüyor: `test_kapi` katalogda sabit 12
arşiv bekliyor; `test_f7` C ile derlenen `sales-monthly-total-c-0.1.1` arşivini bu makinede aynı özetle yeniden kuramıyor.
khal paketleri yeni bir düşme ya da yeni bir kapı bulgusu getirmedi; tek fark `test_kapi` iletisindeki arşiv sayısıdır.
