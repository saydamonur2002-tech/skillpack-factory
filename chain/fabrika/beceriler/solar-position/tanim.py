from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "solar-position"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Append the geometric solar elevation and azimuth for each row of the shared table from a UTC date-time, "
            "latitude and longitude with the NOAA Spencer-series formulas, in exact decimal arithmetic without "
            "refraction. Use it for sun angle reports.")
GOVDE = (
    "Her satırda UTC tarih-saat, enlem ve boylamdan güneşin yükseklik ve azimut açısını hesaplar ve `elevation`, "
    "`azimuth` sütunlarını (bu sırayla) tablonun sonuna ekler. Diğer sütunlar ve satır sırası değişmez. Kaynak: "
    "NOAA Global Monitoring Laboratory, \"General Solar Position Calculations\" (kesirli yıl, Spencer 1971 zaman "
    "denklemi ve sapma serileri, saat açısı). Atmosferik kırılma düzeltmesi yoktur: yazılan yükseklik geometrik "
    "yüksekliktir.\n\n"
    "Girdi: `table`, `datetime_column`, `latitude_column`, `longitude_column` (üçü birbirinden farklı) ve "
    "`decimals` (0–8 JSON tam sayısı, satır olmasa da doğrulanır); başka alan yoktur. Sütun adları birebir dizgi "
    "eşitliğiyle bulunur (harf duyarlı, kırpma yok; `\" \"` geçerli bir addır). Tabloda `elevation` ya da "
    "`azimuth` sütunu zaten varsa girdi geçersizdir (`Elevation` sorun değildir).\n\n"
    "- Tarih-saat hücresi tam olarak `YYYY-MM-DD HH:MM` ya da `YYYY-MM-DD HH:MM:SS`: tek boşluk; `T`, `Z`, saat "
    "dilimi eki, saniye kesri, baş/son boşluk yok. Yıl 0001–9999, proleptik Gregoryen takvimde geçerli gün "
    "(`2024-02-29`, `2000-02-29` geçerli; `2023-02-29`, `1900-02-29` geçersiz). Saat 00–23, dakika ve saniye "
    "00–59. Değer UTC'dir.\n"
    "- Enlem ve boylam ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, `-0` sıfırdır); −90 ≤ φ ≤ 90 (kuzey "
    "artı), −180 ≤ λ ≤ 180 (doğu artı), uçlar dahil. Adı geçen üç sütunda boş ya da yalnız boşluklu hücre "
    "geçersizdir; diğer sütunlar denetlenmez ve olduğu gibi aktarılır.\n"
    "- Hesap: `doy` yılın günü, `N` 366 ya da 365, `hr = HH + MM/60 + SS/3600`; `γ = (2π/N)(doy − 1 + (hr − "
    "12)/24)`; `eqtime = 229.18(0.000075 + 0.001868 cos γ − 0.032077 sin γ − 0.014615 cos 2γ − 0.040849 sin 2γ)` "
    "dakika; `δ = 0.006918 − 0.399912 cos γ + 0.070257 sin γ − 0.006758 cos 2γ + 0.000907 sin 2γ − 0.002697 "
    "cos 3γ + 0.00148 sin 3γ`; `tst = 60·HH + MM + SS/60 + eqtime + 4λ`; `ha = tst/4 − 180` derece (indirgeme "
    "yok). `s = sin φ sin δ + cos φ cos δ cos H`, `x = −sin H cos δ`, `y = sin δ cos φ − cos δ sin φ cos H`. "
    "Yükseklik `asin(s)` derece (ufkun altında eksi yazılır); azimut `atan2(x, y)` derece, kuzeyden saat yönünde, "
    "[0, 360).\n"
    "- Kesinlik: matematiksel değer v* `decimals` kesir basamağına `half_up` yuvarlanır; Decimal aritmetiği, "
    "mutlak hata < 1e-40, π en az 60 basamak; kayan nokta yok. Yazım: önce 30 kesir basamağına `half_even`, sonra "
    "`decimals` basamağına `half_up`. Yuvarlanmış azimut 360 ise `0` yazılır; `-0` yazılmaz; `decimals` 0 ise "
    "nokta yazılmaz.\n"
    "- Kutupta (φ = ±90) formüller olduğu gibi uygulanır: yükseklik ±δ, azimut kuzeyde `(ha + 180) mod 360`, "
    "güneyde `(−ha) mod 360`. Yüksekliğin 30 basamaklı ara değeri tam ±90 ise `azimuth` boş metin olur. Boylam "
    "±180 aynı sonucu verir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen üç sütun tabloda vardır. Kurala uymayan tek bir hücre "
    "ya da alan bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız iki sütun adı eklenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "datetime_column", "latitude_column", "longitude_column", "decimals"],
    "description": "Tablo, UTC tarih-saat, enlem ve boylam sütunlarının adları ve kesir basamağı.",
    "properties": {
        "table": TABLO, "datetime_column": SUTUN_ADI, "latitude_column": SUTUN_ADI, "longitude_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["afternoon-north", "night-below-horizon", "southern-hemisphere"]
SINIRLAR = ["calendar-leap-years", "coordinate-digits", "decimals-range", "latitude-range", "longitude-range",
            "no-rows", "time-of-day-range", "year-range"]
UCLAR = ["antimeridian", "azimuth-wraps-to-zero", "column-name-exactness", "decimal-forms", "near-zenith",
         "negative-zero", "polar-azimuth", "seconds-optional", "untouched-columns"]
KAPSAM = {
    "afternoon-north": "Ankara, 2025-06-21 10:00 UTC (sözleşme Örnek 1): güneş güneyin batısında, 73.383 / 188.149.",
    "night-below-horizon": "İstanbul gece yarısı UTC: yükseklik eksi yazılır (-59.650), kesilmez; aynı tabloda "
                           "kutup satırı (sözleşme Örnek 2).",
    "southern-hemisphere": "Sidney sabahı azimut doğu yarısında (76.91), öğleden sonra batı yarısında (311.99); "
                           "-23.5 enleminde öğle güneşi kuzeyde (355.27).",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9 ve -1 INVALID_INPUT; satırsız tabloda 9 da "
                      "INVALID_INPUT.",
    "latitude-range": "Enlem 90, -90, 89.99999999 ve -89.99999999 geçerli; 90.00000001 ve -90.00000001 "
                      "INVALID_INPUT.",
    "longitude-range": "Boylam 180, -180, 179.99999999, -179.99999999 geçerli; 180.00000001 INVALID_INPUT.",
    "coordinate-digits": "32 tam basamaklı (baştaki sıfırlarla) enlem ve 8 kesir basamaklı değerler geçerli; 9 "
                         "kesir basamağı INVALID_INPUT.",
    "year-range": "`0001-01-01 00:00` (γ eksi) ve `9999-12-31 23:59:59` geçerli; `0000-01-01 00:00` INVALID_INPUT.",
    "time-of-day-range": "`00:00` ve `23:59:59` geçerli; `24:00` ve `23:59:60` INVALID_INPUT.",
    "calendar-leap-years": "`2024-02-29`, `2000-02-29` geçerli (N = 366); `2024-12-31` doy 366; `2025-12-31` doy "
                           "365; `2023-02-29` ve `1900-02-29` INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `elevation`, `azimuth` adları eklenir; satırsızken `decimals` 9 yine "
               "INVALID_INPUT.",
    "near-zenith": "Başucuna 2e-6 derece yakın güneş: yükseklik `90.0000` yazılır ama ara değer tam 90 olmadığından "
                   "azimut boş değildir (76.0046).",
    "azimuth-wraps-to-zero": "Azimut 359.99970 → `0.000`; 0.0000084 → `0.000`; 359.99930 → `359.999`; "
                             "`decimals` 0'da 359.70 → `0`.",
    "negative-zero": "Yükseklik -0.00030 ve +0.000085 → `0.000` (`-0.000` değil); -0.00065 → `-0.001`.",
    "polar-azimuth": "Kuzey kutbunda A = (ha + 180) mod 360, güneyde A = (−ha) mod 360; yükseklik ±δ.",
    "antimeridian": "Boylam 180 ve -180 (ha farkı 360 derece) aynı yükseklik ve azimutu verir.",
    "seconds-optional": "`10:00` ile `10:00:00` ve `09:15` ile `09:15:00` aynı sonucu verir; yinelenen satırlar "
                        "bağımsız hesaplanır.",
    "decimal-forms": "`039.930`, `032.8600`, `-0`, `-0.0` sayısal değeriyle kullanılır; hücreler olduğu gibi kalır.",
    "column-name-exactness": "`Lat` ile `lat` ayrı sütunlardır; `\" \"` adlı sütun tarih-saat sütunu olarak "
                             "kullanılır; `Elevation` adlı mevcut sütun engel değildir.",
    "untouched-columns": "Adı geçmeyen sütunlardaki `999`, `abc`, boş ve yalnız boşluklu hücreler denetlenmez ve "
                         "değişmeden aktarılır.",
}
ORNEK_GECERLI = "afternoon-north"
ORNEK_GECERSIZ = "datetime-t-separator"
OGRETI = ("Güneşin konumu UTC zamandan kesirli yıl γ ile bulunur: Spencer serileri zaman denklemini ve sapmayı, "
          "boylam gerçek güneş zamanını, saat açısı ve enlem yükseklik ile azimutu verir. Hesap kayan noktasız, "
          "çok basamaklı ondalıkla yapılır ve yalnız sonda bir kez yuvarlanır. Ufkun altındaki güneş eksi "
          "yükseklikle yazılır; azimut kuzeyden saat yönünde ölçülür ve 360'a yuvarlanırsa 0 yazılır.")
KAYNAK = ("Formüller: NOAA Global Monitoring Laboratory, \"General Solar Position Calculations\" (kamu malı) ve "
          "Spencer, J. W. (1971), \"Fourier series representation of the position of the sun\", Search 2(5): 172; "
          "azimut sözleşmede atan2 biçimine bağlanmıştır. Beklenen değerler beceri koşusundan önce sözleşmedeki "
          "formüllerle elle hesaplandı; aritmetik denetimi için Decimal ile ayrı bir seri toplamı (Machin π, Taylor "
          "sin/cos/atan, 110 anlamlı basamak) kullanıldı ve sözleşmenin Örnek 1–2 ara değerleriyle 10 basamakta "
          "eşleştiği, ayrıca kayan noktalı bir kaba hesapla 2e-13 derece içinde uyuştuğu görüldü (beceri kodu "
          "değil). Her beklenen değerin yarım noktaya uzaklığı 1e-20'den büyüktür. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: sözleşmedeki adımlar sırasıyla (doy, N, hr → γ → eqtime, δ → tst, ha → s, x, y → e, A).
Ara değerler 10 kesir basamağına kısaltılmıştır; e ve A derecedir. Her beklenen değer, `decimals` basamağındaki
yarım noktalardan 1e-20'den uzaktır (sözleşmenin "test vektörleri yalnız bu iki türden girdi kullanır" koşulu).
Hesap Decimal ile 110 anlamlı basamakta yapıldı; Örnek 1 ve Örnek 2'nin sözleşmede verilen bütün ara değerleri
10 basamakta tuttu.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da sınanamıyor):
- Sonuç `{"table": {...}}` biçimindedir; `elevation` ve `azimuth` en sona bu sırayla eklenir.
- Başucu/ayakucu kuralı (ara değer tam ±90 → `azimuth` boş) geçerli girdilerle sınanamaz: 8 kesir basamaklı
  koordinatlar ve zaman denklemi yüksekliği 30 basamakta tam 90 yapamaz. Bu yüzden boş azimutlu vektör yok;
  yerine yüksekliği `90.0000` yazılan ama azimutu dolu olan near-zenith vektörü var.
- Tam yarım (half_up) durumları da aynı nedenle sınanamaz; vektör yok.
- Tarih-saat ve koordinat hücrelerinde ASCII dışı rakamlar (ör. Arapça-Hint ya da tam genişlik rakamlar) için
  sözleşme yalnız `YYYY`/`[0-9]` yazar; tarih-saat için açıkça söylemez. Vektör yok.
- `decimals` için `2.0` geçersizdir (sözleşme), ama vectors.json JCS ile yazıldığından `2.0` → `2` olur ve girdi
  geçerli hâle gelir; bu yüzden `2.0` vektörü yazılmadı. `"2"` (metin) vektörü var.
- Satırsız tabloda bilinmeyen sütun adı, sözleşmedeki "adı geçen üç sütun tabloda olmalıdır" kuralıyla geçersizdir.

## afternoon-north
Sözleşme Örnek 1. Ankara 2025-06-21 10:00, φ 39.93, λ 32.86, decimals 3.
doy 172, N 365, hr 10, γ 2.9421947637, eqtime −1.3099684980, δ 23.4514404858°, ha 2.5325078755,
e 73.3832192186 → 73.383, A 188.1491678295 → 188.149.

## night-below-horizon
Sözleşme Örnek 2, decimals 3.
Satır 1: 2025-12-21 00:00, 41.01, 28.98: doy 355, γ 6.0852219345, eqtime 2.4029019154, δ −23.4138864873°,
ha −150.4192745211, e −59.6501887468 → −59.650 (eksi yazılır), A 63.7067889753 → 63.707.
Satır 2: 2024-03-20 12:00:30, 90, 0: doy 80, N 366, γ 1.3562126255, eqtime −7.9243058040,
δ −0.1510525509°, ha −1.8560764510, e = δ → −0.151, A = ha + 180 = 178.1439235490 → 178.144.

## southern-hemisphere
decimals 2.
2025-03-10 22:00, −33.87, 151.21: doy 69, γ 1.1777386158, eqtime −10.8674343274, δ −4.2404557905°,
ha 298.4931414181 (indirgenmez; −61.5068585819 ile aynı), e 25.8632117575 → 25.86, A 76.9134021124 → 76.91
(sabah, doğu yarısı).
2025-03-11 04:00, −33.87, 151.21: doy 70, γ 1.1820421674, eqtime −10.8036994183, δ −4.1424371196°,
ha 28.5090751454, e 50.1723626560 → 50.17, A 311.9891059797 → 311.99 (öğleden sonra, batı yarısı).
2025-09-23 12:00, −23.5, 0: doy 266, γ 4.5617646751, eqtime 7.6419898532, δ 0.2487795453°,
ha 1.9104974633, e 66.1788002827 → 66.18, A 355.2652194354 → 355.27 (güneş kuzeyde).

## decimals-range
decimals 0: Ankara satırı e 73.3832… → `73`, A 188.149… → `188` (nokta yok).
2025-06-21 10:00, φ 10, λ 30.4035: ha 0.0760078755, e 76.5483637104 → `77`, A 359.7002476175 → 360 → `0`.
decimals 8: Ankara e 73.38321921857… → 73.38321922, A 188.14916782949… → 188.14916783;
2025-12-21 00:00, 41.01, 28.98: e −59.65018874681… → −59.65018875, A 63.70678897529… → 63.70678898.
decimals 9 ve −1 şema aralığı dışında → INVALID_INPUT.

## latitude-range
2025-06-21 10:00, λ 32.86, decimals 6 (γ, δ, ha Örnek 1 ile aynı: δ 23.4514404858°, ha 2.5325078755).
φ 90: e = δ = 23.4514404858 → 23.451440; A = ha + 180 = 182.5325078755 → 182.532508.
φ −90: e = −δ → −23.451440; A = (−ha) mod 360 = 357.4674921245 → 357.467492.
φ 89.99999999: e 23.4514404958 → 23.451440; A 182.5325078757 → 182.532508.
φ −89.99999999: e −23.4514404758 → −23.451440; A 357.4674921247 → 357.467492.
90.00000001 ve −90.00000001 aralık dışı → INVALID_INPUT.

## longitude-range
2025-01-15 23:59, φ 51.5, decimals 5: doy 15, γ 0.2495940373, eqtime −8.8061814843, δ −21.1831005558°.
λ 180: ha 357.5484546289; λ −180: ha −2.4515453711 (fark tam 360): ikisi de e 17.2850182431 → 17.28502,
A 177.6060212797 → 177.60602.
λ 179.99999999: ha 357.5484546189, e 17.2850182428 → 17.28502, A 177.6060212700 → 177.60602.
λ −179.99999999: ha −2.4515453611, e 17.2850182433 → 17.28502, A 177.6060212895 → 177.60602.
λ 0: ha 177.5484546289, e −59.6228539369 → −59.62285, A 355.4763286703 → 355.47633.
λ 180.00000001 → INVALID_INPUT.

## coordinate-digits
2025-06-21 10:00, decimals 3.
φ `00000000000000000000000000000039.93` (32 tam basamak) = 39.93, λ 32.86 → Ankara ile aynı: 73.383, 188.149.
φ 39.92999999, λ 32.86000001 (8 kesir): ha 2.5325078855, e 73.3832192274 → 73.383, A 188.1491678661 → 188.149.
`39.930000001` (9 kesir) → INVALID_INPUT.

## year-range
φ 0, λ 0, decimals 4.
0001-01-01 00:00: doy 1, N 365, hr 0, γ = −π/365 = −0.0086071032 (eksi), eqtime −2.6792674750,
δ −23.0954022980°, ha −180.6698168688, e −66.8954183135 → −66.8954, A 181.5702838684 → 181.5703.
9999-12-31 23:59:59 (9999 artık değil): doy 365, γ 6.2745780048, eqtime −2.6792622583, δ −23.0954031270°,
ha 179.3260177688, e −66.8953029860 → −66.8953, A 181.5800434809 → 181.5800.
`0000-01-01 00:00` → INVALID_INPUT.

## calendar-leap-years
φ 39.93, λ 32.86, decimals 4.
2024-02-29 12:00 ve 2000-02-29 12:00: doy 60, N 366, γ 1.0128632053, eqtime −12.9305819201,
δ −7.9404652673°, ha 29.6273545200, e 34.8558856199 → 34.8559, A 216.6312861933 → 216.6313.
2024-12-31 23:59:59: doy 366, N 366, γ 6.2746015220, eqtime −2.6798780189, δ −23.0953052649°,
ha 212.1858638286, e −58.0755599223 → −58.0756, A 67.9078903695 → 67.9079.
2025-12-31 23:59:59: doy 365, N 365, γ 6.2745780048, eqtime −2.6792622583, δ −23.0954031270°,
ha 212.1860177688, e −58.0755126945 → −58.0755, A 67.9082033846 → 67.9082.
`2023-02-29 12:00`, `1900-02-29 12:00` → INVALID_INPUT.

## time-of-day-range
`00:00` ve `23:59:59` year-range vektöründe geçerli. `2025-06-21 24:00`, `2025-06-21 23:59:60` → INVALID_INPUT.

## no-rows
columns [t, lat, lon], rows [] → columns [t, lat, lon, elevation, azimuth], rows []. Satırsızken decimals 9 →
INVALID_INPUT.

## near-zenith
2025-06-21 10:00, φ 23.45144, λ 30.32749, decimals 4. δ 23.4514404858° (φ'den 4.858e-7 derece büyük),
ha 2.5325078755 + (30.32749 − 32.86) = −0.0000021245 (sabah). e 89.9999979914 → 90.0000; ara değer tam 90
değil (89.99999799…), azimut yazılır: x > 0, y > 0, A 76.0045749559 → 76.0046.

## azimuth-wraps-to-zero
2025-06-21 10:00, φ 10 (güneş başucunun kuzeyinde), decimals 3; ha = 2.5325078755 + (λ − 32.86).
λ 30.32749: ha −0.0000021245, e 76.5485595142 → 76.549, A 0.0000083785 → 0.000.
λ 30.327568: ha 0.0000758755, e 76.5485595140 → 76.549, A 359.9997007667 → 360.000 → `0.000`.
λ 30.32767: ha 0.0001778755, e 76.5485595131 → 76.549, A 359.9992985051 → 359.999.

## negative-zero
2025-06-21 10:00, φ 0, decimals 3; ha = 2.5325078755 + (λ − 32.86).
λ 120.32782: ha 90.0003278755, e −0.0003007922 → −0.000 → `0.000`, A 293.4514404861 → 293.451.
λ 120.3274: ha 89.9999078755, e 0.0000845148 → 0.000, A 293.4514404858 → 293.451.
λ 120.3282: ha 90.0007078755, e −0.0006494033 → −0.001, A 293.4514404874 → 293.451.

## polar-azimuth
decimals 4.
2025-06-21 18:00, λ 0: doy 172, γ 2.9479328325, eqtime −1.3830435075, δ 23.4535748079°, ha 89.6542391231.
φ 90: e = δ → 23.4536, A = ha + 180 = 269.6542391231 → 269.6542.
φ −90: e = −δ → −23.4536, A = (−ha) mod 360 = 270.3457608769 → 270.3458.
2025-12-21 06:00: doy 355, γ 6.0895254861, eqtime 2.2867470241, δ −23.4171324884°.
φ −90, λ 45.5: ha −43.9283132440, e = −δ → 23.4171, A = 43.9283132440 → 43.9283.
φ 90, λ −120: ha −209.4283132440, e = δ → −23.4171, A = (−29.4283132440) mod 360 = 330.5716867560 → 330.5717.

## antimeridian
longitude-range vektöründeki λ 180 ve λ −180 satırları: aynı tarih-saatte ha farkı 360, sonuç aynı
(17.28502, 177.60602).

## seconds-optional
decimals 3. Ankara satırı `2025-06-21 10:00` ve `2025-06-21 10:00:00` → 73.383, 188.149 (SS = 0); aynı satır
iki kez → iki kez aynı sonuç.
2025-03-20 09:15:00 ve 09:15, φ 0 / −0.0, λ 0 / −0: doy 79, γ 1.3407356319, eqtime −8.1989466760,
δ −0.5063175290°, ha −43.2997366690, e 46.6978893807 → 46.698, A 90.7382496480 → 90.738.

## decimal-forms
seconds-optional vektöründeki `039.930` / `032.8600` = 39.93 / 32.86 → 73.383, 188.149; `-0.0` ve `-0` = 0
→ 46.698, 90.738. Hücreler olduğu gibi kalır.

## column-name-exactness
columns [Lat, lat, " ", boylam, Elevation, not]; datetime_column " ", latitude_column lat, longitude_column
boylam, decimals 3.
Satır 1: 2025-12-21 00:00, 41.01, 28.98 → −59.650, 63.707 (night-below-horizon satır 1).
Satır 2: 2025-06-21 10:00, 39.93, 32.86 → 73.383, 188.149.
`Lat` sütunundaki `999` ve `abc` kullanılmaz. `Lat` istenip tabloda yalnız `lat` varsa → INVALID_INPUT.

## untouched-columns
column-name-exactness vektöründe `Lat` (`999`, `abc`), `Elevation` (``, `  `), `not` (`x`, ``) olduğu gibi
aktarılır.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, ondalik, zaman="t", enlem="lat", boylam="lon": {  # noqa: E731
    "table": tablo, "datetime_column": zaman, "latitude_column": enlem, "longitude_column": boylam,
    "decimals": ondalik}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
C = ["t", "lat", "lon"]
CS = C + ["elevation", "azimuth"]
G = lambda zaman, ondalik=3, enlem="39.93", boylam="32.86": B(T(C, [[zaman, enlem, boylam]]), ondalik)  # noqa: E731

ANKARA = ["Ankara", "2025-06-21 10:00", "39.93", "32.86"]
ORNEK2 = [["2025-12-21 00:00", "41.01", "28.98"], ["2024-03-20 12:00:30", "90", "0"]]
GUNEY = [["2025-03-10 22:00", "-33.87", "151.21"], ["2025-03-11 04:00", "-33.87", "151.21"],
         ["2025-09-23 12:00", "-23.5", "0"]]
ONDALIK0 = [["2025-06-21 10:00", "39.93", "32.86"], ["2025-06-21 10:00", "10", "30.4035"]]
ONDALIK8 = [["2025-06-21 10:00", "39.93", "32.86"], ["2025-12-21 00:00", "41.01", "28.98"]]
ENLEM = [["2025-06-21 10:00", e, "32.86"] for e in ("90", "-90", "89.99999999", "-89.99999999")]
BOYLAM = [["2025-01-15 23:59", "51.5", b] for b in ("180", "-180", "179.99999999", "-179.99999999", "0")]
BASAMAK = [["2025-06-21 10:00", "00000000000000000000000000000039.93", "32.86"],
           ["2025-06-21 10:00", "39.92999999", "32.86000001"]]
YIL = [["0001-01-01 00:00", "0", "0"], ["9999-12-31 23:59:59", "0", "0"]]
ARTIK = [[z, "39.93", "32.86"] for z in ("2024-02-29 12:00", "2000-02-29 12:00", "2024-12-31 23:59:59",
                                          "2025-12-31 23:59:59")]
ZENIT = [["2025-06-21 10:00", "23.45144", "30.32749"]]
SARMA = [["2025-06-21 10:00", "10", b] for b in ("30.32749", "30.327568", "30.32767")]
EKSI_SIFIR = [["2025-06-21 10:00", "0", b] for b in ("120.32782", "120.3274", "120.3282")]
KUTUP = [["2025-06-21 18:00", "90", "0"], ["2025-06-21 18:00", "-90", "0"], ["2025-12-21 06:00", "-90", "45.5"],
         ["2025-12-21 06:00", "90", "-120"]]
SANIYE = [["2025-06-21 10:00", "39.93", "32.86"], ["2025-06-21 10:00:00", "39.93", "32.86"],
          ["2025-06-21 10:00", "039.930", "032.8600"], ["2025-06-21 10:00", "39.93", "32.86"],
          ["2025-03-20 09:15:00", "0", "0"], ["2025-03-20 09:15", "-0.0", "-0"]]
ADLAR = ["Lat", "lat", " ", "boylam", "Elevation", "not"]
ADLI = [["999", "41.01", "2025-12-21 00:00", "28.98", "", "x"],
        ["abc", "39.93", "2025-06-21 10:00", "32.86", "  ", ""]]
ANK = ("73.383", "188.149")
VEKTORLER = [
    {"id": "afternoon-north", "case": "typical", "covers": ["afternoon-north"], "oracle": "afternoon-north",
     "input": B(T(["yer", "zaman", "enlem", "boylam"], [ANKARA]), 3, "zaman", "enlem", "boylam"),
     "expected": SONUC(["yer", "zaman", "enlem", "boylam", "elevation", "azimuth"], EK([ANKARA], [ANK]))},
    {"id": "night-and-pole", "case": "typical", "covers": ["night-below-horizon", "polar-azimuth"],
     "oracle": "night-below-horizon", "input": B(T(C, ORNEK2), 3),
     "expected": SONUC(CS, EK(ORNEK2, [("-59.650", "63.707"), ("-0.151", "178.144")]))},
    {"id": "southern-hemisphere", "case": "typical", "covers": ["southern-hemisphere"],
     "oracle": "southern-hemisphere", "input": B(T(C, GUNEY), 2),
     "expected": SONUC(CS, EK(GUNEY, [("25.86", "76.91"), ("50.17", "311.99"), ("66.18", "355.27")]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["azimuth-wraps-to-zero", "decimals-range"],
     "oracle": "decimals-range", "input": B(T(C, ONDALIK0), 0),
     "expected": SONUC(CS, EK(ONDALIK0, [("73", "188"), ("77", "0")]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": B(T(C, ONDALIK8), 8),
     "expected": SONUC(CS, EK(ONDALIK8, [("73.38321922", "188.14916783"), ("-59.65018875", "63.70678898")]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G("2025-06-21 10:00", 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G("2025-06-21 10:00", -1)},
    {"id": "latitude-limits", "case": "boundary", "covers": ["latitude-range", "polar-azimuth"],
     "oracle": "latitude-range", "input": B(T(C, ENLEM), 6),
     "expected": SONUC(CS, EK(ENLEM, [("23.451440", "182.532508"), ("-23.451440", "357.467492"),
                                      ("23.451440", "182.532508"), ("-23.451440", "357.467492")]))},
    {"id": "latitude-over", "case": "invalid", "covers": ["latitude-range"], "oracle": "sozlesme",
     "input": G("2025-06-21 10:00", 3, "90.00000001")},
    {"id": "latitude-under", "case": "invalid", "covers": ["latitude-range"], "oracle": "sozlesme",
     "input": G("2025-06-21 10:00", 3, "-90.00000001")},
    {"id": "longitude-limits", "case": "boundary", "covers": ["antimeridian", "longitude-range"],
     "oracle": "longitude-range", "input": B(T(C, BOYLAM), 5),
     "expected": SONUC(CS, EK(BOYLAM, [("17.28502", "177.60602")] * 4 + [("-59.62285", "355.47633")]))},
    {"id": "longitude-over", "case": "invalid", "covers": ["longitude-range"], "oracle": "sozlesme",
     "input": G("2025-06-21 10:00", 3, "39.93", "180.00000001")},
    {"id": "coordinate-digits", "case": "boundary", "covers": ["coordinate-digits"], "oracle": "coordinate-digits",
     "input": B(T(C, BASAMAK), 3), "expected": SONUC(CS, EK(BASAMAK, [ANK, ANK]))},
    {"id": "coordinate-nine-fraction", "case": "invalid", "covers": ["coordinate-digits"], "oracle": "sozlesme",
     "input": G("2025-06-21 10:00", 3, "39.930000001")},
    {"id": "year-range", "case": "boundary", "covers": ["time-of-day-range", "year-range"], "oracle": "year-range",
     "input": B(T(C, YIL), 4),
     "expected": SONUC(CS, EK(YIL, [("-66.8954", "181.5703"), ("-66.8953", "181.5800")]))},
    {"id": "year-zero", "case": "invalid", "covers": ["year-range"], "oracle": "sozlesme",
     "input": G("0000-01-01 00:00")},
    {"id": "leap-days", "case": "boundary", "covers": ["calendar-leap-years"], "oracle": "calendar-leap-years",
     "input": B(T(C, ARTIK), 4),
     "expected": SONUC(CS, EK(ARTIK, [("34.8559", "216.6313"), ("34.8559", "216.6313"), ("-58.0756", "67.9079"),
                                      ("-58.0755", "67.9082")]))},
    {"id": "feb-29-2023", "case": "invalid", "covers": ["calendar-leap-years"], "oracle": "sozlesme",
     "input": G("2023-02-29 12:00")},
    {"id": "feb-29-1900", "case": "invalid", "covers": ["calendar-leap-years"], "oracle": "sozlesme",
     "input": G("1900-02-29 12:00")},
    {"id": "hour-24", "case": "invalid", "covers": ["time-of-day-range"], "oracle": "sozlesme",
     "input": G("2025-06-21 24:00")},
    {"id": "second-60", "case": "invalid", "covers": ["time-of-day-range"], "oracle": "sozlesme",
     "input": G("2025-06-21 23:59:60")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(C, []), 3), "expected": SONUC(CS, [])},
    {"id": "no-rows-bad-decimals", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": B(T(C, []), 9)},
    # uçlar
    {"id": "near-zenith", "case": "edge", "covers": ["near-zenith"], "oracle": "near-zenith",
     "input": B(T(C, ZENIT), 4), "expected": SONUC(CS, EK(ZENIT, [("90.0000", "76.0046")]))},
    {"id": "azimuth-wrap", "case": "edge", "covers": ["azimuth-wraps-to-zero"], "oracle": "azimuth-wraps-to-zero",
     "input": B(T(C, SARMA), 3),
     "expected": SONUC(CS, EK(SARMA, [("76.549", "0.000"), ("76.549", "0.000"), ("76.549", "359.999")]))},
    {"id": "negative-zero-elevation", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": B(T(C, EKSI_SIFIR), 3),
     "expected": SONUC(CS, EK(EKSI_SIFIR, [("0.000", "293.451"), ("0.000", "293.451"), ("-0.001", "293.451")]))},
    {"id": "poles", "case": "edge", "covers": ["polar-azimuth"], "oracle": "polar-azimuth",
     "input": B(T(C, KUTUP), 4),
     "expected": SONUC(CS, EK(KUTUP, [("23.4536", "269.6542"), ("-23.4536", "270.3458"), ("23.4171", "43.9283"),
                                      ("-23.4171", "330.5717")]))},
    {"id": "seconds-and-forms", "case": "edge", "covers": ["decimal-forms", "seconds-optional"],
     "oracle": "seconds-optional", "input": B(T(C, SANIYE), 3),
     "expected": SONUC(CS, EK(SANIYE, [ANK, ANK, ANK, ANK, ("46.698", "90.738"), ("46.698", "90.738")]))},
    {"id": "column-names", "case": "edge", "covers": ["column-name-exactness", "untouched-columns"],
     "oracle": "column-name-exactness", "input": B(T(ADLAR, ADLI), 3, " ", "lat", "boylam"),
     "expected": SONUC(ADLAR + ["elevation", "azimuth"], EK(ADLI, [("-59.650", "63.707"), ANK]))},
    # önkoşullar ve şema
    {"id": "datetime-t-separator", "case": "invalid", "oracle": "sozlesme", "input": G("2025-06-21T10:00")},
    {"id": "datetime-zone-suffix", "case": "invalid", "oracle": "sozlesme", "input": G("2025-06-21 10:00Z")},
    {"id": "datetime-blank-cell", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(C, [["2025-06-21 10:00", "39.93", "32.86"], ["   ", "39.93", "32.86"]]), 3)},
    {"id": "latitude-empty-cell", "case": "invalid", "oracle": "sozlesme", "input": G("2025-06-21 10:00", 3, "")},
    {"id": "elevation-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(C + ["elevation"], [["2025-06-21 10:00", "39.93", "32.86", "1"]]), 3)},
    {"id": "azimuth-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["azimuth"] + C, [["", "2025-06-21 10:00", "39.93", "32.86"]]), 3)},
    {"id": "unknown-column-case", "case": "invalid", "covers": ["column-name-exactness"], "oracle": "sozlesme",
     "input": B(T(C, [["2025-06-21 10:00", "39.93", "32.86"]]), 3, "t", "Lat", "lon")},
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(C, [["2025-06-21 10:00", "39.93", "39.93"]]), 3, "t", "lat", "lat")},
    {"id": "decimals-string", "case": "invalid", "oracle": "sozlesme",
     "input": {**G("2025-06-21 10:00"), "decimals": "2"}},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in G("2025-06-21 10:00").items() if k != "longitude_column"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**G("2025-06-21 10:00"), "refraction": True}},
]
