# khal-ana-fabrika: khal v0.13.0 işlevleri, ana daldaki fabrikayla

Kaynak: https://github.com/pimutils/khal, etiket `v0.13.0`, commit `b467fc89840acba578f86a532208415ad1207404`, MIT (`COPYING`).

Fabrika: `chain/fabrika/uret.py` (üretici 0.2.0) ve `chain/fabrika/hat.py`, ana dal `51de2970` + onaylı lisans kuralı
`704757c5`. Fabrika `beceriler/`, `kayit/` ve `catalog/` yollarını kendi konumundan çözdüğü için dosyaları bu klasöre
bayt bayt aynı kopyalandı (`chain/` altı); kodu değiştirilmedi. `catalog/sales-csv-read-0.1.1.zip`, `uret.py`'nin künye
tabanı olarak okuduğu arşivin bayt bayt kopyasıdır.

| Yol | İçerik |
| --- | --- |
| `chain/fabrika/beceriler/khal-*/` | Tanım dosyaları: `sozlesme.md`, `tanim.py`, `perform.py`. |
| `chain/fabrika/kaynaklar/khal-<commit>/` | khal'dan değişmeden alınan kaynak, test ve lisans dosyaları. |
| `chain/fabrika/kayit/khal-*/` | Fabrikanın kilit ve hüküm kayıtları. |
| `chain/catalog/khal-*-1.0.0.zip` | Fabrikanın ürettiği 12 paket (48–91 KB). |
| `kosu.py` | Paketi depodaki Runner'dan (`chain/skillchain/runner.py`, değiştirilmeden) çağıran betik. |
| `kanit/` | Ham hakem, Runner ve kıyas çıktıları. |

## Paketler

Her pakette `perform.py` içindeki khal tanımları kaynak dosyadan satır aralığıyla, değiştirilmeden çıkarıldı. Örnekler
khal'ın kendi testlerindendir. Beklenen değerler, paket koşmadan önce PyPI `khal==0.13.0` üzerinde gerçek sembol
çağrılarak alındı (`kanit/oracle-cikti.txt`); o dağıtımdaki kaynak dosyaların baytları commit ile aynı
(`kanit/kaynak-wheel-ozet.txt`).

| Paket | khal sembolü | Örneklerin yeri | Hakem | Runner (2 koşu) |
| --- | --- | --- | --- | --- |
| khal-guesstimedeltafstr | `parse_datetime.guesstimedeltafstr` | `tests/parse_datetime_test.py` | PASS 16 | 17/17 |
| khal-timedelta2str | `parse_datetime.timedelta2str` | `tests/parse_datetime_test.py` | PASS 6 | 7/7 |
| khal-weekdaypstr | `parse_datetime.weekdaypstr` | `tests/parse_datetime_test.py` | PASS 11 | 12/12 |
| khal-find-last-reset | `utils.find_last_reset` | `tests/utils_test.py` | PASS 7 | 8/8 |
| khal-find-last-sgr | `utils.find_last_sgr` | `tests/utils_test.py` | PASS 7 | 8/8 |
| khal-find-unmatched-sgr | `utils.find_unmatched_sgr` | `tests/utils_test.py` | PASS 10 | 11/11 |
| khal-color-wrap | `utils.color_wrap` | `tests/utils_test.py` | PASS 10 | 11/11 |
| khal-get-weekday-occurrence | `utils.get_weekday_occurrence` | `tests/utils_test.py` | PASS 20 | 21/21 |
| khal-colored | `terminal.colored` | `tests/terminal_test.py` | PASS 12 | 13/13 |
| khal-merge-columns | `terminal.merge_columns` | `tests/terminal_test.py` | PASS 5 | 6/6 |
| khal-getweeknumber | `calendar_display.getweeknumber` | `tests/cal_display_test.py` | PASS 8 | 9/9 |
| khal-delete-last-word | `ui.widgets.delete_last_word` | `tests/ui/test_widgets.py` | PASS 16 | 17/17 |

Runner sayısı vektörler + bir bozuk JSON çağrısıdır. İki koşunun çıktısı bayt bayt aynı; her çağrıda Runner yanıtı
doğrudan `tool/main.py` çağrısıyla aynı ve çıkış kodu beklenenle aynı. `uret.py --denetle` 12 arşivi aynı özetle
yeniden kurdu (`kanit/fabrika-denetle.txt`).

## Yeniden çalıştırma

```
uv venv --python python3.12 /home/py312
uv pip install --python /home/py312/bin/python --require-hashes --no-deps -r chain/requirements-runtime.txt   # depo kökündeki chain/
uv pip install --python /home/py312/bin/python pytest
cd khal-ana-fabrika/chain && /home/py312/bin/python fabrika/hat.py hakem khal-guesstimedeltafstr
cd .. && /home/py312/bin/python kosu.py khal-guesstimedeltafstr 1.0.0 --isci /home/py312/bin/python      # root olarak
```

