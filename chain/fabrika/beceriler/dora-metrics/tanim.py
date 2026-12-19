from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "dora-metrics"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the four DORA metrics (deployment frequency, lead time, change failure rate, time to restore) "
            "for a closed date period from a deployment log table, exactly, as a one-row table.")
GOVDE = (
    "Dağıtım kayıtları tablosundan, verilen dönem için dört DORA metriğini (dağıtım sıklığı, değişiklik süresi, "
    "değişiklik hata oranı, geri dönüş süresi) birlikte hesaplar ve tek satırlık yeni tablo döndürür. Çıktı ekip ya "
    "da kişi değerlendirmesi için değildir; DORA performans bandı verilmez.\n\n"
    "Girdi: `table`, `deployed_at_column`, `committed_at_column`, `status_column`, `restored_at_column`, "
    "`status_labels` (tam olarak `failed` ve `succeeded`), `period_start`, `period_end` (`YYYY-MM-DD`), `decimals` "
    "(0–8 JSON tam sayısı); hepsi zorunlu, başka alan yok. Dört sütun adı birbirinden farklıdır.\n\n"
    "- Bir satır bir üretim dağıtımıdır; aynı satırlar tekilleştirilmez.\n"
    "- Zaman hücresi tam `YYYY-MM-DD HH:MM` (tek boşluk, saniye ve saat dilimi yok); yıl 0001–9999, geçerli "
    "Gregoryen tarih, saat 00–23, dakika 00–59. Bütün zamanlar tek saat dilimindedir. Dakika farkı kesin tam "
    "sayıdır.\n"
    "- Dağıtım ve commit her satırda geçerli zamandır; commit > dağıtım geçersizdir (eşitlik 0 dakika). Durum hücresi "
    "iki etiketten birine birebir (harf duyarlı, kırpmasız) eşittir. Etiketler boş olmayan, yalnız boşluktan "
    "oluşmayan ve birbirinden farklı metinlerdir.\n"
    "- Başarısız dağıtımda geri gelme geçerli zamandır ve dağıtımdan önce olamaz (eşitlik 0 dakika); boş hücre "
    "geçersizdir. Başarılı dağıtımda geri gelme hücresi tam olarak `\"\"` olmalıdır.\n"
    "- Kurala uymayan tek bir hücre, dönem dışındaki satırda bile, bütün girdiyi INVALID_INPUT yapar.\n"
    "- Dönem iki ucu dahil kapalı aralıktır, `period_end` ≥ `period_start`, satır olmasa da doğrulanır; "
    "D = (period_end − period_start) + 1 gün. Dağıtım zamanının tarih kısmı dönem içindeyse satır sayılır; dönem dışı "
    "satır yok sayılır. Commit ve geri gelme zamanı dönem dışında olabilir.\n"
    "- Dönem içi N dağıtım, F başarısız: `deployment_frequency` = N / D; `lead_time_minutes` = N dağıtımın commit → "
    "dağıtım dakika farklarının ortancası; `change_failure_rate` = F / N; `time_to_restore_minutes` = F başarısız "
    "dağıtımın dağıtım → geri gelme dakika farklarının ortancası. Ortanca: tek sayıda ortadaki, çift sayıda iki "
    "ortadakinin kesin ortalaması.\n"
    "- Kesin kesir; `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa), her zaman tam `decimals` kesir "
    "basamağı (`decimals` 0 ise nokta yok); `-0` yazılmaz. F = 0 ise `time_to_restore_minutes` `\"\"`. N = 0 ise "
    "sıklık sıfır (`decimals` biçiminde), diğer üçü `\"\"`. Sonuç 32 tam basamağı aşarsa girdi geçersizdir.\n\n"
    "Çıkış: tek satır, sütunlar `deployment_frequency`, `lead_time_minutes`, `change_failure_rate`, "
    "`time_to_restore_minutes`; girdi sütunları taşınmaz, sabit adların girdi tablosunda bulunması sorun değildir. "
    "Sütun adları harf duyarlı birebir eşleşir; yalnız boşluk, sekme, U+000A ya da U+000D karakterlerinden oluşan "
    "ad geçersizdir; adı geçen sütunlar tabloda vardır; adı geçmeyen sütunların hücreleri denetlenmez; her satır "
    "başlık genişliğindedir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "deployed_at_column", "committed_at_column", "status_column", "restored_at_column",
                 "status_labels", "period_start", "period_end", "decimals"],
    "description": "Dağıtım tablosu, dört sütun adı, iki durum etiketi, kapalı dönem ve kesir basamağı.",
    "properties": {
        "table": TABLO, "deployed_at_column": SUTUN_ADI, "committed_at_column": SUTUN_ADI,
        "status_column": SUTUN_ADI, "restored_at_column": SUTUN_ADI,
        "status_labels": {"type": "object", "additionalProperties": False, "required": ["failed", "succeeded"],
                          "properties": {"failed": {"type": "string", "minLength": 1},
                                         "succeeded": {"type": "string", "minLength": 1}}},
        "period_start": {"type": "string", "pattern": "^[0-9]{4}-[0-9]{2}-[0-9]{2}$"},
        "period_end": {"type": "string", "pattern": "^[0-9]{4}-[0-9]{2}-[0-9]{2}$"},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["all-succeeded", "mixed-outcomes", "out-of-period-rows"]
SINIRLAR = ["calendar-dates", "column-names", "decimals-range", "no-rows", "period-edges", "period-order",
            "status-labels", "time-fields", "time-order"]
UCLAR = ["cross-day-minutes", "duplicate-rows", "exact-names", "fixed-names-in-input", "half-up-tie",
         "median-unsorted", "unchecked-columns"]
KAPSAM = {
    "mixed-outcomes": "Başarılı ve başarısız dağıtımlar birlikte: sözleşme Örnek 1 (tek sayıda ortanca), Örnek 2 "
                      "(çift sayıda ortanca, 0.25 → 0.3) ve başka etiketlerle, sütun adlarıyla altı dağıtım.",
    "all-succeeded": "F = 0 (sözleşme Örnek 3): hata oranı sıfır, geri dönüş süresi `\"\"`.",
    "out-of-period-rows": "Dönem dışı satırlar yok sayılır, commit zamanı dönem dışında olabilir (sözleşme Örnek 4).",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1 (satırsız tabloda da) ve metin `\"2\"` "
                      "INVALID_INPUT.",
    "no-rows": "Satırsız tablo (sözleşme Örnek 6) ve bütün satırları dönem dışı tablo: N = 0, sıklık sıfır, diğer "
               "üçü `\"\"`.",
    "period-edges": "Dönemin ilk günü 00:00 ve son günü 23:59 sayılır; bir önceki gün 23:59 ve bir sonraki gün 00:00 "
                    "sayılmaz; 2024 artık yılında D = 366.",
    "period-order": "`period_end` = `period_start` geçerli (D = 1); ters dönem ve satırsız tabloda takvimde "
                    "olmayan `2026-02-30` INVALID_INPUT.",
    "time-order": "commit = dağıtım ve geri gelme = dağıtım 0 dakika geçerli; bir dakika ters sıra (dönem dışı "
                  "satırda da) INVALID_INPUT.",
    "time-fields": "Saat 00:00 ve 23:59 geçerli; saat `24` ve dakika `60` INVALID_INPUT.",
    "calendar-dates": "Yıl 0001 ve 9999, 2000 ve 2024'te 29 Şubat geçerli; 2026'da 29 Şubat ve yıl 0000 "
                      "INVALID_INPUT.",
    "column-names": "Boşlukla başlayan ama boşluk dışı karakter içeren ad (`\" x\"`) geçerli; yalnız boşluktan "
                    "oluşan ad ve iki role aynı sütun INVALID_INPUT.",
    "status-labels": "Tek karakterli etiketler geçerli; yalnız boşluk etiket, birbirine eşit etiketler, etikete "
                     "birebir eşit olmayan durum hücresi, başarılı satırda dolu ve başarısız satırda boş geri gelme "
                     "INVALID_INPUT.",
    "half-up-tie": "Dört metrik `decimals` 0 ile tam yarıda: 0.5 → 1, 3.5 → 4, 5.5 → 6.",
    "median-unsorted": "Satırlar zaman sırasında değil; ortanca sıralanmış değerlerden.",
    "duplicate-rows": "Birebir aynı satırlar ayrı dağıtım sayılır; tekilleştirme sonucu değiştirirdi.",
    "unchecked-columns": "Adı geçmeyen sütunlarda boş, metin ve bozuk zaman hücreleri denetlenmez.",
    "fixed-names-in-input": "Girdi tablosunda `deployment_frequency` ve `lead_time_minutes` sütunları bulunur; "
                            "çıkış yine yalnız dört sabit sütundur.",
    "exact-names": "`Dagitim` ile `dagitim` ayrı sütunlar; istek `Dagitim`'i adlandırır, `dagitim` denetlenmez.",
    "cross-day-minutes": "Dakika farkı ay sonu, yıl sonu, 2024 artık günü ve 2000-02-29'dan 26 yıllık commit "
                         "üzerinden kesin hesaplanır.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "commit-after-deploy"
OGRETI = ("Dönem yalnız dağıtım zamanının tarihine bakar; commit ve geri gelme zamanı dönem dışında olabilir. "
          "Değişiklik süresi bütün dönem içi dağıtımların, geri dönüş süresi yalnız başarısız dağıtımların dakika "
          "farklarının ortancasıdır. Değerler kesin kesirle hesaplanır, sonda bir kez `half_up` yuvarlanır. Dönem "
          "dışındaki satır bile kurala uymazsa bütün girdi geçersizdir.")
KAYNAK = ("Metrik tanımları: DORA (DevOps Research and Assessment) programının kamuya açık dört anahtar metriği; "
          "Forsgren, Humble, Kim, Accelerate (2018) (atıf sözleşmeden, doğrulanmadı; metin ve kod kopyalanmadı). "
          "Beklenen sonuçlar beceri koşusundan önce elle hesaplandı (takvim günü sayımı, dakika farkı, ortanca, "
          "kesin bölme ve half_up); yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` ve `datetime` "
          "hesabıyla karşılaştırıldı (beceri kodu değil). Sözleşmenin dört başarılı örneği ve satırsız örneği "
          "aynen vektördür. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Dakika farkı = gün farkı × 1440 + saat/dakika farkı. Dönem içi N dağıtım, F başarısız;
D = (period_end − period_start) + 1. Sıklık N / D, süre ortancası N dağıtım üzerinden, hata oranı F / N, geri
dönüş ortancası F başarısız dağıtım üzerinden; kesin değer `decimals` basamağına `half_up` yuvarlanır ve tam o
kadar basamakla yazılır. Çıkış sütunları deployment_frequency, lead_time_minutes, change_failure_rate,
time_to_restore_minutes. Aksi yazılmadıkça tablo sütunları kod, dagitim, commit, durum, geri_gelme ve etiketler
basarisiz / basarili.

Varsayımlar ve notlar:
- Sonuç `{"table": {...}}` biçimindedir (sözleşmenin Çıkış bölümü).
- `" x"` gibi boşlukla başlayan ama boşluk dışı karakter içeren sütun adı geçerlidir ("en az bir boşluk dışı
  karakter içeren metin").
- `decimals` için JSON `2.0` değeri sözleşmeye göre geçersizdir; ama vectors.json JCS ile yazıldığından `2.0`
  `2` olarak yazılır ve girdi geçerli hâle gelir. Bu yüzden bu durum için vektör yazılmadı; yalnız burada not
  edildi. Metin `"2"` için vektör var.
- "Sonuç 32 tam basamağı aşarsa" kuralı bu alanda oluşamaz (en büyük dakika farkı 10 basamaklıdır); vektör yok.
- Sözleşmenin sessiz kaldığı noktalar için vektör yazılmadı: etiketlerde "yalnız boşluk"un sekme ve satır sonunu
  kapsayıp kapsamadığı; dönem tarihlerinde yıl aralığı (`0000`); harfçe farklı (`Fail` / `fail`) etiketlerin
  "birbirinden farklı" sayılması.

## contract-example-1
Sözleşme Örnek 1 aynen. D = 7, decimals 2. Süreler 120, 1440, 30 → sıralı 30, 120, 1440 → 120 → `120.00`.
N 3, F 1: 3/7 = 0.428571… → `0.43`; 1/3 = 0.333… → `0.33`; DG-2 14:00 → 15:30 = 90 → `90.00`.

## contract-example-2
Sözleşme Örnek 2 aynen. D = 2, decimals 1. Süreler 60, 45, 90, 30 → sıralı 30, 45, 60, 90 → (45 + 60)/2 = 52.5.
4/2 = 2 → `2.0`; 1/4 = 0.25 → tam yarı → `0.3`; 16:00 → 16:20 = 20 → `20.0`.

## contract-example-3
Sözleşme Örnek 3 aynen. D = 1, decimals 2. 2026-11-13 09:00 → 2026-11-16 09:00 = 3 × 1440 = 4320; 12:20 → 13:00 =
40; ortanca (40 + 4320)/2 = 2180 → `2180.00`. 2/1 → `2.00`; 0/2 → `0.00`; F = 0 → `""`.

## contract-example-4
Sözleşme Örnek 4 aynen. D = 7, decimals 2. DG-31 (22 Kasım) ve DG-33 (30 Kasım) yok sayılır. DG-32: 2026-11-22
23:00 → 2026-11-23 00:10 = 70; 00:10 → 01:00 = 50. 1/7 = 0.1428… → `0.14`; `70.00`; 1/1 → `1.00`; `50.00`.

## custom-labels
Sütunlar id, deployed, committed, outcome, restored, note; etiketler FAIL / OK. Dönem 2026-12-01 – 2026-12-31,
D = 31, decimals 3. note denetlenmez.
A 2026-11-30 17:00 → 2026-12-01 09:00 = 960 (OK). B 11:15 → 12:00 = 45 (FAIL; 12:00 → 14:30 = 150).
C 2026-12-08 08:00 → 2026-12-10 08:00 = 2880 (OK). D 20:00 → 23:30 = 210 (FAIL; 2026-12-15 23:30 → 2026-12-16
00:15 = 45). E 17:10 → 18:00 = 50 (FAIL; 2026-12-31 18:00 → 2027-01-01 02:00 = 480, geri gelme dönem dışı).
F 2026-12-19 10:00 → 2026-12-20 10:00 = 1440 (OK).
N 6, F 3. 6/31 = 0.193548… → 4. basamak 5 → `0.194`. Süreler sıralı 45, 50, 210, 960, 1440, 2880 → (210 + 960)/2
= 585 → `585.000`. 3/6 → `0.500`. Geri dönüş sıralı 45, 150, 480 → `150.000`.

## decimals-range
Örnek 2 satırları, decimals 0: 2 → `2`; 52.5 → tam yarı → `53`; 0.25 → `0`; 20 → `20`. Nokta yazılmaz.
Örnek 1 satırları, decimals 8: 3/7 = 0.42857142|857… → `0.42857143`; `120.00000000`; 1/3 → `0.33333333`;
`90.00000000`.
decimals 9, metin `"2"` ve satırsız tabloda -1 → INVALID_INPUT.

## no-rows
Sözleşme Örnek 6 aynen: satır yok, decimals 2 → `0.00`, `""`, `""`, `""`.
Bütün satırlar dönem dışı (dönem 2026-11-02 – 2026-11-07; dağıtımlar 2026-11-01 23:59 ve 2026-11-08 00:00),
decimals 0 → N = 0 → `0`, `""`, `""`, `""`.

## period-edges
Dönem 2026-11-02 – 2026-11-07, D = 6, decimals 2. Sayılan: 2026-11-02 00:00 (commit 2026-11-01 23:00 → 60,
başarılı) ve 2026-11-07 23:59 (commit aynı an → 0; başarısız, geri gelme 2026-11-08 00:29 → 30). Sayılmayan:
2026-11-01 23:59 ve 2026-11-08 00:00. N 2, F 1: 2/6 = 0.333… → `0.33`; (0 + 60)/2 = 30 → `30.00`; 1/2 → `0.50`;
`30.00`.
Artık yıl: dönem 2024-01-01 – 2024-12-31, D = 366, decimals 4. 2024-02-28 23:00 → 2024-02-29 12:00 = 780 (başarılı);
2024-12-31 23:59 → aynı an = 0 (başarısız; 2025-01-01 00:00'a 1 dakika). 2/366 = 0.0054644… → `0.0055`;
(0 + 780)/2 = 390 → `390.0000`; `0.5000`; `1.0000`.

## period-order
Tek günlük dönem D = 1: Örnek 3 ve time-order vektörü. Ters dönem (2026-11-10 → 2026-11-09)
INVALID_INPUT. `period_end` `2026-02-30` (satırsız) INVALID_INPUT.

## time-order
Tek satır, başarısız; dağıtım, commit ve geri gelme 2026-11-02 10:00. D = 1, decimals 1. 1/1 → `1.0`; süre 0 →
`0.0`; hata oranı 1/1 → `1.0`; geri dönüş 0 → `0.0`.
commit dağıtımdan 1 dakika sonra, geri gelme dağıtımdan 1 dakika önce ve dönem dışı satırda commit 30 dakika
sonra → INVALID_INPUT.

## time-fields
00:00 ve 23:59 calendar-dates ve period-edges vektörlerinde geçerli. Commit `2026-11-02 24:00` ve geri gelme
`2026-11-03 15:60` → INVALID_INPUT.

## calendar-dates
Dönem 0001-01-01 – 9999-12-31, D = 3652059, decimals 8. 0001-01-01 00:00 → aynı an = 0 (başarılı).
9999-12-30 00:00 → 9999-12-31 23:59 = 1440 + 1439 = 2879 (başarısız; geri gelme aynı an = 0).
2/3652059 = 0.00000054|76… → `0.00000055`; (0 + 2879)/2 = 1439.5 → `1439.50000000`; `0.50000000`; `0.00000000`.
2000-02-29 ve 2024-02-29 cross-day-minutes ve period-edges vektörlerinde geçerli. Commit `2026-02-29 10:00` ve
`0000-12-31 23:00` → INVALID_INPUT.

## column-names
Sütunlar k, " x", c, s, r; etiketler F / S; dönem 2026-11-30, D = 1, decimals 2. Süreler 60, 15, 60; tek başarısız
11:00 → 11:05 = 5. 3/1 → `3.00`; sıralı 15, 60, 60 → `60.00`; 1/3 → `0.33`; `5.00`.
Yalnız boşluk (`" "`) durum sütunu adı ve iki role aynı sütun → INVALID_INPUT.

## status-labels
Tek karakterli etiketler column-names vektöründe geçerli. failed `" "`, iki etiket `basarili`, durum hücresi
`basarili ` (sonda boşluk), başarılı satırda dolu geri gelme (sözleşme Örnek 7) ve başarısız satırda boş geri
gelme → INVALID_INPUT.

## half-up-tie
Dönem 2026-11-01 – 2026-11-08, D = 8, decimals 0. Süreler 1, 2 (başarısız, 7), 5, 10 (başarısız, 4).
4/8 = 0.5 → `1`; sıralı 1, 2, 5, 10 → (2 + 5)/2 = 3.5 → `4`; 2/4 = 0.5 → `1`; (4 + 7)/2 = 5.5 → `6`.

## median-unsorted
Dönem 2026-11-10 – 2026-11-14, D = 5, decimals 2. Satır sırası M1 (14 Kasım), M2 (10), M3, M3 (12), M5, M5 (11).
Süreler 240, 15, 1440, 1440, 60, 60 → sıralı 15, 60, 60, 240, 1440, 1440 → (60 + 240)/2 = 150 → `150.00`.
N 6 (iki çift aynı satır ayrı sayılır), F 3 (M2, M5, M5): 6/5 = 1.2 → `1.20`; 3/6 → `0.50`; geri dönüş 120, 30, 30
→ sıralı 30, 30, 120 → `30.00`. Tekilleştirilseydi N 4: `0.80`, (60 + 240)/2 = 150, `0.50`, (30 + 120)/2 = 75.

## unchecked-columns
Sütunlar deployment_frequency, dagitim, commit, durum, geri_gelme, lead_time_minutes; birinci ve sonuncu sütun
adı geçmez, hücreleri `x`, `""`, `2026-13-45 99:99` denetlenmez. Dönem 2026-11-20 – 2026-11-21, D = 2,
decimals 1. Süreler 60, 20; başarısız 12:00 → 12:45 = 45. 2/2 → `1.0`; (20 + 60)/2 = 40 → `40.0`; `0.5`;
`45.0`. Çıkış yalnız dört sabit sütun.

## exact-names
Sütunlar Dagitim, dagitim, commit, durum, geri_gelme; istek `Dagitim`; `dagitim` hücreleri `yok`. Dönem 2026-11-25,
D = 1, decimals 2. 07:30 → 08:00 = 30 (başarılı); 2026-11-24 20:00 → 2026-11-25 20:00 = 1440 (başarısız;
20:00 → 21:15 = 75). 2/1 → `2.00`; (30 + 1440)/2 = 735 → `735.00`; `0.50`; `75.00`.

## cross-day-minutes
Dönem 2024-02-28 – 2026-03-01: 2024-02-28 → 2025-02-28 = 366, → 2026-02-28 = 365, → 2026-03-01 = 1 → 732 + 1 =
D = 733. decimals 4.
C0 2025-06-15 10:00 aynı an = 0. C1 2026-02-28 23:00 → 2026-03-01 01:00 = 120 (2026 artık değil). C2 2025-12-31
23:00 → 2026-01-01 02:00 = 180. C3 2000-02-29 12:00 → 2026-03-01 12:00: 2000-03-01 → 2026-03-01 = 26 × 365 + 6
artık gün (2004…2024) = 9496, + 1 = 9497 gün × 1440 = 13675680. C4 2024-02-27 23:00 → 2024-02-28 23:00 = 1440
(başarısız; 2024-02-28 23:00 → 2024-03-01 01:00 = 24 + 2 saat = 1560, 29 Şubat dahil). C5 2026-02-27 23:00 →
2026-02-28 23:00 = 1440 (başarısız; 2026-02-28 23:00 → 2026-03-01 01:00 = 120).
N 6, F 2. 6/733 = 0.0081855… → `0.0082`; süreler sıralı 0, 120, 180, 1440, 1440, 13675680 → (180 + 1440)/2 = 810
→ `810.0000`; 2/6 = 0.3333… → `0.3333`; (120 + 1560)/2 = 840 → `840.0000`.
"""

C5 = ["kod", "dagitim", "commit", "durum", "geri_gelme"]
CIKIS = ["deployment_frequency", "lead_time_minutes", "change_failure_rate", "time_to_restore_minutes"]
ET = {"failed": "basarisiz", "succeeded": "basarili"}
T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def D(satirlar, bas, son, ondalik, sutunlar=C5, etiket=ET, dep="dagitim", com="commit", dur="durum",
      geri="geri_gelme"):
    return {"table": T(sutunlar, satirlar), "deployed_at_column": dep, "committed_at_column": com,
            "status_column": dur, "restored_at_column": geri, "status_labels": etiket,
            "period_start": bas, "period_end": son, "decimals": ondalik}


def S(*degerler):
    return {"table": T(CIKIS, [list(degerler)])}


OK, NO = "basarili", "basarisiz"
ORN1 = [["DG-1", "2026-11-02 10:00", "2026-11-02 08:00", OK, ""],
        ["DG-2", "2026-11-03 14:00", "2026-11-02 14:00", NO, "2026-11-03 15:30"],
        ["DG-3", "2026-11-04 09:00", "2026-11-04 08:30", OK, ""]]
ORN2 = [["DG-11", "2026-11-09 12:00", "2026-11-09 11:00", OK, ""],
        ["DG-12", "2026-11-09 16:00", "2026-11-09 15:15", NO, "2026-11-09 16:20"],
        ["DG-13", "2026-11-10 10:00", "2026-11-10 08:30", OK, ""],
        ["DG-14", "2026-11-10 18:00", "2026-11-10 17:30", OK, ""]]
ORN3 = [["DG-21", "2026-11-16 09:00", "2026-11-13 09:00", OK, ""],
        ["DG-22", "2026-11-16 13:00", "2026-11-16 12:20", OK, ""]]
ORN4 = [["DG-31", "2026-11-22 23:40", "2026-11-22 22:00", OK, ""],
        ["DG-32", "2026-11-23 00:10", "2026-11-22 23:00", NO, "2026-11-23 01:00"],
        ["DG-33", "2026-11-30 08:00", "2026-11-30 07:00", OK, ""]]
P1 = ("2026-11-02", "2026-11-08")
ORN1_IN = lambda satirlar=ORN1, ondalik=2, **k: D(satirlar, *P1, ondalik, **k)  # noqa: E731
OZEL = [["A", "2026-12-01 09:00", "2026-11-30 17:00", "OK", "", "ilk"],
        ["B", "2026-12-05 12:00", "2026-12-05 11:15", "FAIL", "2026-12-05 14:30", ""],
        ["C", "2026-12-10 08:00", "2026-12-08 08:00", "OK", "", "x"],
        ["D", "2026-12-15 23:30", "2026-12-15 20:00", "FAIL", "2026-12-16 00:15", "gece"],
        ["E", "2026-12-31 18:00", "2026-12-31 17:10", "FAIL", "2027-01-01 02:00", "yil sonu"],
        ["F", "2026-12-20 10:00", "2026-12-19 10:00", "OK", "", "-"]]
DISARIDA = [["X1", "2026-11-01 23:59", "2026-11-01 23:00", OK, ""],
            ["X2", "2026-11-08 00:00", "2026-11-07 23:00", NO, "2026-11-08 00:10"]]
KENAR = [["K1", "2026-11-02 00:00", "2026-11-01 23:00", OK, ""],
         ["K2", "2026-11-07 23:59", "2026-11-07 23:59", NO, "2026-11-08 00:29"]] + DISARIDA
ARTIK = [["L1", "2024-02-29 12:00", "2024-02-28 23:00", OK, ""],
         ["L2", "2024-12-31 23:59", "2024-12-31 23:59", NO, "2025-01-01 00:00"]]
TAKVIM = [["Y1", "0001-01-01 00:00", "0001-01-01 00:00", OK, ""],
          ["Y2", "9999-12-31 23:59", "9999-12-30 00:00", NO, "9999-12-31 23:59"]]
KISA = [["1", "2026-11-30 10:00", "2026-11-30 09:00", "S", ""],
        ["2", "2026-11-30 11:00", "2026-11-30 10:45", "F", "2026-11-30 11:05"],
        ["3", "2026-11-30 12:00", "2026-11-30 11:00", "S", ""]]
YARI = [["H1", "2026-11-01 10:00", "2026-11-01 09:59", OK, ""],
        ["H2", "2026-11-03 10:00", "2026-11-03 09:58", NO, "2026-11-03 10:07"],
        ["H3", "2026-11-05 10:00", "2026-11-05 09:55", OK, ""],
        ["H4", "2026-11-08 10:00", "2026-11-08 09:50", NO, "2026-11-08 10:04"]]
M3 = ["M3", "2026-11-12 13:00", "2026-11-11 13:00", OK, ""]
M5 = ["M5", "2026-11-11 08:00", "2026-11-11 07:00", NO, "2026-11-11 08:30"]
SIRASIZ = [["M1", "2026-11-14 16:00", "2026-11-14 12:00", OK, ""],
           ["M2", "2026-11-10 09:00", "2026-11-10 08:45", NO, "2026-11-10 11:00"], M3, list(M3), M5, list(M5)]
SABIT_ADLAR = ["deployment_frequency", "dagitim", "commit", "durum", "geri_gelme", "lead_time_minutes"]
DENETSIZ = [["x", "2026-11-20 10:00", "2026-11-20 09:00", OK, "", "2026-13-45 99:99"],
            ["", "2026-11-21 12:00", "2026-11-21 11:40", NO, "2026-11-21 12:45", ""]]
HARF = [["2026-11-25 08:00", "yok", "2026-11-25 07:30", OK, ""],
        ["2026-11-25 20:00", "yok", "2026-11-24 20:00", NO, "2026-11-25 21:15"]]
GUN = [["C0", "2025-06-15 10:00", "2025-06-15 10:00", OK, ""],
       ["C1", "2026-03-01 01:00", "2026-02-28 23:00", OK, ""],
       ["C2", "2026-01-01 02:00", "2025-12-31 23:00", OK, ""],
       ["C3", "2026-03-01 12:00", "2000-02-29 12:00", OK, ""],
       ["C4", "2024-02-28 23:00", "2024-02-27 23:00", NO, "2024-03-01 01:00"],
       ["C5", "2026-02-28 23:00", "2026-02-27 23:00", NO, "2026-03-01 01:00"]]
TEK = lambda dep, com, dur, geri: [["Z1", dep, com, dur, geri]]  # noqa: E731

VEKTORLER = [
    {"id": "contract-example-1", "case": "typical", "covers": ["mixed-outcomes"], "oracle": "contract-example-1",
     "input": ORN1_IN(), "expected": S("0.43", "120.00", "0.33", "90.00")},
    {"id": "contract-example-2", "case": "typical", "covers": ["mixed-outcomes"], "oracle": "contract-example-2",
     "input": D(ORN2, "2026-11-09", "2026-11-10", 1), "expected": S("2.0", "52.5", "0.3", "20.0")},
    {"id": "contract-example-3", "case": "typical", "covers": ["all-succeeded", "period-order"],
     "oracle": "contract-example-3",
     "input": D(ORN3, "2026-11-16", "2026-11-16", 2), "expected": S("2.00", "2180.00", "0.00", "")},
    {"id": "contract-example-4", "case": "typical", "covers": ["out-of-period-rows"], "oracle": "contract-example-4",
     "input": D(ORN4, "2026-11-23", "2026-11-29", 2), "expected": S("0.14", "70.00", "1.00", "50.00")},
    {"id": "custom-labels", "case": "typical", "covers": ["mixed-outcomes", "unchecked-columns"],
     "oracle": "custom-labels",
     "input": D(OZEL, "2026-12-01", "2026-12-31", 3, ["id", "deployed", "committed", "outcome", "restored", "note"],
                {"failed": "FAIL", "succeeded": "OK"}, "deployed", "committed", "outcome", "restored"),
     "expected": S("0.194", "585.000", "0.500", "150.000")},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range",
     "input": D(ORN2, "2026-11-09", "2026-11-10", 0), "expected": S("2", "53", "0", "20")},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": ORN1_IN(ondalik=8), "expected": S("0.42857143", "120.00000000", "0.33333333", "90.00000000")},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": ORN1_IN(ondalik=9)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": ORN1_IN(ondalik="2")},
    {"id": "no-rows-decimals-negative", "case": "invalid", "covers": ["decimals-range", "no-rows"],
     "oracle": "sozlesme", "input": D([], "2026-11-16", "2026-11-16", -1)},
    {"id": "contract-example-6", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": D([], "2026-11-16", "2026-11-16", 2), "expected": S("0.00", "", "", "")},
    {"id": "all-out-of-period", "case": "boundary", "covers": ["decimals-range", "no-rows", "period-edges"],
     "oracle": "no-rows",
     "input": D(DISARIDA, "2026-11-02", "2026-11-07", 0), "expected": S("0", "", "", "")},
    {"id": "period-edges", "case": "boundary", "covers": ["period-edges", "time-fields", "time-order"],
     "oracle": "period-edges",
     "input": D(KENAR, "2026-11-02", "2026-11-07", 2), "expected": S("0.33", "30.00", "0.50", "30.00")},
    {"id": "period-leap-year", "case": "boundary", "covers": ["calendar-dates", "period-edges"],
     "oracle": "period-edges",
     "input": D(ARTIK, "2024-01-01", "2024-12-31", 4), "expected": S("0.0055", "390.0000", "0.5000", "1.0000")},
    {"id": "period-reversed", "case": "invalid", "covers": ["period-order"], "oracle": "sozlesme",
     "input": D(ORN2, "2026-11-10", "2026-11-09", 1)},
    {"id": "no-rows-period-invalid-date", "case": "invalid", "covers": ["calendar-dates", "no-rows", "period-order"],
     "oracle": "sozlesme", "input": D([], "2026-02-01", "2026-02-30", 2)},
    {"id": "time-order-equal", "case": "boundary", "covers": ["period-order", "time-order"], "oracle": "time-order",
     "input": D(TEK("2026-11-02 10:00", "2026-11-02 10:00", NO, "2026-11-02 10:00"), "2026-11-02", "2026-11-02", 1),
     "expected": S("1.0", "0.0", "1.0", "0.0")},
    {"id": "commit-after-deploy", "case": "invalid", "covers": ["time-order"], "oracle": "sozlesme",
     "input": ORN1_IN(TEK("2026-11-02 10:00", "2026-11-02 10:01", OK, ""))},
    {"id": "restore-before-deploy", "case": "invalid", "covers": ["time-order"], "oracle": "sozlesme",
     "input": ORN1_IN(ORN1 + TEK("2026-11-05 10:00", "2026-11-05 09:00", NO, "2026-11-05 09:59"))},
    {"id": "out-of-period-violation", "case": "invalid", "covers": ["out-of-period-rows", "time-order"],
     "oracle": "sozlesme",
     "input": ORN1_IN(ORN1 + TEK("2026-10-30 10:00", "2026-10-30 10:30", OK, ""))},
    {"id": "hour-24", "case": "invalid", "covers": ["time-fields"], "oracle": "sozlesme",
     "input": ORN1_IN(ORN1 + TEK("2026-11-03 10:00", "2026-11-02 24:00", OK, ""))},
    {"id": "minute-60", "case": "invalid", "covers": ["time-fields"], "oracle": "sozlesme",
     "input": ORN1_IN(ORN1 + TEK("2026-11-03 15:00", "2026-11-03 14:00", NO, "2026-11-03 15:60"))},
    {"id": "calendar-range", "case": "boundary", "covers": ["calendar-dates", "time-fields", "time-order"],
     "oracle": "calendar-dates",
     "input": D(TAKVIM, "0001-01-01", "9999-12-31", 8),
     "expected": S("0.00000055", "1439.50000000", "0.50000000", "0.00000000")},
    {"id": "feb-29-non-leap", "case": "invalid", "covers": ["calendar-dates"], "oracle": "sozlesme",
     "input": ORN1_IN(ORN1 + TEK("2026-11-02 10:00", "2026-02-29 10:00", OK, ""))},
    {"id": "year-0000", "case": "invalid", "covers": ["calendar-dates"], "oracle": "sozlesme",
     "input": D(TEK("0001-01-01 01:00", "0000-12-31 23:00", OK, ""), "0001-01-01", "0001-01-01", 2)},
    {"id": "short-names", "case": "boundary", "covers": ["column-names", "status-labels"], "oracle": "column-names",
     "input": D(KISA, "2026-11-30", "2026-11-30", 2, ["k", " x", "c", "s", "r"], {"failed": "F", "succeeded": "S"},
                " x", "c", "s", "r"),
     "expected": S("3.00", "60.00", "0.33", "5.00")},
    {"id": "whitespace-column-name", "case": "invalid", "covers": ["column-names"], "oracle": "sozlesme",
     "input": ORN1_IN(sutunlar=["kod", "dagitim", "commit", " ", "geri_gelme"], dur=" ")},
    {"id": "same-column-twice", "case": "invalid", "covers": ["column-names"], "oracle": "sozlesme",
     "input": ORN1_IN(TEK("2026-11-02 10:00", "2026-11-02 10:00", OK, ""), com="dagitim")},
    {"id": "whitespace-label", "case": "invalid", "covers": ["status-labels"], "oracle": "sozlesme",
     "input": ORN1_IN(TEK("2026-11-02 10:00", "2026-11-02 09:00", OK, ""), etiket={"failed": " ", "succeeded": OK})},
    {"id": "equal-labels", "case": "invalid", "covers": ["status-labels"], "oracle": "sozlesme",
     "input": ORN1_IN(TEK("2026-11-02 10:00", "2026-11-02 09:00", OK, ""), etiket={"failed": OK, "succeeded": OK})},
    {"id": "status-cell-mismatch", "case": "invalid", "covers": ["status-labels"], "oracle": "sozlesme",
     "input": ORN1_IN(ORN1 + TEK("2026-11-05 10:00", "2026-11-05 09:00", "basarili ", ""))},
    {"id": "succeeded-with-restore", "case": "invalid", "covers": ["status-labels"], "oracle": "sozlesme",
     "input": ORN1_IN(ORN1 + TEK("2026-11-05 10:00", "2026-11-05 09:00", OK, "2026-11-05 11:00"))},
    {"id": "failed-without-restore", "case": "invalid", "covers": ["status-labels"], "oracle": "sozlesme",
     "input": ORN1_IN(ORN1 + TEK("2026-11-05 10:00", "2026-11-05 09:00", NO, ""))},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["decimals-range", "half-up-tie"], "oracle": "half-up-tie",
     "input": D(YARI, "2026-11-01", "2026-11-08", 0), "expected": S("1", "4", "1", "6")},
    {"id": "median-unsorted", "case": "edge", "covers": ["duplicate-rows", "median-unsorted"],
     "oracle": "median-unsorted",
     "input": D(SIRASIZ, "2026-11-10", "2026-11-14", 2), "expected": S("1.20", "150.00", "0.50", "30.00")},
    {"id": "unchecked-columns", "case": "edge", "covers": ["fixed-names-in-input", "unchecked-columns"],
     "oracle": "unchecked-columns",
     "input": D(DENETSIZ, "2026-11-20", "2026-11-21", 1, SABIT_ADLAR), "expected": S("1.0", "40.0", "0.5", "45.0")},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "unchecked-columns"], "oracle": "exact-names",
     "input": D(HARF, "2026-11-25", "2026-11-25", 2, ["Dagitim", "dagitim", "commit", "durum", "geri_gelme"],
                dep="Dagitim"),
     "expected": S("2.00", "735.00", "0.50", "75.00")},
    {"id": "cross-day-minutes", "case": "edge", "covers": ["calendar-dates", "cross-day-minutes", "median-unsorted"],
     "oracle": "cross-day-minutes",
     "input": D(GUN, "2024-02-28", "2026-03-01", 4), "expected": S("0.0082", "810.0000", "0.3333", "840.0000")},
    # şema ve genel önkoşullar
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": ORN1_IN(ORN1 + [["DG-9", "2026-11-05 10:00", "2026-11-05 09:00", OK]])},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**ORN1_IN(), "team": "a"}},
]
