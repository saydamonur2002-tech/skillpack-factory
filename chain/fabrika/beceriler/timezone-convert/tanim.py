from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "timezone-convert"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Convert a local timestamp column from one named time zone to another with fixed daylight saving rules "
            "for eight zones and append the result, optionally with the target UTC offset, as new columns.")
GOVDE = (
    "Her satırdaki `time_column` yerel zaman damgasını (`YYYY-MM-DD HH:MM`) `source_zone` diliminden "
    "`target_zone` dilimine çevirir ve sonucu `output_column` adıyla, verilmişse hedefin UTC ofsetini "
    "`offset_column` adıyla tablonun sonuna ekler. Diğer sütunlar ve satır sırası değişmez.\n\n"
    "Girdi: `table`, `time_column`, `source_zone`, `target_zone`, `ambiguous` (`earlier` ya da `later`), "
    "`output_column` zorunlu; `offset_column` isteğe bağlı (verilmezse alan hiç yazılmaz, `null` geçersiz); başka "
    "alan yoktur.\n\n"
    "- Dilimler (harf duyarlı, birebir): `UTC`, `Europe/Istanbul`, `Europe/London`, `Europe/Berlin`, "
    "`Europe/Paris`, `America/New_York`, `Asia/Tokyo`, `Asia/Dubai`; takma adlar ve başka adlar geçersiz.\n"
    "- Sabit kurallar (dakika, doğu artı): UTC 0; İstanbul +180; Tokyo +540; Dubai +240 (yaz saati yok). "
    "Londra 0/+60, Berlin ve Paris +60/+120: yaz saati mart ayının son pazarı 01:00 UTC'den ekim ayının son "
    "pazarı 01:00 UTC'ye. New York −300/−240: mart ayının ikinci pazarı 07:00 UTC'den kasım ayının ilk pazarı "
    "06:00 UTC'ye. Aralık [başlangıç, bitiş): başlangıç anı yaz saati, bitiş anı standart.\n"
    "- Kaynak tarafta her olası ofset o için u = L − o adayı, yalnız o anda ofseti gerçekten o olan aday tutulur. "
    "Aday yoksa (ileri geçişte var olmayan saat) bütün girdi geçersizdir; iki aday varsa (geri geçişte iki kez "
    "yaşanan saat) `earlier` küçük u'yu, `later` büyük u'yu seçer. Hedef yerel zaman u + off(hedef, u).\n"
    "- Zaman hücresi tam olarak `^[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}$`; gün takvimde var, saat ≤ 23, "
    "dakika ≤ 59; saniye, `T`, ofset eki, boşluk geçersiz. Girdinin ve sonucun yılı 2017–2099.\n"
    "- Ofset sütunu `+HH:MM` / `-HH:MM`, sıfır `+00:00`.\n\n"
    "Önkoşullar: `time_column` tabloda var; `output_column` ve `offset_column` tabloda yok ve birbirinden farklı. "
    "Dilim adları ve `ambiguous` satır olmasa da doğrulanır. Adı geçmeyen sütunlar denetlenmez, aynen taşınır. "
    "Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız yeni "
    "sütun adları eklenir.\n\n"
    "Bu becerinin çıktısı resmî uçuş saati, bilet ya da seyahat belgesi değildir; gerçek saatler taşıyıcının ve "
    "havalimanının resmî duyurusundan doğrulanmalıdır.")
