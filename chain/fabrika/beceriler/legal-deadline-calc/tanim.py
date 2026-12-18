from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "legal-deadline-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the last day of a procedural time limit per row from a service date, an amount and a unit "
            "(gun, hafta, ay, yil) with weekend, listed holiday and optional judicial recess rules, and append the "
            "last day and the extension in days. Use it for deadline lists of law offices.")
GOVDE = (
    "Her satırda başlangıç (tebliğ) tarihi, süre miktarı ve süre biriminden sürenin son gününü hesaplar; son günü "
    "`deadline_column`, ham son günden uzatılan gün sayısını `extension_column` adlı iki yeni sütun olarak bu sırayla "
    "tablonun en sonuna yazar. Diğer sütunlar ve hücreler değişmez. Kaynak: HMK m. 92–93 ve m. 102–104 "
    "(atıflar bellekten, doğrulanmadı). Hiçbir çıktı hukuki görüş ya da resmî süre tespiti değildir; her sonucu "
    "dosyadan sorumlu avukat denetlemelidir.\n\n"
    "Girdi: `table`, `start_column`, `amount_column`, `unit_column`, `holidays`, `judicial_recess`, "
    "`deadline_column`, `extension_column`; yedi alan da zorunludur, başka alan yoktur.\n\n"
    "- Sütun adları boş değildir ve en az bir boşluk dışı karakter içerir; kırpılmaz, eşleşme birebir ve harf "
    "duyarlıdır. `start_column`, `amount_column`, `unit_column` tabloda vardır ve birbirinden farklıdır; "
    "`deadline_column` ve `extension_column` tabloda yoktur ve birbirinden farklıdır.\n"
    "- Tarih metni: `^[0-9]{4}-[0-9]{2}-[0-9]{2}$` (ek karakter yok), proleptik Gregoryen takvimde var olan gün, "
    "aralık `0001-01-01`–`9999-12-31`.\n"
    "- Miktar: `^[1-9][0-9]*$`. Birim: tam olarak `gun`, `hafta`, `ay` ya da `yil`.\n"
    "- `holidays`: tarih metinleri dizisi, sırasız olabilir, `[]` geçerli; yinelenen tarih INVALID_INPUT. "
    "`judicial_recess`: JSON boolean, varsayılanı yok. Bunlar ve ad kuralları satır olmasa da doğrulanır.\n"
    "- Ham son gün H: başlangıç günü sayılmaz; `gun` S + n, `hafta` S + 7n gün; `ay` ve `yil` S'den bir kerede, "
    "hedef ayda aynı gün numarası, yoksa ayın son günü.\n"
    "- Adli tatil (yalnız `judicial_recess` `true`): H, kendi yılının 20 Temmuz–31 Ağustos aralığındaysa (iki uç "
    "dahil) D = aynı yılın 7 Eylül'ü; değilse D = H.\n"
    "- Tatil kaydırması: D cumartesi, pazar ya da `holidays` içinde olduğu sürece bir gün ileri alınır; T = D. "
    "Tek geçiş: kaydırma adli tatile düşse de adli tatil kuralı yeniden uygulanmaz.\n"
    "- Uzatma E = T − H gün; baştaki sıfırsız tam sayı metni. T `YYYY-MM-DD` yazılır.\n"
    "- Hesapta ulaşılan herhangi bir gün 9999-12-31'i aşarsa bütün girdi INVALID_INPUT olur.\n\n"
    "Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Adı geçmeyen sütunların "
    "hücreleri denetlenmez, aynen kopyalanır. Satırsız tablo: yalnız iki sütun adı eklenir.")