## Paketlenmeyen işlevler

| İşlevler | Neden |
| --- | --- |
| `parse_datetime`: `timefstr`, `datetimefstr`, `construct_daynames`, `calc_day`, `datefstr_weekday`, `datetimefstr_weekday`, `guessdatetimefstr`, `guessrangefstr`, `eventinfofstr` | Saat: bugünün tarihini okur (`dt.date.today()`, `dt.datetime.now()`); son ikisi ayrıca pytz ister. |
| `parse_datetime.rrulefstr` | Dış kitaplık (pytz); doğrudan örneği yok. |
| `utils.relative_timedelta_str` | Saat. |
| `utils.generate_random_uid`, `khalendar.vdir._generate_href` | Rastgele değer üretir (`random`, `uuid4`); sabit beklenen yok. |
| `utils.localize_strip_tz`, `to_unix_time`, `to_naive_utc`, `is_aware` | Dış kitaplık (pytz) ya da örnekleri pytz ve o anki saatle kurulu. |
| `utils.get_month_abbr_len`, `calendar_display.get_weekheader` | Yerel ayara bağlı; örneği yok. |
| `utils.get_wrapped_text`, `human_formatter`, `str2alarm` | Dış kitaplık (urwid, click, icalendar). |
| `utils.json_formatter`, `utils.alarmstr2trigger`, `terminal.get_color`, `khalendar.vdir._href_safe`, `ui.widgets.delete_till_beginning_of_line`, `delete_till_end_of_line`, `goto_beginning_of_line`, `goto_end_of_line`, `cli_utils.stringify_conf` | Belgede ya da testte doğrudan örneği yok. |
| `calendar_display`: `get_calendar_color`, `get_color_list`, `str_highlight_day`, `str_week`, `vertical_month` | Dış kitaplık (click) ve takvim koleksiyonu; `vertical_month` ayrıca saat. |
| `icalendar.py` bütün işlevler, `khalendar/backend.py`, `khalendar/event.py`, `khalendar/khalendar.py` | Dış kitaplık (icalendar, dateutil, pytz); veritabanı ve dosya. |
| `settings/utils.py`: `is_timezone`, `is_timedelta`, `weeknumber_option`, `monthdisplay_option`, `is_color`, `config_checks` ve ötekiler; `settings/settings.py` | Dış kitaplık (configobj `VdtValueError`, pytz, tzlocal, xdg) ya da dosya sistemi ve ortam değişkeni. |
| `configwizard.py` (`validate_int` dahil), `controllers.py`, `cli.py`, `cli_utils.py` ötekiler, `plugins.py` | Dış kitaplık (click), ekran ve klavye etkileşimi, saat. |
| `khalendar/vdir.py` ötekiler | Dosya sistemi. |
| `ui/` ötekiler | Ekran (urwid). |

## Fabrikanın ve bu işin sınırları

1. Fabrika her becerinin `perform(girdi)` işlevini ister. Her pakette khal kodunun altına 2-3 satırlık `perform` yazıldı;
   bu yeni koddur. Beş pakette JSON'a sığmayan türler için sabit eşleme var: `guesstimedeltafstr` sonucu
   `total_seconds()`, `timedelta2str` girdisi `datetime.timedelta(**girdi)`, `get_weekday_occurrence` ve `getweeknumber`
   girdisi `date.fromisoformat`, demet döndüren üç işlevde `list(...)`. Eşleme her paketin `SOURCE.md` dosyasında yazılı.
2. `SOURCE.md` içindeki "aynı commit'ten dağıtılan wheel çalışma zamanı bağımlılığı olarak kurulur" ve
   "(pypdf kurulu ortamda)" sözleri `uret.py` sabitidir ve khal için yanlıştır. Aynı dosyanın son paragrafı doğrusunu
   yazar; yanlış cümle fabrika değişmeden kaldırılamaz.
3. Künyede `implementation.kind` `upstream_adapted` (fabrika sabiti); lisans kaydının `paths` alanı yalnız
   `references/upstream/` dosyalarını gösterir, kopyanın bulunduğu `tool/main.py` yolunu göstermez.
4. `ROLLER.md`'deki ayrı ajan ayrımı uygulanmadı: tanım ve `perform` aynı oturumda yazıldı. Kilit hakemden önce alındı.
5. Yapılan testler fabrikanın hakemi (`hat.py hakem`: doğrudan çağrı, gerçek CLI, paket pytest'i) ve Runner'dır.
   Standardın §8 dış doğrulayıcısı, Agent Skills doğrulayıcısı, imza ve usta onayı yapılmadı; künyede `usta_onayi: pending`.
6. Kıyas betiği khal'ı git çıkarımından değil PyPI dağıtımından çağırır (çıkarımda üretilen `khal/version.py` yok);
   kullanılan altı kaynak dosyanın özeti commit ile aynıdır.