_DILIM = {"enum": ["UTC", "Europe/Istanbul", "Europe/London", "Europe/Berlin", "Europe/Paris", "America/New_York",
                   "Asia/Tokyo", "Asia/Dubai"]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "time_column", "source_zone", "target_zone", "ambiguous", "output_column"],
    "description": "Tablo, zaman sütunu, kaynak ve hedef dilim adı, belirsiz saat kuralı, sonuç sütun adı ve "
                   "isteğe bağlı ofset sütun adı.",
    "properties": {
        "table": TABLO, "time_column": SUTUN_ADI, "source_zone": _DILIM, "target_zone": _DILIM,
        "ambiguous": {"enum": ["earlier", "later"]}, "output_column": SUTUN_ADI, "offset_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["dst-source-zone", "dst-target-zone", "fixed-offset-zones", "without-offset-column"]
SINIRLAR = ["ambiguous-fold", "eu-dst-end", "eu-dst-start", "gap", "no-rows", "time-format", "us-dst-end",
            "us-dst-start", "year-range"]
UCLAR = ["ambiguous-without-dst", "date-rollover", "duplicate-rows", "exact-names", "intermediate-utc-year",
         "leap-day", "month-edge-sundays", "same-zone", "untouched-columns", "zone-names"]
KAPSAM = {
    "fixed-offset-zones": "Yaz saati olmayan dilimler arasında (İstanbul → Tokyo, Dubai → İstanbul) sabit fark; "
                          "AB geçiş gecesi İstanbul'u etkilemez (sözleşme Örnek 1).",
    "dst-target-zone": "UTC → New York: kışın −05:00, yazın −04:00 hedef ofseti.",
    "dst-source-zone": "Londra → İstanbul: kaynakta yaz ve kış adayları, tek aday seçimi.",
    "without-offset-column": "`offset_column` verilmez: yalnız sonuç sütunu eklenir.",
    "eu-dst-start": "AB başlangıcı mart son pazarı 01:00 UTC: hedefte 1 dk önce +01:00, tam anında +02:00; "
                    "kaynakta boşluğun hemen önü ve arkası geçerli.",
    "eu-dst-end": "AB bitişi ekim son pazarı 01:00 UTC: bitiş anı standart saattir.",
    "us-dst-start": "ABD başlangıcı mart ikinci pazarı 07:00 UTC: 06:59 ve 07:00 UTC; kaynakta 01:59 ve 03:00.",
    "us-dst-end": "ABD bitişi kasım ilk pazarı 06:00 UTC: 05:59 UTC yaz, 06:00 UTC standart.",
    "gap": "İleri geçişte var olmayan yerel saat (Paris 02:00, New York 02:59) geçerli satırlarla birlikte bile "
           "bütün girdiyi INVALID_INPUT yapar; hemen önü ve arkası geçerli.",
    "ambiguous-fold": "Geri geçişte iki kez yaşanan saat: ilk ve son belirsiz dakika `earlier` ile küçük, `later` "
                      "ile büyük UTC anını seçer; hemen önü ve arkası tek adaylıdır.",
    "year-range": "Girdi 2017-01-01 00:00 ve 2099-12-31 geçerli, 2016 girdi INVALID_INPUT; sonuç 2017-01-01 00:00 "
                  "ve 2099-12-31 23:59 geçerli, bir dakika dışı (2016 ya da 2100 sonucu) INVALID_INPUT.",
    "time-format": "00:00 ve 23:59, yıl ve ay sonları geçerli; `24:00`, 29 şubat 2026, saniyeli, `T` ayraçlı ve "
                   "sonunda satır sonu olan hücre INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız yeni sütun adları; satırsızken bilinmeyen dilim ya da eksik `ambiguous` "
               "INVALID_INPUT.",
    "ambiguous-without-dst": "Kaynakta yaz saati yokken `ambiguous` sonucu etkilemez ama zorunludur.",
    "date-rollover": "Çevirme gün, ay ve yıl değiştirir (ileri ve geri).",
    "duplicate-rows": "Birebir aynı satırlar birleştirilmez, her biri ayrı çevrilir.",
    "exact-names": "Sütun adları harf duyarlı (`Saat` ile `saat` farklı); yalnız boşluk olan ad geçerli bir yeni "
                   "sütun adıdır.",
    "intermediate-utc-year": "Ara UTC anının yılı 2016 ya da 2100 olabilir; yıl denetimi yalnız yerel zamanlara "
                             "uygulanır.",
    "leap-day": "2028-02-29 geçerli girdi ve sonuç; 2026-02-29 INVALID_INPUT.",
    "month-edge-sundays": "Son pazarın 31'i (2027 ekim), ikinci pazarın 14'ü ve ilk pazarın 1'i ya da 7'si olduğu "
                          "yıllar; bir hafta önceki pazar geçiş değildir.",
    "same-zone": "Kaynak = hedef: metin aynen yazılır, ofset `ambiguous` ile seçilen anın ofsetidir.",
    "untouched-columns": "Adı geçmeyen sütunlardaki boş ya da tarih olmayan hücreler denetlenmez, aynen taşınır.",
    "zone-names": "Listede olmayan ad (`Asia/Seoul`) ve takma ad (`Asia/Istanbul`) INVALID_INPUT.",
}
ORNEK_GECERLI = "fixed-offset-zones"
ORNEK_GECERSIZ = "us-gap-last-minute"
OGRETI = ("Yerel saat önce tek bir UTC anına çözülür, sonra hedefe taşınır; bütün hesap tamsayı dakikadır. Kaynak "
          "tarafta her ofset için aday UTC anı denenir ve yalnız kendi ofsetiyle tutarlı aday kalır: hiç aday "
          "yoksa saat yoktur ve girdi geçersizdir, iki aday varsa istekteki `earlier`/`later` kuralı seçer. Geçiş "
          "anı yaz saati aralığına [başlangıç, bitiş) olarak dahildir.")
KAYNAK = ("Kurallar sözleşmedeki sabit tablodan: ABD Energy Policy Act §110 (15 U.S.C. §260a), AB 2000/84/EC "
          "Yönergesi, Birleşik Krallık'ın aynı tarihleri, Türkiye'nin kalıcı +03:00, Japonya ve BAE'nin sabit "
          "ofsetleri. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı: geçiş pazarları takvimden sayıldı, "
          "adaylar u = L − o ile elle denendi. Ayrıca yalnız aritmetik denetimi için saat dilimi içermeyen "
          "`datetime.date` ile pazar günleri ve dakika toplamları yeniden hesaplandı (beceri kodu değil, `zoneinfo` "
          "kullanılmadı). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Yöntem: yerel L için her ofset o'da u = L − o adayı; u'nun UTC yılına göre geçiş anları B, E
bulunur; [B, E) içindeyse ofset yaz saati, değilse standart; aday yalnız bu ofset o'ya eşitse tutulur. Hedef
yerel = u + off(hedef, u). Ofsetler dakika: UTC 0, İstanbul +180, Tokyo +540, Dubai +240, Londra 0/+60,
Berlin ve Paris +60/+120, New York −300/−240.

Geçiş pazarları (takvimden sayıldı):
- 2026: AB 29 mart ve 25 ekim (01:00 UTC); ABD 8 mart (07:00 UTC) ve 1 kasım (06:00 UTC). 1 mart ve 1 kasım
  2026 pazardır.
- 2027: AB 28 mart ve 31 ekim; ABD 14 mart ve 7 kasım (1 mart ve 1 kasım 2027 pazartesidir).
- 2100: ABD 14 mart (yalnız ara UTC anı için gerekir).

Varsayımlar (sözleşmeden okunan, açıkça yazılan ama vurgulanan):
- Sonuç `{"table": {...}}` biçimindedir; yeni sütunlar en sona, önce `output_column`, sonra `offset_column`.
- Sonda satır sonu (`\\n`) olan zaman hücresi "sonda boşluk" sayılır ve geçersizdir (desen ECMA anlamında tam
  eşleşme; Python `re` `$` satır sonundan önce de eşleşir, buna güvenilmez).
- Dilim adları için şemada `enum` kullanıldı; sözleşmenin sekiz adlık birebir listesiyle aynıdır.
- Yinelenen JSON anahtarı (`INVALID_JSON`) nesne vektörüyle yazılamaz; vektör yok.
- `offset_column` ile `time_column` çakışması ayrı sınanmadı: `offset_column` tabloda olamayacağı için zaten
  `time_column`'dan farklıdır.

## fixed-offset-zones
Sözleşme Örnek 1, İstanbul → Tokyo, fark +6 saat. UC-11 09:00 − 3 = 06:00 UTC, + 9 = 15:00. UC-12 22:30 − 3 =
19:30 UTC, + 9 = 28:30 → ertesi gün 2027-01-01 04:30. UC-13 02:30 − 3 = 2026-03-28 23:30 UTC, + 9 =
2026-03-29 08:30 (Avrupa'daki boşluk İstanbul'da yok). Ofset hep +09:00.

## dst-target-zone
UTC → New York, `earlier` (kaynakta etkisiz). S-1 2026-01-15 12:00: B = 8 mart 07:00'den önce → −300 → 07:00,
-05:00. S-2 2026-07-15 12:00: B ≤ u < E (1 kasım 06:00) → −240 → 08:00, -04:00. S-3 2026-12-31 03:00: E'den
sonra → −300 → 2026-12-30 22:00, -05:00.

## dst-source-zone
Londra → İstanbul, `later`. L-1 2026-08-10 14:20: o = +60 → u = 13:20 (yaz aralığında, ofset +60 ✓); o = 0 →
u = 14:20 (yaz, +60 ≠ 0 ✗) → İstanbul 16:20, +03:00. L-2 2026-02-10 14:20: o = +60 → u = 13:20 (standart, 0 ≠
60 ✗); o = 0 → u = 14:20 ✓ → 17:20. L-3 2026-11-30 23:30: o = 0 → u = 23:30 ✓ → 2026-12-01 02:30.

## without-offset-column
Paris → Tokyo, ofset sütunu yok, `earlier`. P-1 2026-06-01 18:00: o = +120 → u = 16:00 ✓ (o = +60 → 17:00,
yaz ✗) → Tokyo 16:00 + 9 = 2026-06-02 01:00. P-2 2026-12-01 18:00: o = +60 → u = 17:00 ✓ → 2026-12-02 02:00.
P-3 2026-04-15 07:45: o = +120 → u = 05:45 ✓ → 14:45. `not` sütunu (`ilk`, boş, `x y`) aynen.

## eu-target-transitions
Sözleşme Örnek 2, İstanbul → Berlin, `later`. 03:59 → 00:59 UTC (B'den 1 dk önce) → +60 → 01:59, +01:00.
04:00 → 01:00 UTC = B (dahil) → +120 → 03:00, +02:00. 25 ekim 03:59 → 00:59 UTC (E'den önce) → +120 → 02:59,
+02:00. 04:00 → 01:00 UTC = E (standart) → +60 → 02:00, +01:00. Kaynak İstanbul: `later` etkisiz.

## eu-source-transitions
Paris → İstanbul, ofset sütunu yok, `earlier`. P-1 2026-03-29 01:59: o = +60 → 00:59 UTC (B'den önce, +60 ✓);
o = +120 → 23:59 (önce, +60 ≠ 120 ✗) → 03:59. P-2 03:00: o = +60 → 02:00 (yaz, ✗); o = +120 → 01:00 = B ✓ →
04:00. P-3 2026-10-25 01:59: o = +120 → 2026-10-24 23:59 ✓; o = +60 → 00:59 (E'den önce, yaz ✗) → 02:59.
P-4 2026-10-25 03:00: o = +120 → 01:00 = E (standart ✗); o = +60 → 02:00 ✓ → 05:00. 01:59 ve 03:00 belirsiz
pencerenin (02:00–02:59) hemen dışında tek adaylıdır.

## eu-gap-first-minute
Paris → İstanbul, P-2 2026-03-29 02:00: o = +60 → 01:00 UTC = B (yaz, ✗); o = +120 → 00:00 (standart, ✗) →
aday yok → bütün girdi INVALID_INPUT (P-1 01:59 geçerli olsa da).

## us-gap-last-minute
New York → İstanbul, N-2 2026-03-08 02:59: o = −300 → 07:59 UTC (yaz ✗); o = −240 → 06:59 (standart ✗) → aday
yok → INVALID_INPUT; N-1 03:00 geçerli ama kısmi sonuç yok.

## london-2027
UTC → Londra, 2027 (son pazarlar 28 mart, 31 ekim). U-1 2027-03-28 00:59 → standart → 00:59, +00:00. U-2 01:00
= B → 02:00, +01:00. U-3 2027-10-31 00:59 → yaz → 01:59, +01:00. U-4 01:00 = E → 01:00, +00:00. U-5
2027-10-24 01:00 (ekimin dördüncü pazarı, son değil) → hâlâ yaz → 02:00, +01:00. U-6 2027-03-21 01:00 (son
değil) → standart → 01:00, +00:00.

## us-target-transitions
UTC → New York. 2026-03-08 06:59 → B'den önce → −300 → 01:59, -05:00. 07:00 = B → −240 → 03:00, -04:00.
2026-11-01 05:59 → E'den önce → −240 → 01:59, -04:00. 06:00 = E → −300 → 01:00, -05:00.

## us-source-start
Sözleşme Örnek 4 İstek A, New York → İstanbul. UC-31 01:59: o = −300 → 06:59 UTC ✓ → 09:59. UC-32 03:00:
o = −300 → 08:00 (yaz ✗); o = −240 → 07:00 = B ✓ → 10:00.

## us-2027
New York → UTC, `earlier`, ofset sütunu. N-1 2027-03-14 01:59: o = −300 → 06:59 (B = 14 mart 07:00'den önce ✓)
→ 06:59. N-2 03:00: o = −240 → 07:00 = B ✓ (o = −300 → 08:00 ✗) → 07:00. N-3 2027-03-07 02:30 (ilk pazar,
geçiş değil): o = −300 → 07:30 ✓; o = −240 → 06:30 (standart ✗) → 07:30. N-4 2027-11-07 01:30: o = −240 → 05:30
(E = 7 kasım 06:00'dan önce ✓); o = −300 → 06:30 (≥ E ✓) → iki aday, `earlier` → 05:30. N-5 2027-10-31 01:30:
o = −240 → 05:30 ✓; o = −300 → 06:30 (yaz ✗) → 05:30. Ofset hep +00:00.

## us-fold-earlier
New York → UTC, 2026-11-01, `earlier`. 00:59: o = −240 → 04:59 ✓; o = −300 → 05:59 (E'den önce, yaz ✗) → 04:59.
01:00: 05:00 ✓ ve 06:00 ✓ → küçük → 05:00. 01:59: 05:59 ✓ ve 06:59 ✓ → 05:59. 02:00: o = −240 → 06:00 (= E,
standart ✗); o = −300 → 07:00 ✓ → 07:00.

## us-fold-later
Aynı satırlar `later`: 00:59 → 04:59 (tek aday); 01:00 → 06:00; 01:59 → 06:59; 02:00 → 07:00.

## eu-fold-later
Sözleşme Örnek 5'in `later` hâli ve belirsiz pencerenin uçları, Londra → Berlin. UC-41 00:40: o = +60 → 23:40
(24 ekim) ✓; o = 0 → 00:40 (yaz ✗) → Berlin +120 → 01:40, +02:00. UC-44 01:00: o = +60 → 00:00 ✓, o = 0 →
01:00 = E ✓ → `later` 01:00 UTC → Berlin standart +60 → 02:00, +01:00. UC-42 01:30: 00:30 ✓ ve 01:30 ✓ → 01:30
→ 02:30, +01:00. UC-45 01:59: 00:59 ✓ ve 01:59 ✓ → 01:59 → 02:59, +01:00. UC-43 02:10: o = +60 → 01:10 (≥ E ✗);
o = 0 → 02:10 ✓ → 03:10, +01:00.

## year-input-edges
UTC → Tokyo. Y-1 2017-01-01 00:00 → 09:00, +09:00. Y-2 2099-12-31 14:59 → 23:59, +09:00 (sonuç üst sınırda).

## year-input-below
UTC → Tokyo, 2016-12-31 23:59: sonuç 2017-01-01 08:59 aralıkta ama girdi yılı 2016 → INVALID_INPUT.

## year-result-above
UTC → Tokyo, 2099-12-31 15:00 → 2100-01-01 00:00 → sonuç yılı 2100 → INVALID_INPUT.

## year-result-lower
İstanbul → UTC, 2017-01-01 03:00 → 2017-01-01 00:00, +00:00 (sonuç alt sınırda).

## year-result-below
İstanbul → UTC, 2017-01-01 02:59 → 2016-12-31 23:59 → INVALID_INPUT.

## time-format-edges
UTC → Dubai (+240). F-1 2026-01-01 00:00 → 04:00. F-2 2026-02-28 23:59 → 2026-03-01 03:59 (2026 artık yıl değil).
F-3 2028-02-29 21:00 → 2028-03-01 01:00. F-4 2028-02-28 20:00 → 2028-02-29 00:00. F-5 2026-12-31 23:59 →
2027-01-01 03:59. Ofset hep +04:00.

## no-rows
Sözleşme Örnek 7: columns [kod, yerel], rows [] → columns [kod, yerel, tokyo, tokyo_ofset], rows [].
Satırsızken `Asia/Seoul` hedef ve eksik `ambiguous` INVALID_INPUT.

## same-zone
Berlin → Berlin, `later`. B-1 2026-10-25 02:30: o = +120 → 00:30 ✓; o = +60 → 01:30 ✓ → `later` 01:30 UTC →
02:30, +01:00. B-2 2026-07-01 12:00 → 10:00 UTC → 12:00, +02:00. B-3 2026-01-12 08:00 → 08:00, +01:00. B-4
2026-10-25 02:00: 00:00 ✓ ve 01:00 ✓ → 01:00 UTC (= E, standart) → 02:00, +01:00.

## date-rollover
Sözleşme Örnek 6, Tokyo → New York, `later`. UC-61 2027-01-01 08:30 − 9 = 2026-12-31 23:30 UTC, standart −300 →
2026-12-31 18:30. UC-62 2026-07-01 07:30 − 9 = 2026-06-30 22:30 UTC, yaz −240 → 2026-06-30 18:30. `not` aynen.

## duplicate-rows
Dubai → İstanbul. 2026-06-12 10:00 − 4 = 06:00 UTC, + 3 = 09:00, +03:00; üç satır (ikisi birebir aynı) ayrı ayrı
aynı sonucu alır.

## exact-names
columns [Saat, saat]; `time_column` = `saat`; `Saat` sütunundaki `bozuk` ve boş hücre denetlenmez. İstanbul → UTC:
2026-07-14 09:00 → 06:00; 2026-07-14 00:30 → 2026-07-13 21:30. Yeni sütunlar `SAAT` ve ` ` (tek boşluk);
ofset +00:00.

## intermediate-2016
İstanbul → Tokyo, 2017-01-01 01:00: u = 2016-12-31 22:00 UTC (ara yıl 2016, denetlenmez) → Tokyo 2017-01-01
07:00, +09:00.

## intermediate-2100
New York → New York, `earlier`, 2099-12-31 23:59: o = −300 → 2100-01-01 04:59 UTC; 2100 yılı B = 14 mart 07:00
→ standart ✓; o = −240 → 03:59 (standart ✗) → tek aday → 2099-12-31 23:59, -05:00.

## Geçersiz vektörler
Zaman hücresi: `2026-02-29 10:00`, `2026-07-14 24:00`, `2026-07-14 09:00:00`, `2026-07-14T09:00`, sonunda satır
sonu. Dilim: `Asia/Istanbul` (takma ad). Adlar: `time_column` tabloda yok; `offset_column` = `output_column`;
`offset_column` `null`. Fazladan alan `mode`.

Not (vektörü yazılmadı): tam sayı alanı olmadığından JCS `2.0` → `2` sorunu bu becerinde doğmaz.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
KY = ["kod", "yerel"]


def B(satirlar, kaynak, hedef, kural, sonuc="out", ofset=None, sutunlar=KY, zaman="yerel"):
    istek = {"table": T(sutunlar, satirlar), "time_column": zaman, "source_zone": kaynak, "target_zone": hedef,
             "ambiguous": kural, "output_column": sonuc}
    if ofset is not None:
        istek["offset_column"] = ofset
    return istek


def EK(satirlar, *sutunlar):
    return [s + [k[i] for k in sutunlar] for i, s in enumerate(satirlar)]


def V(id_, case, covers, girdi, beklenen=None):
    v = {"id": id_, "case": case, "covers": covers, "oracle": "sozlesme" if case == "invalid" else id_,
         "input": girdi}
    if case != "invalid":
        v["expected"] = beklenen
    return v


def G(id_, covers, girdi):
    return V(id_, "invalid", covers, girdi)


IST_TOK = [["UC-11", "2026-07-14 09:00"], ["UC-12", "2026-12-31 22:30"], ["UC-13", "2026-03-29 02:30"]]
UTC_NY = [["S-1", "2026-01-15 12:00"], ["S-2", "2026-07-15 12:00"], ["S-3", "2026-12-31 03:00"]]
LON_IST = [["L-1", "2026-08-10 14:20"], ["L-2", "2026-02-10 14:20"], ["L-3", "2026-11-30 23:30"]]
PAR_TOK = [["P-1", "2026-06-01 18:00", "ilk"], ["P-2", "2026-12-01 18:00", ""], ["P-3", "2026-04-15 07:45", "x y"]]
IST_BER = [["UC-21", "2026-03-29 03:59"], ["UC-22", "2026-03-29 04:00"], ["UC-23", "2026-10-25 03:59"],
           ["UC-24", "2026-10-25 04:00"]]
PAR_IST = [["P-1", "2026-03-29 01:59"], ["P-2", "2026-03-29 03:00"], ["P-3", "2026-10-25 01:59"],
           ["P-4", "2026-10-25 03:00"]]
LON27 = [["U-1", "2027-03-28 00:59"], ["U-2", "2027-03-28 01:00"], ["U-3", "2027-10-31 00:59"],
         ["U-4", "2027-10-31 01:00"], ["U-5", "2027-10-24 01:00"], ["U-6", "2027-03-21 01:00"]]
UTC_NY_GECIS = [["G-1", "2026-03-08 06:59"], ["G-2", "2026-03-08 07:00"], ["G-3", "2026-11-01 05:59"],
                ["G-4", "2026-11-01 06:00"]]
NY_IST = [["UC-31", "2026-03-08 01:59"], ["UC-32", "2026-03-08 03:00"]]
NY27 = [["N-1", "2027-03-14 01:59"], ["N-2", "2027-03-14 03:00"], ["N-3", "2027-03-07 02:30"],
        ["N-4", "2027-11-07 01:30"], ["N-5", "2027-10-31 01:30"]]
NY_KAT = [["K-1", "2026-11-01 00:59"], ["K-2", "2026-11-01 01:00"], ["K-3", "2026-11-01 01:59"],
          ["K-4", "2026-11-01 02:00"]]
LON_BER = [["UC-41", "2026-10-25 00:40"], ["UC-44", "2026-10-25 01:00"], ["UC-42", "2026-10-25 01:30"],
           ["UC-45", "2026-10-25 01:59"], ["UC-43", "2026-10-25 02:10"]]
YIL = [["Y-1", "2017-01-01 00:00"], ["Y-2", "2099-12-31 14:59"]]
BICIM = [["F-1", "2026-01-01 00:00"], ["F-2", "2026-02-28 23:59"], ["F-3", "2028-02-29 21:00"],
         ["F-4", "2028-02-28 20:00"], ["F-5", "2026-12-31 23:59"]]
BER = [["B-1", "2026-10-25 02:30"], ["B-2", "2026-07-01 12:00"], ["B-3", "2026-01-12 08:00"],
       ["B-4", "2026-10-25 02:00"]]
TOK_NY = [["UC-61", "2027-01-01 08:30", ""], ["UC-62", "2026-07-01 07:30", "x"]]
TEKRAR = [["D", "2026-06-12 10:00"], ["D", "2026-06-12 10:00"], ["E", "2026-06-12 10:00"]]
ADLAR = [["bozuk", "2026-07-14 09:00"], ["", "2026-07-14 00:30"]]
F = lambda hucre: B([["F", hucre]], "UTC", "Asia/Dubai", "earlier", "out", "ofs")  # noqa: E731

VEKTORLER = [
    # bölümler
    V("fixed-offset-zones", "typical", ["ambiguous-without-dst", "date-rollover", "fixed-offset-zones"],
      B(IST_TOK, "Europe/Istanbul", "Asia/Tokyo", "earlier", "tokyo", "tokyo_ofset"),
      SONUC(KY + ["tokyo", "tokyo_ofset"],
            EK(IST_TOK, ["2026-07-14 15:00", "2027-01-01 04:30", "2026-03-29 08:30"], ["+09:00"] * 3))),
    V("dst-target-zone", "typical", ["date-rollover", "dst-target-zone"],
      B(UTC_NY, "UTC", "America/New_York", "earlier", "ny", "ny_ofset"),
      SONUC(KY + ["ny", "ny_ofset"],
            EK(UTC_NY, ["2026-01-15 07:00", "2026-07-15 08:00", "2026-12-30 22:00"], ["-05:00", "-04:00", "-05:00"]))),
    V("dst-source-zone", "typical", ["date-rollover", "dst-source-zone"],
      B(LON_IST, "Europe/London", "Europe/Istanbul", "later", "istanbul", "istanbul_ofset"),
      SONUC(KY + ["istanbul", "istanbul_ofset"],
            EK(LON_IST, ["2026-08-10 16:20", "2026-02-10 17:20", "2026-12-01 02:30"], ["+03:00"] * 3))),
    V("without-offset-column", "typical", ["date-rollover", "untouched-columns", "without-offset-column"],
      B(PAR_TOK, "Europe/Paris", "Asia/Tokyo", "earlier", "tokyo", sutunlar=["kod", "yerel", "not"]),
      SONUC(["kod", "yerel", "not", "tokyo"],
            EK(PAR_TOK, ["2026-06-02 01:00", "2026-12-02 02:00", "2026-04-15 14:45"]))),
    # sınırlar
    V("eu-target-transitions", "boundary", ["ambiguous-without-dst", "eu-dst-end", "eu-dst-start"],
      B(IST_BER, "Europe/Istanbul", "Europe/Berlin", "later", "berlin", "berlin_ofset"),
      SONUC(KY + ["berlin", "berlin_ofset"],
            EK(IST_BER, ["2026-03-29 01:59", "2026-03-29 03:00", "2026-10-25 02:59", "2026-10-25 02:00"],
               ["+01:00", "+02:00", "+02:00", "+01:00"]))),
    V("eu-source-transitions", "boundary", ["ambiguous-fold", "eu-dst-end", "eu-dst-start", "gap"],
      B(PAR_IST, "Europe/Paris", "Europe/Istanbul", "earlier", "istanbul"),
      SONUC(KY + ["istanbul"],
            EK(PAR_IST, ["2026-03-29 03:59", "2026-03-29 04:00", "2026-10-25 02:59", "2026-10-25 05:00"]))),
    G("eu-gap-first-minute", ["eu-dst-start", "gap"],
      B([["P-1", "2026-03-29 01:59"], ["P-2", "2026-03-29 02:00"]], "Europe/Paris", "Europe/Istanbul", "earlier",
        "istanbul")),
    G("us-gap-last-minute", ["gap", "us-dst-start"],
      B([["N-1", "2026-03-08 03:00"], ["N-2", "2026-03-08 02:59"]], "America/New_York", "Europe/Istanbul",
        "later", "istanbul")),
    V("london-2027", "boundary", ["eu-dst-end", "eu-dst-start", "month-edge-sundays"],
      B(LON27, "UTC", "Europe/London", "earlier", "londra", "londra_ofset"),
      SONUC(KY + ["londra", "londra_ofset"],
            EK(LON27, ["2027-03-28 00:59", "2027-03-28 02:00", "2027-10-31 01:59", "2027-10-31 01:00",
                       "2027-10-24 02:00", "2027-03-21 01:00"],
               ["+00:00", "+01:00", "+01:00", "+00:00", "+01:00", "+00:00"]))),
    V("us-target-transitions", "boundary", ["month-edge-sundays", "us-dst-end", "us-dst-start"],
      B(UTC_NY_GECIS, "UTC", "America/New_York", "later", "ny", "ny_ofset"),
      SONUC(KY + ["ny", "ny_ofset"],
            EK(UTC_NY_GECIS, ["2026-03-08 01:59", "2026-03-08 03:00", "2026-11-01 01:59", "2026-11-01 01:00"],
               ["-05:00", "-04:00", "-04:00", "-05:00"]))),
    V("us-source-start", "boundary", ["gap", "us-dst-start", "without-offset-column"],
      B(NY_IST, "America/New_York", "Europe/Istanbul", "earlier", "istanbul"),
      SONUC(KY + ["istanbul"], EK(NY_IST, ["2026-03-08 09:59", "2026-03-08 10:00"]))),
    V("us-2027", "boundary", ["ambiguous-fold", "month-edge-sundays", "us-dst-end", "us-dst-start"],
      B(NY27, "America/New_York", "UTC", "earlier", "utc", "utc_ofset"),
      SONUC(KY + ["utc", "utc_ofset"],
            EK(NY27, ["2027-03-14 06:59", "2027-03-14 07:00", "2027-03-07 07:30", "2027-11-07 05:30",
                      "2027-10-31 05:30"], ["+00:00"] * 5))),
    V("us-fold-earlier", "boundary", ["ambiguous-fold", "us-dst-end"],
      B(NY_KAT, "America/New_York", "UTC", "earlier", "utc", "utc_ofset"),
      SONUC(KY + ["utc", "utc_ofset"],
            EK(NY_KAT, ["2026-11-01 04:59", "2026-11-01 05:00", "2026-11-01 05:59", "2026-11-01 07:00"],
               ["+00:00"] * 4))),
    V("us-fold-later", "boundary", ["ambiguous-fold", "us-dst-end"],
      B(NY_KAT, "America/New_York", "UTC", "later", "utc", "utc_ofset"),
      SONUC(KY + ["utc", "utc_ofset"],
            EK(NY_KAT, ["2026-11-01 04:59", "2026-11-01 06:00", "2026-11-01 06:59", "2026-11-01 07:00"],
               ["+00:00"] * 4))),
    V("eu-fold-later", "boundary", ["ambiguous-fold", "eu-dst-end"],
      B(LON_BER, "Europe/London", "Europe/Berlin", "later", "berlin", "berlin_ofset"),
      SONUC(KY + ["berlin", "berlin_ofset"],
            EK(LON_BER, ["2026-10-25 01:40", "2026-10-25 02:00", "2026-10-25 02:30", "2026-10-25 02:59",
                         "2026-10-25 03:10"], ["+02:00", "+01:00", "+01:00", "+01:00", "+01:00"]))),
    V("year-input-edges", "boundary", ["year-range"],
      B(YIL, "UTC", "Asia/Tokyo", "earlier", "tokyo", "tokyo_ofset"),
      SONUC(KY + ["tokyo", "tokyo_ofset"], EK(YIL, ["2017-01-01 09:00", "2099-12-31 23:59"], ["+09:00"] * 2))),
    G("year-input-below", ["year-range"],
      B([["Y-0", "2016-12-31 23:59"]], "UTC", "Asia/Tokyo", "earlier", "tokyo", "tokyo_ofset")),
    G("year-result-above", ["year-range"],
      B([["Y-3", "2099-12-31 15:00"]], "UTC", "Asia/Tokyo", "earlier", "tokyo", "tokyo_ofset")),
    V("year-result-lower", "boundary", ["year-range"],
      B([["Y-4", "2017-01-01 03:00"]], "Europe/Istanbul", "UTC", "later", "utc", "utc_ofset"),
      SONUC(KY + ["utc", "utc_ofset"], [["Y-4", "2017-01-01 03:00", "2017-01-01 00:00", "+00:00"]])),
    G("year-result-below", ["year-range"],
      B([["Y-5", "2017-01-01 02:59"]], "Europe/Istanbul", "UTC", "later", "utc", "utc_ofset")),
    V("time-format-edges", "boundary", ["date-rollover", "leap-day", "time-format"],
      B(BICIM, "UTC", "Asia/Dubai", "later", "dubai", "dubai_ofset"),
      SONUC(KY + ["dubai", "dubai_ofset"],
            EK(BICIM, ["2026-01-01 04:00", "2026-03-01 03:59", "2028-03-01 01:00", "2028-02-29 00:00",
                       "2027-01-01 03:59"], ["+04:00"] * 5))),
    V("no-rows", "boundary", ["no-rows"],
      B([], "Europe/Istanbul", "Asia/Tokyo", "earlier", "tokyo", "tokyo_ofset"),
      SONUC(KY + ["tokyo", "tokyo_ofset"], [])),
    G("no-rows-unknown-zone", ["no-rows", "zone-names"],
      B([], "Europe/Istanbul", "Asia/Seoul", "earlier", "tokyo", "tokyo_ofset")),
    G("no-rows-missing-ambiguous", ["no-rows"],
      {k: v for k, v in B([], "Europe/Istanbul", "Asia/Tokyo", "earlier", "tokyo", "tokyo_ofset").items()
       if k != "ambiguous"}),
    # uçlar
    V("same-zone", "edge", ["ambiguous-fold", "same-zone"],
      B(BER, "Europe/Berlin", "Europe/Berlin", "later", "berlin", "berlin_ofset"),
      SONUC(KY + ["berlin", "berlin_ofset"],
            EK(BER, [r[1] for r in BER], ["+01:00", "+02:00", "+01:00", "+01:00"]))),
    V("date-rollover", "edge", ["date-rollover", "untouched-columns"],
      B(TOK_NY, "Asia/Tokyo", "America/New_York", "later", "new_york", sutunlar=["kod", "yerel", "not"]),
      SONUC(["kod", "yerel", "not", "new_york"], EK(TOK_NY, ["2026-12-31 18:30", "2026-06-30 18:30"]))),
    V("duplicate-rows", "edge", ["duplicate-rows"],
      B(TEKRAR, "Asia/Dubai", "Europe/Istanbul", "earlier", "istanbul", "istanbul_ofset"),
      SONUC(KY + ["istanbul", "istanbul_ofset"], EK(TEKRAR, ["2026-06-12 09:00"] * 3, ["+03:00"] * 3))),
    V("exact-names", "edge", ["date-rollover", "exact-names", "untouched-columns"],
      B(ADLAR, "Europe/Istanbul", "UTC", "earlier", "SAAT", " ", sutunlar=["Saat", "saat"], zaman="saat"),
      SONUC(["Saat", "saat", "SAAT", " "], EK(ADLAR, ["2026-07-14 06:00", "2026-07-13 21:30"], ["+00:00"] * 2))),
    V("intermediate-2016", "edge", ["intermediate-utc-year", "year-range"],
      B([["I-1", "2017-01-01 01:00"]], "Europe/Istanbul", "Asia/Tokyo", "later", "tokyo", "tokyo_ofset"),
      SONUC(KY + ["tokyo", "tokyo_ofset"], [["I-1", "2017-01-01 01:00", "2017-01-01 07:00", "+09:00"]])),
    V("intermediate-2100", "edge", ["intermediate-utc-year", "same-zone", "year-range"],
      B([["I-2", "2099-12-31 23:59"]], "America/New_York", "America/New_York", "earlier", "ny", "ny_ofset"),
      SONUC(KY + ["ny", "ny_ofset"], [["I-2", "2099-12-31 23:59", "2099-12-31 23:59", "-05:00"]])),
    # geçersiz: zaman hücresi
    G("feb-29-non-leap", ["leap-day", "time-format"], F("2026-02-29 10:00")),
    G("hour-24", ["time-format"], F("2026-07-14 24:00")),
    G("seconds", ["time-format"], F("2026-07-14 09:00:00")),
    G("t-separator", ["time-format"], F("2026-07-14T09:00")),
    G("trailing-newline", ["time-format"], F("2026-07-14 09:00\n")),
    # geçersiz: dilim, adlar, şema
    G("zone-alias", ["zone-names"], B([["Z", "2026-07-14 09:00"]], "Asia/Istanbul", "UTC", "earlier", "utc")),
    G("time-column-missing", [], B([["Z", "2026-07-14 09:00"]], "UTC", "Asia/Tokyo", "earlier", "tokyo",
                                    zaman="zaman")),
    G("offset-equals-output", [], B([["Z", "2026-07-14 09:00"]], "UTC", "Asia/Tokyo", "earlier", "tokyo",
                                     "tokyo")),
    G("offset-null", [], {**B([["Z", "2026-07-14 09:00"]], "UTC", "Asia/Tokyo", "earlier", "tokyo"),
                          "offset_column": None}),
    G("extra-field", [], {**B([["Z", "2026-07-14 09:00"]], "UTC", "Asia/Tokyo", "earlier", "tokyo"),
                          "mode": "auto"}),
]