TARIH = "^[0-9]{4}-[0-9]{2}-[0-9]{2}$"
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "start_column", "amount_column", "unit_column", "holidays", "judicial_recess",
                 "deadline_column", "extension_column"],
    "description": "Süre tablosu, başlangıç, miktar ve birim sütunlarının adları, tatil tarihleri, adli tatil "
                   "kuralı ve iki sonuç sütununun adı.",
    "properties": {
        "table": TABLO, "start_column": SUTUN_ADI, "amount_column": SUTUN_ADI, "unit_column": SUTUN_ADI,
        "holidays": {"type": "array", "uniqueItems": True, "items": {"type": "string", "pattern": TARIH}},
        "judicial_recess": {"type": "boolean"},
        "deadline_column": SUTUN_ADI, "extension_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["recess-off", "recess-on", "unit-ay", "unit-gun", "unit-hafta", "unit-yil"]
SINIRLAR = ["amount-max", "amount-min", "date-max", "date-min", "no-rows", "recess-window"]
UCLAR = ["column-names-exact", "duplicate-rows", "holiday-chain", "holidays-unordered", "leap-day",
         "month-end-clamp", "one-shot-month", "order-recess-first", "proleptic-weekday", "recess-only-h",
         "sept7-shift", "single-pass", "start-day-irrelevant", "untouched-columns", "weekend-holiday-no-effect"]
KAPSAM = {
    "recess-off": "`judicial_recess` `false`: adli tatile düşen ham son gün yalnız hafta sonu ve tatil kuralıyla "
                  "kayar.",
    "recess-on": "`judicial_recess` `true`: 20 Temmuz–31 Ağustos'a düşen ham son gün 7 Eylül'e uzar.",
    "unit-gun": "Birim `gun`: H = S + n gün.",
    "unit-hafta": "Birim `hafta`: H = S + 7n gün.",
    "unit-ay": "Birim `ay`: hedef ayda aynı gün numarası, yoksa ayın son günü.",
    "unit-yil": "Birim `yil`: aynı ay ve gün, 29 Şubat artık olmayan yılda 28 Şubat.",
    "amount-min": "Miktar `1` her birimde geçerli; `0` INVALID_INPUT.",
    "amount-max": "0001-01-01'den 3652058 gün, 0001-01-31'den 119987 ay, 0001-12-31'den 9998 yıl tam 9999-12-31; "
                  "3652059 gün, 9999 yıl ve 21 haneli miktar INVALID_INPUT.",
    "date-min": "`0001-01-01` başlangıç olarak geçerli (pazartesi); `0000-12-31` INVALID_INPUT.",
    "date-max": "Son gün `9999-12-31` geçerli; H, ay hesabı ya da tatil kaydırması 9999-12-31'i aşarsa "
                "INVALID_INPUT; ulaşılmayan `9999-12-31` tatili sorun değil.",
    "no-rows": "Satırsız tablo: iki sütun adı eklenir; yinelenen tatil ve eksik `judicial_recess` yine "
               "INVALID_INPUT.",
    "recess-window": "Adli tatilde H için 19 Temmuz dışarıda, 20 Temmuz ve 31 Ağustos içeride, 1 Eylül dışarıda; "
                     "kural kapalıyken hiçbiri uzamaz.",
    "order-recess-first": "Önce adli tatil, sonra hafta sonu: 2024-08-31 cumartesi H 2024-09-09'a gider, "
                          "2024-09-02'ye değil.",
    "single-pass": "H 20 Temmuz'dan önce olup hafta sonu kaydırmasıyla 20 Temmuz'a düşen süre uzatılmaz.",
    "sept7-shift": "7 Eylül cumartesi ya da tatil listesindeyse izleyen ilk iş günü son gündür.",
    "recess-only-h": "Ölçüt yalnız H: adli tatilde başlayan ya da adli tatili kesen ama H'si dışarıda olan süre "
                     "uzamaz; adli tatilde başlayıp H'si de içeride olan uzar.",
    "holiday-chain": "Ardışık tatil ve hafta sonu günleri tek tek atlanır.",
    "holidays-unordered": "Tatil listesi sırasız verilir; sonuç değişmez.",
    "weekend-holiday-no-effect": "Hafta sonuna denk gelen tatil tarihi ek gün eklemez.",
    "start-day-irrelevant": "Başlangıç günü tatil ya da hafta sonu olsa da H değişmez.",
    "month-end-clamp": "Hedef ayda gün yoksa ayın son günü: 31 Mart + 1 ay 30 Nisan, 30 Ocak + 1 ay 28 Şubat.",
    "one-shot-month": "Ay hesabı S'den bir kerede: 31 Ocak + 2 ay 31 Mart, 31 Ekim + 2 ay 31 Aralık; yıl geçişi.",
    "leap-day": "29 Şubat + 4 yıl artık yılda 29 Şubat, 2100'de 28 Şubat; 28 Şubat + 1 yıl 28 Şubat kalır; "
                "`2100-02-29` INVALID_INPUT.",
    "proleptic-weekday": "Haftanın günü proleptik Gregoryen: 0001-01-01 pazartesi, 1582-10-04 pazartesi, "
                         "1600-02-29 salı.",
    "untouched-columns": "Adı geçmeyen sütunlar (yalnız boşluklu başlık, boş ya da geçersiz görünen hücre) "
                         "denetlenmez, aynen kopyalanır.",
    "duplicate-rows": "Aynı satır iki kez geçer; her biri ayrı hesaplanır, tekilleştirilmez.",
    "column-names-exact": "Adlar kırpılmaz ve harf duyarlıdır: ` teblig` sütunu baştaki boşlukla eşleşir; tabloda "
                          "`son_gun` varken `Son_gun` yeni sütun adı olarak geçerlidir.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "amount-zero"
OGRETI = ("Başlangıç günü sayılmaz: ham son gün H, gün ve haftada gün eklenerek, ay ve yılda S'den bir kerede "
          "karşılık gelen gün (yoksa ayın son günü) olarak bulunur. Adli tatil açıksa ve H 20 Temmuz–31 Ağustos "
          "içindeyse son gün 7 Eylül'e taşınır. Sonra gün cumartesi, pazar ya da listedeki tatil olduğu sürece bir "
          "gün ileri alınır; adli tatil kuralı ikinci kez uygulanmaz. Uzatma, son gün ile H arasındaki gün "
          "sayısıdır.")
KAYNAK = ("Kurallar: 6100 sayılı HMK m. 92–93 (sürelerin hesaplanması) ve m. 102–104 (adli tatil), sözleşmedeki "
          "biçimiyle; atıflar sözleşmede bellekten yazılmış, doğrulanmamıştır. Takvim proleptik Gregoryendir "
          "(4/100/400 artık yıl kuralı; 0001-01-01 pazartesi, 2000-01-01 cumartesi). Beklenen sonuçlar beceri "
          "koşusundan önce elle, ay uzunlukları ve yılbaşı haftagünü çapalarıyla hesaplandı; ayrıca yalnız "
          "aritmetik denetimi için CPython `datetime.date` ile ayrı bir hesapla karşılaştırıldı (beceri kodu "
          "değil). Tatil listeleri ve dosya kodları uydurmadır. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Haftagünü çapaları (proleptik Gregoryen): 0001-01-01 pazartesi; 2000-01-01 cumartesi;
2026-01-01 perşembe; 2027-01-01 cuma; 2028-01-01 cumartesi; 2029-01-01 pazartesi; 2030-01-01 salı;
2032-01-01 perşembe; 2100-01-01 cuma; 1600-01-01 cumartesi (400 yıl = 146097 gün, 7'ye tam bölünür).
Yılın k'ıncı günü: yılbaşı + (k − 1) mod 7. Ocak–Ağustos sonu birikimli gün (artık olmayan yıl): 31, 59, 90, 120,
151, 181, 212, 243. H ham son gün, D adli tatilden sonra, T son gün, E = T − H.

Sütunlar (aksi yazılmadıkça): dosya, teblig, sure, birim; `start_column` teblig, `amount_column` sure,
`unit_column` birim, `deadline_column` son_gun, `extension_column` uzatma_gun.

Varsayımlar (sözleşme açıkça söylemiyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}` (sözleşme örnekleriyle aynı).
- Sözleşmenin sessiz kaldığı noktalar için vektör yazılmadı (bkz. son bölüm).

## contract-example-1
Sözleşme Örnek 1; her satır ayrıca hesaplandı. Kural kapalı, tatiller 2026-04-10, 2026-03-21, 2026-03-23 (sırasız).
DS-11: 03-02 + 10 = 03-12 perşembe (k 71, 70 mod 7 = 0) → E 0. DS-12: 03-14 (k 73 → cumartesi) → 15 pazar → 16
pazartesi, E 2. DS-13: 03-21 cumartesi ve tatil → 22 pazar → 23 pazartesi ama tatil → 24 salı, E 3. DS-14: 03-31 +
10 = 04-10 cuma (k 100, 99 mod 7 = 1), tatil → 11 cmt → 12 paz → 13 pzt, E 3. DS-15: 31 Ocak + 1 ay → 2026-02-28
(k 59 → cumartesi) → 03-02 pazartesi, E 2. DS-16: 2028-01-31 + 1 ay → 2028-02-29 (2028 artık; k 60 → 59 mod 7 =
3 → salı), E 0. DS-17: 2028-02-29 + 1 yıl → 2029-02-28 (k 59 → çarşamba), E 0. DS-18: 03-02 + 14 = 03-16
pazartesi, E 0. DS-19: 07-27 + 10 = 08-06 perşembe (k 218), kural kapalı, E 0. DS-20: 2024-08-21 + 10 = 2024-08-31
cumartesi (2024-09-07 cumartesi çapasından 7 gün önce) → 09-01 pazar → 09-02 pazartesi, E 2.

## contract-example-2
Sözleşme Örnek 2; kural açık, tatil yok. DS-19: H 2026-08-06 içeride → D 2026-09-07 (k 250 → pazartesi), E 25 + 7 =
32. DS-20: H 2024-08-31 içeride → D 2024-09-07 cumartesi → 08 pazar → 09 pazartesi, E 9 (önce adli tatil).
DS-22: H 2026-07-20 (alt uç) → 09-07, E 11 + 31 + 7 = 49. DS-23: H 2026-07-18 cumartesi, dışarıda → 19 pazar → 20
pazartesi, E 2; adli tatil yeniden uygulanmaz. DS-24: H 2026-09-01 salı, E 0. DS-25: 2026-06-30 + 2 ay = 2026-08-30
pazar, içeride → 09-07 pazartesi, E 8. DS-11: 03-12, E 0.

## contract-example-3
Sözleşme Örnek 3; kural açık. DS-31: 9999-12-21 + 10 = 9999-12-31 cuma, E 0. DS-32: 9999-11-30 + 1 ay = 9999-12-30
perşembe, E 0. Aralık: 9999-12-31 cuma (sözleşme denetim değeri).

## contract-example-4
Sözleşme Örnek 4; satırsız tablo: altı sütun, rows [].

## mixed-recess-on
Kural açık; tatiller 2027-10-29, 2027-03-26, 2027-10-28 (sırasız).
A-1: 2027-01-15 + 2 hafta = 01-29 cuma (k 29, 28 mod 7 = 0), E 0. A-2: 2027-05-31 + 1 ay = 06-30 (haziran 30 gün;
k 181 → 180 mod 7 = 5 → çarşamba), E 0. A-3: 2027-07-01 + 1 ay = 08-01 (k 213 → pazar), içeride → 09-07 (k 250 →
salı), E 30 + 7 = 37. A-4: 2026-10-28 + 1 yıl = 2027-10-28 (k 301 → perşembe), tatil → 29 cuma tatil → 30 cmt → 31
paz → 11-01 pzt, E 4. A-5: 2027-03-11 + 15 = 03-26 (k 85 → cuma), tatil → 27 cmt → 28 paz → 29 pzt, E 3.

## amount-one
Kural açık; S = 2026-12-31 (perşembe). 1 gün → 2027-01-01 cuma, E 0. 1 hafta → 2027-01-07 perşembe, E 0. 1 ay →
2027-01-31 pazar → 02-01 pazartesi, E 1. 1 yıl → 2027-12-31 (k 365, 364 mod 7 = 0 → cuma), E 0.

## date-range-full
Kural kapalı. 0001-01-01 ile 9999-12-31 arası 3652058 gün (sıra numarası 3652059 − 1). F1: 0001-01-01 + 3652058 gün
= 9999-12-31 cuma, E 0. F2: 0001-01-31 + 119987 ay: 119987 = 12 × 9998 + 11 → yıl 1 + 9998 = 9999, ay 1 + 11 = 12,
gün 31 → 9999-12-31, E 0. F3: 0001-12-31 + 9998 yıl = 9999-12-31, E 0. F4: 0001-01-01 + 1 hafta = 0001-01-08
pazartesi, E 0. F5: 0001-01-01 + 521722 hafta = + 3652054 gün = 9999-12-27 (12-31 cumadan 4 gün önce → pazartesi),
E 0. Hemen dışı: 3652059 gün ve 9999 yıl → 10000 yılı → INVALID_INPUT (ayrı vektörler).

## max-holiday-unreached
Kural kapalı; tatil 9999-12-31. U1: 9999-12-20 + 10 = 9999-12-30 perşembe, tatil değil → E 0; 12-31'e ulaşılmaz.
U2: 9999-12-23 + 1 hafta = 9999-12-30, E 0.

## recess-window-on
Kural açık, tatil yok. R0: 2026-07-09 + 10 = 07-19 pazar (k 200 → 199 mod 7 = 3 → perşembe + 3) → 07-20 pazartesi;
H dışarıda olduğundan uzamaz, E 1. R1: 2027-07-09 + 10 = 07-19 pazartesi (k 200, cuma + 3), dışarıda, E 0. R2:
2027-07-10 + 10 = 07-20 salı, içeride → 09-07 salı, E 11 + 31 + 7 = 49. R3: 2027-08-21 + 10 = 08-31 salı (k 243),
içeride → 09-07, E 7. R4: 2027-08-22 + 10 = 09-01 çarşamba, dışarıda, E 0.

## recess-window-off
Aynı satırlar, kural kapalı: R0 → 2026-07-20, E 1 (hafta sonu); R1 07-19, R2 07-20, R3 08-31, R4 09-01, hepsi E 0.

## sept7-shift
Kural açık; tatiller 2027-09-07, 2030-09-09. P1: 2027-08-01 + 2 hafta = 08-15 pazar, içeride → 09-07 salı ama tatil →
09-08 çarşamba, E 16 + 8 = 24. P2: 2030-07-25 + 10 = 08-04, içeride → 2030-09-07 (k 250, 249 mod 7 = 4 → salı + 4 =
cumartesi) → 08 pazar → 09 pazartesi ama tatil → 10 salı, E 27 + 10 = 37.

## start-day-irrelevant
Kural kapalı; tatiller 2026-03-15 (pazar), 2026-03-21 (cumartesi). Q1: S 2026-03-21 cumartesi ve tatil; + 3 = 03-24
salı, E 0. Q2: 03-04 + 10 = 03-14 cumartesi → 15 pazar (tatil, ek etkisi yok) → 16 pazartesi, E 2. Q3: S 03-22
pazar + 1 hafta = 03-29 pazar → 03-30 pazartesi, E 1.

## month-end
Kural kapalı, tatil yok. M1: 2026-03-31 + 1 ay → 04-30 (k 120 → perşembe), E 0. M2: 2026-01-30 + 1 ay → 02-28
cumartesi → 03-02, E 2. M3: 2026-01-31 + 2 ay → 03-31 (k 90 → salı), E 0; ay ay ilerleme 03-28 verirdi. M4:
2026-10-31 + 2 ay → 12-31 (k 365 → perşembe), E 0; ay ay ilerleme 12-30 verirdi. M5: 2026-11-15 + 14 ay → 2028-01-15
cumartesi → 01-17 pazartesi, E 2. M6: 2027-01-29 + 1 ay → 2027-02-28 (k 59 → pazar) → 03-01 pazartesi, E 1.
M7: 2026-08-31 + 6 ay → 2027-02-28 pazar → 03-01, E 1.

## leap-day
Kural kapalı. L1: 2028-02-29 + 4 yıl → 2032-02-29 (k 60, 59 mod 7 = 3 → perşembe + 3 = pazar) → 03-01 pazartesi,
E 1. L2: 2096-02-29 + 4 yıl → 2100 artık değil → 2100-02-28 (k 59 → cuma + 2 = pazar) → 03-01 pazartesi, E 1.
L3: 2000-02-29 + 1 yıl → 2001-02-28 (2001-01-01 pazartesi; k 59 → çarşamba), E 0. L4: 2028-02-29 + 12 ay →
2029-02-28 çarşamba, E 0. L5: 2027-02-28 + 1 yıl → 2028-02-28 (29 değil; k 59 → cumartesi + 2 = pazartesi), E 0.
L6: 2028-02-29 + 2 gün → 2028-03-02 perşembe, E 0. `2100-02-29` başlangıcı INVALID_INPUT (ayrı vektör).

## proleptic
Kural kapalı. X1: 1582-10-04 (Jülyen 4 Ekim perşembe = Gregoryen 14 Ekim; 10 gün önce pazartesi) + 1 = 1582-10-05
salı, E 0. X2: 1582-10-05 + 4 = 10-09 cumartesi → 10 pazar → 11 pazartesi, E 2 (Gregoryen 5–14 Ekim atlanmaz).
X3: 0001-01-01 pazartesi + 5 = 0001-01-06 cumartesi → 08 pazartesi, E 2. X4: 1600-02-28 + 1 = 1600-02-29 (1600 artık;
k 60 → cumartesi + 3 = salı), E 0.

## recess-only-h
Kural açık. O1: S 2026-08-25 (içeride) + 10 = 09-04 cuma (k 247), dışarıda, E 0. O2: 2026-07-15 + 2 ay = 09-15
salı (k 258), adli tatili keser ama H dışarıda, E 0. O3: S 2026-07-20 + 1 yıl = 2027-07-20 salı, içeride →
2027-09-07, E 49. O4: 2026-06-01 + 3 ay = 09-01 salı, E 0.

## untouched-columns
Kural kapalı. Sütunlar dosya, " " (yalnız boşluk, istekte geçmiyor), teblig, sure, birim, not. Her satır
2026-03-02 + 10 gün = 03-12 perşembe, E 0; DS-41 iki kez geçer, iki çıktı satırı. Adı geçmeyen hücreler (boş,
"2026-02-30", "=1+1", "12,5") aynen kopyalanır.

## column-names-exact
Kural kapalı. Sütunlar Teblig, " teblig", SURE, sure, birim, son_gun; `start_column` " teblig", `deadline_column`
"Son_gun" (tabloda yok; `son_gun` ile harf farkı), `extension_column` "uzatma gün". Teblig ve SURE hücreleri
denetlenmez. 2026-03-04 + 10 = 03-14 cumartesi → 03-16 pazartesi, E 2.

## Geçersiz vektörler (sözleşme)
Sözleşme maddelerinden: aralık aşımı (9999-12-22 + 10 gün, 9999-12-01 + 1 ay, 9999-12-31 tatilken kaydırma,
0001-01-01 + 3652059 gün, 0001-12-31 + 9999 yıl), miktar `0`, `010`, 21 haneli 3·10^20, birim `gün`, `Gun`,
başlangıç `2100-02-29`, `0000-12-31`, sonda satır sonu, yinelenen tatil (satırsız), `judicial_recess` `"true"` ve
eksik (satırsız), harf farklı `start_column`, tabloda olan `deadline_column`, aynı iki sonuç adı, yalnız boşluk
`extension_column`, sayı hücre, fazladan `mode`. Tam sayı alanı olmadığından JSON 2.0 notu bu beceride geçmez.

## Sözleşmenin sessiz kaldığı noktalar (vektör yazılmadı)
- `holidays` öğe sayısının üst sınırı (yalnız 65536 bayt girdi sınırı geçerli).
- Hata öncelik sırası: aynı girdide birden çok kural ihlali olduğunda hangisinin önce denetlendiği (çıktı her
  durumda aynı INVALID_INPUT olduğundan sonucu değiştirmez).
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
S4 = ["dosya", "teblig", "sure", "birim"]
SO = S4 + ["son_gun", "uzatma_gun"]


def LD(satirlar, tatiller=(), adli=False, sutunlar=S4, **ek):
    girdi = {"table": T(sutunlar, satirlar), "start_column": "teblig", "amount_column": "sure",
             "unit_column": "birim", "holidays": list(tatiller), "judicial_recess": adli,
             "deadline_column": "son_gun", "extension_column": "uzatma_gun"}
    girdi.update(ek)
    return girdi


def SONUC(satirlar, sutunlar=SO):
    return {"table": T(sutunlar, satirlar)}


def EK(satirlar, sonuclar):
    return [r + s for r, s in zip(satirlar, sonuclar)]


TEK = [["DS-11", "2026-03-02", "10", "gun"]]


def BOZ(alan, deger, satirlar=TEK):
    """Tek satırda bir hücreyi bozar (alan: 1 teblig, 2 sure, 3 birim)."""
    r = list(satirlar[0])
    r[alan] = deger
    return [r]


E1 = [["DS-11", "2026-03-02", "10", "gun"], ["DS-12", "2026-03-04", "10", "gun"], ["DS-13", "2026-03-11", "10", "gun"],
      ["DS-14", "2026-03-31", "10", "gun"], ["DS-15", "2026-01-31", "1", "ay"], ["DS-16", "2028-01-31", "1", "ay"],
      ["DS-17", "2028-02-29", "1", "yil"], ["DS-18", "2026-03-02", "2", "hafta"], ["DS-19", "2026-07-27", "10", "gun"],
      ["DS-20", "2024-08-21", "10", "gun"]]
E2 = [["DS-19", "2026-07-27", "10", "gun"], ["DS-20", "2024-08-21", "10", "gun"], ["DS-22", "2026-07-10", "10", "gun"],
      ["DS-23", "2026-07-08", "10", "gun"], ["DS-24", "2026-08-22", "10", "gun"], ["DS-25", "2026-06-30", "2", "ay"],
      ["DS-11", "2026-03-02", "10", "gun"]]
E3 = [["DS-31", "9999-12-21", "10", "gun"], ["DS-32", "9999-11-30", "1", "ay"]]
MX = [["A-1", "2027-01-15", "2", "hafta"], ["A-2", "2027-05-31", "1", "ay"], ["A-3", "2027-07-01", "1", "ay"],
      ["A-4", "2026-10-28", "1", "yil"], ["A-5", "2027-03-11", "15", "gun"]]
B1 = [["B-1", "2026-12-31", "1", "gun"], ["B-2", "2026-12-31", "1", "hafta"], ["B-3", "2026-12-31", "1", "ay"],
      ["B-4", "2026-12-31", "1", "yil"]]
FR = [["F1", "0001-01-01", "3652058", "gun"], ["F2", "0001-01-31", "119987", "ay"], ["F3", "0001-12-31", "9998", "yil"],
      ["F4", "0001-01-01", "1", "hafta"], ["F5", "0001-01-01", "521722", "hafta"]]
UN = [["U1", "9999-12-20", "10", "gun"], ["U2", "9999-12-23", "1", "hafta"]]
RW = [["R0", "2026-07-09", "10", "gun"], ["R1", "2027-07-09", "10", "gun"], ["R2", "2027-07-10", "10", "gun"],
      ["R3", "2027-08-21", "10", "gun"], ["R4", "2027-08-22", "10", "gun"]]
P7 = [["P1", "2027-08-01", "2", "hafta"], ["P2", "2030-07-25", "10", "gun"]]
QS = [["Q1", "2026-03-21", "3", "gun"], ["Q2", "2026-03-04", "10", "gun"], ["Q3", "2026-03-22", "1", "hafta"]]
ME = [["M1", "2026-03-31", "1", "ay"], ["M2", "2026-01-30", "1", "ay"], ["M3", "2026-01-31", "2", "ay"],
      ["M4", "2026-10-31", "2", "ay"], ["M5", "2026-11-15", "14", "ay"], ["M6", "2027-01-29", "1", "ay"],
      ["M7", "2026-08-31", "6", "ay"]]
LP = [["L1", "2028-02-29", "4", "yil"], ["L2", "2096-02-29", "4", "yil"], ["L3", "2000-02-29", "1", "yil"],
      ["L4", "2028-02-29", "12", "ay"], ["L5", "2027-02-28", "1", "yil"], ["L6", "2028-02-29", "2", "gun"]]
PR = [["X1", "1582-10-04", "1", "gun"], ["X2", "1582-10-05", "4", "gun"], ["X3", "0001-01-01", "5", "gun"],
      ["X4", "1600-02-28", "1", "gun"]]
OH = [["O1", "2026-08-25", "10", "gun"], ["O2", "2026-07-15", "2", "ay"], ["O3", "2026-07-20", "1", "yil"],
      ["O4", "2026-06-01", "3", "ay"]]
SU = ["dosya", " ", "teblig", "sure", "birim", "not"]
UC = [["DS-41", "", "2026-03-02", "10", "gun", "ilk"], ["DS-41", "", "2026-03-02", "10", "gun", "ilk"],
      ["DS-42", "2026-02-30", "2026-03-02", "10", "gun", "=1+1"], ["DS-43", "  ", "2026-03-02", "10", "gun", "12,5"]]
CN = ["Teblig", " teblig", "SURE", "sure", "birim", "son_gun"]
CR = [["x", "2026-03-04", "abc", "10", "gun", "eski"]]

KISA = ["9999-12-31", "0"]
VEKTORLER = [
    # tipik
    {"id": "contract-example-1", "case": "typical", "oracle": "contract-example-1",
     "covers": ["holiday-chain", "holidays-unordered", "leap-day", "month-end-clamp", "recess-off", "unit-ay",
                "unit-gun", "unit-hafta", "unit-yil"],
     "input": LD(E1, ["2026-04-10", "2026-03-21", "2026-03-23"]),
     "expected": SONUC(EK(E1, [["2026-03-12", "0"], ["2026-03-16", "2"], ["2026-03-24", "3"], ["2026-04-13", "3"],
                               ["2026-03-02", "2"], ["2028-02-29", "0"], ["2029-02-28", "0"], ["2026-03-16", "0"],
                               ["2026-08-06", "0"], ["2024-09-02", "2"]]))},
    {"id": "contract-example-2", "case": "typical", "oracle": "contract-example-2",
     "covers": ["order-recess-first", "recess-on", "recess-window", "single-pass", "unit-ay", "unit-gun"],
     "input": LD(E2, [], True),
     "expected": SONUC(EK(E2, [["2026-09-07", "32"], ["2024-09-09", "9"], ["2026-09-07", "49"], ["2026-07-20", "2"],
                               ["2026-09-01", "0"], ["2026-09-07", "8"], ["2026-03-12", "0"]]))},
    {"id": "mixed-recess-on", "case": "typical", "oracle": "mixed-recess-on",
     "covers": ["holiday-chain", "holidays-unordered", "recess-on", "unit-ay", "unit-gun", "unit-hafta", "unit-yil"],
     "input": LD(MX, ["2027-10-29", "2027-03-26", "2027-10-28"], True),
     "expected": SONUC(EK(MX, [["2027-01-29", "0"], ["2027-06-30", "0"], ["2027-09-07", "37"], ["2027-11-01", "4"],
                               ["2027-03-29", "3"]]))},
    # sınırlar
    {"id": "contract-example-3", "case": "boundary", "oracle": "contract-example-3", "covers": ["date-max"],
     "input": LD(E3, [], True), "expected": SONUC(EK(E3, [KISA, ["9999-12-30", "0"]]))},
    {"id": "contract-example-4", "case": "boundary", "oracle": "contract-example-4", "covers": ["no-rows"],
     "input": LD([]), "expected": SONUC([])},
    {"id": "amount-one", "case": "boundary", "oracle": "amount-one",
     "covers": ["amount-min", "unit-ay", "unit-gun", "unit-hafta", "unit-yil"],
     "input": LD(B1, [], True),
     "expected": SONUC(EK(B1, [["2027-01-01", "0"], ["2027-01-07", "0"], ["2027-02-01", "1"], ["2027-12-31", "0"]]))},
    {"id": "date-range-full", "case": "boundary", "oracle": "date-range-full",
     "covers": ["amount-max", "date-max", "date-min", "proleptic-weekday"],
     "input": LD(FR),
     "expected": SONUC(EK(FR, [KISA, KISA, KISA, ["0001-01-08", "0"], ["9999-12-27", "0"]]))},
    {"id": "max-holiday-unreached", "case": "boundary", "oracle": "max-holiday-unreached", "covers": ["date-max"],
     "input": LD(UN, ["9999-12-31"]), "expected": SONUC(EK(UN, [["9999-12-30", "0"], ["9999-12-30", "0"]]))},
    {"id": "recess-window-on", "case": "boundary", "oracle": "recess-window-on",
     "covers": ["recess-on", "recess-window", "single-pass"],
     "input": LD(RW, [], True),
     "expected": SONUC(EK(RW, [["2026-07-20", "1"], ["2027-07-19", "0"], ["2027-09-07", "49"], ["2027-09-07", "7"],
                               ["2027-09-01", "0"]]))},
    {"id": "recess-window-off", "case": "boundary", "oracle": "recess-window-off",
     "covers": ["recess-off", "recess-window"],
     "input": LD(RW, [], False),
     "expected": SONUC(EK(RW, [["2026-07-20", "1"], ["2027-07-19", "0"], ["2027-07-20", "0"], ["2027-08-31", "0"],
                               ["2027-09-01", "0"]]))},
    # uç durumlar
    {"id": "sept7-shift", "case": "edge", "oracle": "sept7-shift", "covers": ["holiday-chain", "sept7-shift"],
     "input": LD(P7, ["2027-09-07", "2030-09-09"], True),
     "expected": SONUC(EK(P7, [["2027-09-08", "24"], ["2030-09-10", "37"]]))},
    {"id": "start-day-irrelevant", "case": "edge", "oracle": "start-day-irrelevant",
     "covers": ["start-day-irrelevant", "weekend-holiday-no-effect"],
     "input": LD(QS, ["2026-03-15", "2026-03-21"]),
     "expected": SONUC(EK(QS, [["2026-03-24", "0"], ["2026-03-16", "2"], ["2026-03-30", "1"]]))},
    {"id": "month-end", "case": "edge", "oracle": "month-end", "covers": ["month-end-clamp", "one-shot-month"],
     "input": LD(ME),
     "expected": SONUC(EK(ME, [["2026-04-30", "0"], ["2026-03-02", "2"], ["2026-03-31", "0"], ["2026-12-31", "0"],
                               ["2028-01-17", "2"], ["2027-03-01", "1"], ["2027-03-01", "1"]]))},
    {"id": "leap-day", "case": "edge", "oracle": "leap-day", "covers": ["leap-day"],
     "input": LD(LP),
     "expected": SONUC(EK(LP, [["2032-03-01", "1"], ["2100-03-01", "1"], ["2001-02-28", "0"], ["2029-02-28", "0"],
                               ["2028-02-28", "0"], ["2028-03-02", "0"]]))},
    {"id": "proleptic", "case": "edge", "oracle": "proleptic", "covers": ["proleptic-weekday"],
     "input": LD(PR),
     "expected": SONUC(EK(PR, [["1582-10-05", "0"], ["1582-10-11", "2"], ["0001-01-08", "2"], ["1600-02-29", "0"]]))},
    {"id": "recess-only-h", "case": "edge", "oracle": "recess-only-h", "covers": ["recess-only-h"],
     "input": LD(OH, [], True),
     "expected": SONUC(EK(OH, [["2026-09-04", "0"], ["2026-09-15", "0"], ["2027-09-07", "49"], ["2026-09-01", "0"]]))},
    {"id": "untouched-columns", "case": "edge", "oracle": "untouched-columns",
     "covers": ["duplicate-rows", "untouched-columns"],
     "input": LD(UC, sutunlar=SU),
     "expected": SONUC(EK(UC, [["2026-03-12", "0"]] * 4), SU + ["son_gun", "uzatma_gun"])},
    {"id": "column-names-exact", "case": "edge", "oracle": "column-names-exact", "covers": ["column-names-exact"],
     "input": LD(CR, sutunlar=CN, start_column=" teblig", deadline_column="Son_gun", extension_column="uzatma gün"),
     "expected": SONUC(EK(CR, [["2026-03-16", "2"]]), CN + ["Son_gun", "uzatma gün"])},
    # geçersiz: aralık
    {"id": "over-max-day", "case": "invalid", "covers": ["date-max"], "oracle": "sozlesme",
     "input": LD([["DS-31", "9999-12-22", "10", "gun"], E3[1]], [], True)},
    {"id": "over-max-month", "case": "invalid", "covers": ["date-max"], "oracle": "sozlesme",
     "input": LD([E3[0], ["DS-32", "9999-12-01", "1", "ay"]], [], True)},
    {"id": "over-max-holiday", "case": "invalid", "covers": ["date-max"], "oracle": "sozlesme",
     "input": LD(E3, ["9999-12-31"], True)},
    {"id": "over-range-days", "case": "invalid", "covers": ["amount-max"], "oracle": "sozlesme",
     "input": LD([["F1", "0001-01-01", "3652059", "gun"]])},
    {"id": "over-range-years", "case": "invalid", "covers": ["amount-max"], "oracle": "sozlesme",
     "input": LD([["F3", "0001-12-31", "9999", "yil"]])},
    {"id": "amount-huge", "case": "invalid", "covers": ["amount-max"], "oracle": "sozlesme",
     "input": LD(BOZ(2, "300000000000000000000"))},
    # geçersiz: hücreler
    {"id": "amount-zero", "case": "invalid", "covers": ["amount-min"], "oracle": "sozlesme", "input": LD(BOZ(2, "0"))},
    {"id": "amount-leading-zero", "case": "invalid", "oracle": "sozlesme", "input": LD(BOZ(2, "010"))},
    {"id": "unit-turkish", "case": "invalid", "oracle": "sozlesme", "input": LD(BOZ(3, "gün"))},
    {"id": "unit-case", "case": "invalid", "oracle": "sozlesme", "input": LD(BOZ(3, "Gun"))},
    {"id": "start-feb29-century", "case": "invalid", "covers": ["leap-day"], "oracle": "sozlesme",
     "input": LD(BOZ(1, "2100-02-29"))},
    {"id": "start-year-zero", "case": "invalid", "covers": ["date-min"], "oracle": "sozlesme",
     "input": LD(BOZ(1, "0000-12-31"))},
    {"id": "start-trailing-newline", "case": "invalid", "oracle": "sozlesme", "input": LD(BOZ(1, "2026-03-02\n"))},
    {"id": "cell-number", "case": "invalid", "oracle": "sozlesme",
     "input": LD([["DS-11", "2026-03-02", 10, "gun"]])},
    # geçersiz: tatil ve adli tatil alanları
    {"id": "holidays-duplicate-no-rows", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": LD([], ["2026-03-21", "2026-03-21"])},
    {"id": "recess-string", "case": "invalid", "oracle": "sozlesme", "input": LD(TEK, [], "true")},
    {"id": "recess-missing-no-rows", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": {k: v for k, v in LD([]).items() if k != "judicial_recess"}},
    # geçersiz: adlar ve alanlar
    {"id": "start-column-case", "case": "invalid", "covers": ["column-names-exact"], "oracle": "sozlesme",
     "input": LD(TEK, start_column="Teblig")},
    {"id": "deadline-in-table", "case": "invalid", "oracle": "sozlesme", "input": LD(TEK, deadline_column="dosya")},
    {"id": "deadline-extension-same", "case": "invalid", "oracle": "sozlesme",
     "input": LD(TEK, extension_column="son_gun")},
    {"id": "extension-whitespace", "case": "invalid", "oracle": "sozlesme", "input": LD(TEK, extension_column="\t ")},
    {"id": "extra-field-mode", "case": "invalid", "oracle": "sozlesme", "input": LD(TEK, mode="hmk")},
]
