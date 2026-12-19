from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "et0-penman-monteith"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute daily reference evapotranspiration ET0 (mm/day) per row with the FAO-56 Penman-Monteith "
            "equation from Tmax, Tmin, mean relative humidity, 2 m wind speed, net radiation and altitude, and append "
            "it as a new column of the shared table. Use it for irrigation scheduling inputs.")
GOVDE = (
    "Her satırda (bir gün) günlük en yüksek ve en düşük sıcaklık, ortalama bağıl nem, 2 m rüzgâr hızı, net "
    "radyasyon ve rakımdan FAO-56 Penman-Monteith günlük denklemiyle (Eş. 6, 7, 8, 11, 12, 13, 19; G = 0) "
    "referans evapotranspirasyonu ET0'ı (mm/gün) hesaplar ve `output_column` adıyla tablonun sonuna ekler. "
    "Diğer sütunlar, hücreleri ve satır sırası değişmez. ETc = ET0 × Kc, dönem toplamı, Rn'nin hesaplanması "
    "(Eş. 21–40), çiy noktası ya da RHmax/RHmin ile nem, saatlik/aylık adım (G ≠ 0), rüzgârın 2 m'ye "
    "dönüştürülmesi ve eksik veri tahmini kapsam dışıdır.\n\n"
    "Girdi: `table`, `tmax_column`, `tmin_column`, `rh_mean_column`, `wind_speed_column`, "
    "`net_radiation_column`, `altitude`, `output_column`, `decimals` (0–8 JSON tam sayısı); hepsi zorunlu, başka "
    "alan yok. `altitude` tam olarak `{\"column\": ad}` ya da `{\"constant\": ondalık metin}`.\n\n"
    "Birimler (bağlayıcı): Tmax, Tmin °C; RHmean yüzde (`73.5` = %73.5; `0.735` %0.735 okunur); u2 m/s, 2 m'de; "
    "Rn MJ/(m²·gün); rakım z metre; ET0 mm/gün. Birim dönüşümü ve birim denetimi yoktur.\n\n"
    "Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç, baştaki sıfırlar geçerli, `-0` "
    "sıfırdır): −60 ≤ Tmin ≤ Tmax ≤ 60; 0 ≤ RHmean ≤ 100; u2 ≥ 0 (üst sınır yok); Rn işareti serbest; "
    "−500 ≤ z ≤ 9000 (uçlar dahil). Sabit rakım satır olmasa da desene ve aralığa uyar; rakım sütunu her satırda "
    "ayrı doğrulanır.\n\n"
    "Hesap yolu: kayan nokta, `math`, `power` ve kesirli `**` yasaktır. Girdiler kesin Decimal'e çevrilir; bağlam "
    "K = Context(prec=50, ROUND_HALF_EVEN, Emin=-999999, Emax=999999, tuzaklar InvalidOperation, DivisionByZero, "
    "Overflow). Adımlar bu sırayla K.add/subtract/multiply/divide/ln/exp ile yapılır: "
    "P = 101.3·exp(5.26·ln((293 − 0.0065·z)/293)); γ = 0.000665·P; e°(T) = 0.6108·exp((17.27·T)/(T + 237.3)); "
    "Tmean = (Tmax + Tmin)/2; es = (e°(Tmax) + e°(Tmin))/2; ea = (RHmean/100)·es; "
    "Δ = (4098·e°(Tmean))/((Tmean + 237.3)·(Tmean + 237.3)); "
    "N = (0.408·Δ)·Rn + ((γ·(900/(Tmean + 273)))·u2)·(es − ea); Dn = Δ + γ·(1 + 0.34·u2); E50 = N/Dn. "
    "E50 < 0 ise E = 0, değilse E = E50; E, `decimals` kesir basamağına `half_up` ile (yeterli duyarlıklı "
    "bağlamda, ara yuvarlama yok) yuvarlanır.\n\n"
    "Yazım: her zaman tam `decimals` kesir basamağı (`decimals` 0 ise noktasız); çıktı ≥ 0, `-0` yazılmaz. "
    "Yuvarlanmış E'nin tam kısmı 32 basamağı aşarsa (≥ 10^32) ya da K'de InvalidOperation/Overflow doğarsa "
    "girdi geçersizdir.\n\n"
    "Önkoşullar: beş `*_column` ve verilmişse `altitude.column` tabloda vardır ve birbirinden farklıdır (harf "
    "duyarlı, kırpma yok, `\" \"` geçerli ad); `output_column` tabloda yoktur. Adı geçmeyen sütunlar denetlenmez "
    "ve aynen aktarılır; satırlar bağımsızdır. Kurala uymayan tek bir hücre ya da alan bütün girdiyi "
    "INVALID_INPUT yapar. Satırsız tablo: yalnız sütun adı eklenir; sabit rakım, sütun varlığı, ad çakışmaları "
    "ve `decimals` yine denetlenir.")
RAKIM_SEMA = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "tmax_column", "tmin_column", "rh_mean_column", "wind_speed_column",
                 "net_radiation_column", "altitude", "output_column", "decimals"],
    "description": "Tablo, beş iklim sütunu, rakım (sütun ya da sabit), yeni sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "tmax_column": SUTUN_ADI, "tmin_column": SUTUN_ADI, "rh_mean_column": SUTUN_ADI,
        "wind_speed_column": SUTUN_ADI, "net_radiation_column": SUTUN_ADI, "altitude": RAKIM_SEMA,
        "output_column": SUTUN_ADI, "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["column-altitude", "constant-altitude"]
SINIRLAR = ["altitude-range", "decimals-range", "fraction-digits-max", "integer-digits-max", "negative-clip",
            "no-rows", "rh-range", "temperature-range", "tmin-tmax-order", "wind-nonnegative"]
UCLAR = ["column-name-rules", "decimal-forms", "independent-rows", "negative-radiation", "negative-zero",
         "rh-percent-scale", "untouched-columns", "zero-vpd", "zero-wind"]
KAPSAM = {
    "column-altitude": "Rakım her satırda sütundan ve satırdan satıra farklı (sözleşme örnek 1).",
    "constant-altitude": "Rakım bütün satırlar için sabit (`0`, `1200`); sözleşme örnek 2.",
    "altitude-range": "z `-500` ve `9000` (sütunda ve sabitte) geçerli; hücrede `9000.00000001`, sabitte "
                      "`-500.00000001` ve satırsız tabloda sabit `9000.01` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1 ve `\"2\"` INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler (`0.00000001`, `23.12345678`) geçerli; adı geçen "
                           "sütunda 9 kesir basamağı INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı Rn ve u2 (3·10^31, 8·10^31) geçerli; 31 ve 32 tam basamaklı ET0 "
                          "yazılır. ET0 ≤ ~0.41·|Rn| + sınırlı terim olduğundan 10^32'ye ulaşan girdi yoktur.",
    "negative-clip": "E50 < 0 → `0.00` (negatif Rn); E50 = 0 kesin (Rn = 0, u2 = 0); küçük pozitif E50 "
                     "(0.00021) yuvarlanınca `0.000`.",
    "no-rows": "Satırsız tablo (sütun ve sabit rakım): yalnız çıktı sütun adı eklenir; aralık dışı sabit rakım "
               "yine INVALID_INPUT.",
    "rh-range": "RH `0`, `100` ve `-0` geçerli; `100.00000001` ve `-0.00000001` INVALID_INPUT.",
    "temperature-range": "T `60` ve `-60` (Tmin = Tmax = 60, Tmin = Tmax = -60, -60…60) geçerli; Tmax "
                         "`60.00000001` ve Tmin `-60.00000001` INVALID_INPUT.",
    "tmin-tmax-order": "Tmin = Tmax geçerli (`10`/`10`, `-0`/`0`); Tmin `20.00000001` > Tmax `20` "
                       "INVALID_INPUT.",
    "wind-nonnegative": "u2 `0`, `-0`, `0.00000001` geçerli; `-0.00000001` INVALID_INPUT.",
    "column-name-rules": "Adlar harf duyarlı: `Tmax` ile `tmax`, `et0` ile `ET0` ayrı; `\" \"` geçerli nem "
                         "sütunu.",
    "decimal-forms": "`021.50`, `073.500`, `02.0780`, `13.28000000`, `0100`, `0850` sayısal değerleriyle; "
                     "hücreler olduğu gibi kalır.",
    "independent-rows": "Birebir aynı satırlar ve aynı tarih yinelenir; her biri ayrı hesaplanır, teklik "
                        "denetimi yok.",
    "negative-radiation": "Negatif Rn ile rüzgâr ve buhar açığı pozitif ET0 verebilir (`-1.5` → `3.60`).",
    "negative-zero": "`-0` u2, RH, z ve sıcaklık sıfırdır; Rn = u2 = `-0` iken E50 = -0 ve çıktı `0.000`, "
                     "`-0.000` değil.",
    "rh-percent-scale": "RH `0.735` yüzde 0.735 okunur (`73.5` ile farklı sonuç); beceri kesri sezmez.",
    "untouched-columns": "Adı geçmeyen sütunlarda boş, `abc`, `  5`, `1e3`, `NaN` denetlenmez ve aynen "
                         "aktarılır.",
    "zero-vpd": "RH 100 (ea = es) ya da Tmin = Tmax ile RH 100: rüzgâr terimi sıfır.",
    "zero-wind": "u2 = 0: rüzgâr terimi sıfır, Dn = Δ + γ.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "tmin-above-tmax"
OGRETI = ("ET0, FAO-56 Penman-Monteith günlük denkleminin tek kesri olarak hesaplanır: pay 0.408·Δ·Rn ile "
          "γ·900/(T+273)·u2·(es − ea) toplamı, payda Δ + γ·(1 + 0.34·u2). Basınç rakımdan, buhar basınçları "
          "sıcaklık ve ortalama bağıl nemden gelir. Her adım 50 basamaklı, sabit sıralı Decimal işlemidir; kayan "
          "nokta yoktur. Negatif sonuç 0'a kırpılır, yalnız sonda bir kez `decimals` basamağına yarımda sıfırdan "
          "uzağa yuvarlanır.")
KAYNAK = ("Denklemler: FAO Irrigation and Drainage Paper No. 56 (Allen, Pereira, Raes, Smith, 1998), Bölüm 2–3, "
          "Eş. 6, 7, 8, 11, 12, 13, 19; aynı yöntem USDA NRCS National Engineering Handbook Part 623, Chapter 2 "
          "(1993, kamu malı). Beklenen değerler beceri koşusundan önce, sözleşmedeki adım listesi elle izlenerek "
          "ayrı küçük bir aritmetik hesapla (Python decimal, sözleşmenin K bağlamı) bulundu; bu hesap sözleşmenin "
          "elle hesaplanmış örnek 1 ve 2'deki bütün E50 değerlerini bayt bayt verdi. Her değer FAO tablolarıyla "
          "kaba olarak denetlendi ve `decimals` basamağındaki yarım noktaya uzaklığı ölçüldü (beceri kodu değil). "
          "Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Beceri koşusundan önce hesaplandı. Her satırda sözleşmenin "Hesap yolu" adımları (1–21) aynı sırayla, sözleşmenin
K bağlamında (prec=50, ROUND_HALF_EVEN) izlendi: P, γ, e°(Tmax), e°(Tmin), e°(Tmean), es, ea, Δ, N, Dn, E50;
E50 < 0 → 0; son adımda `decimals` basamağına half_up. Bu iz sözleşmedeki örnek 1 ve 2'nin E50 değerlerini bayt
bayt verdi. Aşağıda ara değerler 12 anlamlı basamağa kısaltıldı, E50 tam (50 basamak) yazıldı. Bütün pozitif
E50 değerleri `decimals` basamağındaki en yakın yarım noktadan en az 0.018 birim (10^-decimals biriminde)
uzaktadır; yuvarlama yönü işlem sırasının son basamak farklarına duyarlı değildir.

Kaba denetim (FAO-56 tablo değerleriyle): P(0) = 101.3, P(1200) ≈ 87.9, P(9000) ≈ 31.4, P(-500) ≈ 107.4 kPa;
e°(20) ≈ 2.338, e°(25) ≈ 3.168, e°(30) ≈ 4.243 kPa; Δ(20.5) ≈ 0.149, Δ(15) ≈ 0.110 kPa/°C.

Varsayımlar: yok. Sözleşmenin sessiz ya da erişilemez kaldığı noktalar için vektör yazılmadı:
- 32 tam basamak sınırı (≥ 10^32 → INVALID_INPUT) hiçbir geçerli desenli girdiyle tetiklenemez:
  0.408·Δ/(Δ + γ·(1 + 0.34·u2)) < 0.41 ve rüzgâr terimi 900/(T+273)·(es − ea)/0.34 ile sınırlı; |Rn| < 10^32
  olduğundan E < 10^32. En büyük örnek (Tmin = Tmax = 60, z = 9000, RH 0, u2 0, Rn 3·10^31) 32 tam basamaklı
  ET0 verir; sınırın hemen dışı için vektör yok. K'de InvalidOperation/Overflow da seçilen aralıklarda doğmaz.
- half_up ile half_even ancak tam yarıda ayrılır; E50 burada tam yarıya düşmediğinden kural ayrımı sınanmadı.

Not (vektör değil): `decimals` için JSON `2.0` ile geçersiz vektör yazılmadı; vectors.json JCS ile yazıldığından
`2.0` değeri `2` olur ve girdi geçerli hâle gelir. Sözleşmeye göre `2.0` geçersizdir.

## column-altitude
Sözleşme örnek 1 (rakım sütunu `z`, decimals 2). Sözleşmedeki ara değerler aynen elde edildi.
- 2026-07-06 (21.5, 12.3, 73.5, 2.078, 13.28, z 100): P = 100.123508283; γ = 0.0665821330085; Tmean = 16.9;
  es = 1.99748556253; ea = 1.46815188846; Δ = 0.122112658446; N = 0.889002498214; Dn = 0.235736400068;
  E50 = 3.7711719444215180638770790104327269929503171078536 → `3.77`.
- 2026-01-10 (2, -5, 90, 0.5, Rn -3, z 1000): E50 = -0.39662347044511247721196275941838044935905040150078 < 0
  → `0.00`.
- 2026-07-20 (35.2, 18.4, 40, 3.1, 20.5, z 850): E50 = 9.2081335146464632482082218446420781243512130816357 →
  `9.21`.

## constant-altitude
Sözleşme örnek 2 (sabit z `0`, decimals 3): P = 101.3, γ = 0.0673645.
- G1 (30, 20, 50, u2 0, 15): E50 = 4.5098587998371395481243465454523316949553935927925 → `4.510` (zero-wind).
- G2 (10, 10, 100, 2, 5): es = ea, es − ea = 0; E50 = 0.85879988325884611725437974366961414858488803785644 →
  `0.859` (zero-vpd, Tmin = Tmax).

Yayla (sabit z `1200`, decimals 0): P = 87.8966339212; γ = 0.0584512615576.
- (28.4, 14.6, 45, 1.8, 16.2): Tmean 21.5; es = 2.76539304866; ea = 1.24442687190; Δ = 0.156903459064;
  N = 1.52610772695; Dn = 0.251126892695; E50 = 6.0770382278719899498004173602525932053342040656463 → `6`.
  Kaba: 0.408·0.1569·16.2 ≈ 1.037; 0.05845·900/294.5·1.8·1.521 ≈ 0.489; (1.526)/(0.1569 + 0.05845·1.612) ≈ 6.08.
- (31, 17.5, 38.5, 2.6, 18.75): Tmean 24.25; es = 3.24628961301; ea = 1.24982150101; Δ = 0.181451224045;
  N = 2.30675224829; Dn = 0.291573400819; E50 = 7.9113946670160494256776407305881590974378418352040 → `8`.
- (24.25, 11, 62, 0.9, 12.4): Tmean 17.625; es = 2.17085052594; ea = 1.34592732608; Δ = 0.127115748720;
  N = 0.777491675558; Dn = 0.203453096315; E50 = 3.8214787075840583193114575010112254777067723455797 → `4`.
Ondalık nokta yazılmaz (decimals-range).

## altitude-range
Aynı iklim satırı (26, 15, 55, 2.2, 17; Tmean 20.5; es = 2.53339303036; ea = 1.39336616670; Δ = 0.148702694208),
rakım sütunu, decimals 2:
- z -500: P = 107.351651677; γ = 0.0713888483649; N = 1.58044006660; Dn = 0.273490401150;
  E50 = 5.7787770976909315889888537008408956012171899037385 → `5.78`.
- z 9000: P = 31.3933121102; γ = 0.0208765525533; N = 1.19195951854; Dn = 0.185194908071;
  E50 = 6.4362434742468060399004108472926286172583976950323 → `6.44`.
- z -0 ve z 0: a3 = 1, P = 101.3, γ = 0.0673645; N = 1.54948956172; Dn = 0.266455840208;
  E50 = 5.8151833358421331175748004673117408573242589006253 → `5.82` (ikisi aynı; negative-zero).
Sabit z `9000`, decimals 4: P = 31.3933121102; γ = 0.0208765525533.
- (22.6, 9.8, 58, 3.4, 14.1): Tmean 16.2; es = 1.97689128792; ea = 1.14659694700; Δ = 0.117441604433;
  N = 0.859024256087; Dn = 0.162451451738; E50 = 5.2878829145550317225223250847158404771694531483426 → `5.2879`.
- (18, 4.5, 71, 1.2, 9.6): Tmean 11.25; es = 1.45315947372; ea = 1.03174322634; Δ = 0.0885369167013;
  N = 0.380208082794; Dn = 0.117931102696; E50 = 3.2239848021522291523656515054662397775783101604758 → `3.2240`.
Geçersiz: rakım hücresi `9000.00000001`; sabit `-500.00000001`; satırsız tabloda sabit `9000.01`.

## temperature-range
Sabit z `-500` (P = 107.351651677, γ = 0.0713888483649), decimals 3:
- Tmax = Tmin = 60, RH 20, u2 2, Rn 25: Tmean 60; es = 19.9331187902; ea = 3.98662375803; Δ = 0.924181755116;
  N = 15.5801777714; Dn = 1.04411502037; E50 = 14.921897939820320043193816589242197707042647444783 → `14.922`.
- Tmax = Tmin = -60, RH 80, u2 2, Rn -2: es = 0.00176904160185; ea = 0.00141523328148; Δ = 0.000230617642923;
  N = 0.0000252636247822 (> 0: rüzgâr terimi negatif Rn terimini aşar); Dn = 0.120163882896;
  E50 = 0.00021024307947891550621002642612675794178948515770364 → `0.000` (pozitif, yuvarlanınca sıfır).
- Tmax 60, Tmin -60, RH 50, u2 2, Rn 10: Tmean 0; es = 9.96744391589; ea = 4.98372195794; Δ = 0.0444503828628;
  N = 2.52717407515; Dn = 0.164383648116; E50 = 15.373634203362330654669504816479013933351492215254 → `15.374`.
Geçersiz: Tmax `60.00000001`; Tmin `-60.00000001`.

## tmin-tmax-order
Eşitlik geçerli: sözleşme örnek 2 G2 (10/10), temperature-range (60/60, -60/-60), wind-nonnegative (`-0`/`0`,
`0`/`-0`). Geçersiz: Tmin `20.00000001` > Tmax `20` (eşitliğin hemen dışı).

## rh-range
Sabit z `400` (P = 96.6602561231, γ = 0.0642790703218), satır (25, 13, RH, 2, 15): Tmean 19;
es = 2.33277431013; Δ = 0.137082666112; Dn = 0.245071504253 (RH'den bağımsız), decimals 3.
- RH 0 ve RH -0: ea = 0; N = 1.76328637916; E50 = 7.1949873753758714750831533121516107437757516118317 → `7.195`.
- RH 100: ea = es; N = 0.838945916607 (yalnız radyasyon terimi);
  E50 = 3.4232699520253995965925092484399284553831150596405 → `3.423` (zero-vpd).
- RH 0.735 (yüzde 0.735): ea = 0.0171458911795; N = 1.75649247676;
  E50 = 7.1672652523142455067762470782833298789560657331731 → `7.167` (rh-percent-scale).
- RH 73.5: ea = 1.71458911795; N = 1.08389613918; E50 = 4.4227750692132746443925299253235242618071637459712 →
  `4.423`. `0.735` ile `73.5` farklı sonuç verir; beceri kesri yüzdeye çevirmez.
Geçersiz: RH `100.00000001`; RH `-0.00000001`.

## wind-nonnegative
Sabit z `250` (P = 98.3795404238, γ = 0.0654223943818), decimals 3.
- (27, 16, 48, u2 0, 16) ve u2 `-0`: Tmean 21.5; es = 2.69181342815; ea = 1.29207044551; Δ = 0.156903459064;
  N = 1.02426578077; Dn = Δ + γ = 0.222325853446; E50 = 4.6070475605717209460916386593282571024031453834433 →
  `4.607` (ikisi aynı).
- Aynı satır u2 `0.00000001`: N = 1.02426578357; Dn = 0.222325853668;
  E50 = 4.6070475685499602314843723151114776569481684250542 → `4.607`.
- Tmax `-0`, Tmin `0`, RH 60, u2 `-0`, Rn `-0`: Tmean 0; es = 0.6108; ea = 0.36648; n2 = -0, n8 = -0, N = -0;
  Dn = 0.109872777245; E50 = -0 (sıfır; "E50 < 0" değil) → yazım `0.000`, `-0.000` değil (negative-zero).
- Tmax `0`, Tmin `-0`, RH 60, u2 1.5, Rn 4: Δ = 0.0444503828628; N = 0.151584780084; Dn = 0.143238198379;
  E50 = 1.0582706414839330844777355822393211425986868249455 → `1.058`.
Geçersiz: u2 `-0.00000001`.

## decimals-range
decimals 0: constant-altitude'daki yayla vektörü (`6`, `8`, `4`, noktasız).
decimals 8, sabit z `150` (P = 99.5394264038, γ = 0.0661937185585):
- (23.12345678, 10.87654321, 66.66666667, 2.12345678, 14.98765432): Tmean 16.999999995;
  es = 2.06623248881; ea = 1.37748832594; Δ = 0.122792644173; N = 1.0513158572; Dn = 0.236776592890;
  E50 = 4.4401173458206385586449853421811827774299823277392 → `4.44011735`.
- (33.5, 21.25, 35, 4.75, 22.4): Tmean 27.375; es = 3.84920237756; ea = 1.34722083215; Δ = 0.213200451640;
  N = 4.30555556228; Dn = 0.386297025671; E50 = 11.145712434119679415586460831306349097253785075621 →
  `11.14571243`.
Geçersiz: decimals 9, -1, `"2"`.

## fraction-digits-max
8 kesir basamaklı hücreler decimals-range (decimals 8) ve wind-nonnegative (`0.00000001`) vektörlerinde
geçerlidir. Geçersiz: Rn hücresi `13.280000001` (9 kesir basamağı).

## negative-clip
Sabit z `300` (P = 97.8037163278, γ = 0.0650394713580), decimals 2.
- (5, -3, 85, 1, Rn -8): Tmean 1; N = -0.132862967005; Dn = 0.134544008725;
  E50 = -0.98750563673633681606156001087621088493249083469460 < 0 → `0.00`.
- (20, 10, 60, u2 0, Rn 0): n2 = 0, n8 = 0, N = 0; E50 = 0 (kesin) → `0.00`.
- (8, 2, 95, 0.3, Rn -0.5): Tmean 5; N = -0.00961282973587; Dn = 0.132562162851;
  E50 = -0.072515637412357143216930513196812408565361108844062 < 0 → `0.00`.
- (20, 10, 30, 4, Rn -1.5): Tmean 15; es = 1.78312194513; ea = 0.534936583540; Δ = 0.109786772776;
  N = 0.947576945996; Dn = 0.263279925181; E50 = 3.5991234247951914164063333701896206687224011674487 → `3.60`
  (negative-radiation: negatif Rn, pozitif ET0).
Küçük pozitif E50'nin `0.000` yazılması: temperature-range, -60/-60 satırı. Sözleşme örnek 1 ikinci satır da
kırpılır.

## integer-digits-max
Rakım sütunu, decimals 8, (20, 10, 60) satırlarında P = 101.3, γ = 0.0673645, Tmean 15, es = 1.78312194513,
ea = 1.06987316708, Δ = 0.109786772776.
- u2 0, Rn 30000000000000000000000000000000 (3·10^31), z 0: N = 1.34379009878·10^30; Dn = 0.177151272776;
  E50 = 7585551476543304061182412662319.1515981209228242332 → `7585551476543304061182412662319.15159812`
  (31 tam basamak).
- u2 80000000000000000000000000000000 (8·10^31), Rn 15, z 0: N = 1.20119118273·10^31; Dn = 1.8323144·10^30;
  E50 = 6.5555953865198984590211127138990107529559567406686 → `6.55559539` (rüzgâr sınır değeri
  900/288·0.71324877805/0.34 ≈ 6.5556'ya yakın).
- u2 0, Rn -3·10^31, z 0: E50 = -7585551476543304061182412662319.1515981209228242332 < 0 → `0.00000000`.
- Tmax = Tmin = 60, RH 0, u2 0, Rn 3·10^31, z 9000: P = 31.3933121102; γ = 0.0208765525533; es = 19.9331187902;
  ea = 0; Δ = 0.924181755116; N = 1.13119846826·10^31; Dn = 0.945058307669;
  E50 = 11969615621408314001451538213755.749426513451273772 → `11969615621408314001451538213755.74942651`
  (32 tam basamak; geçerli). Sınırın hemen dışı erişilemez (yukarıdaki not).

## no-rows
Sözleşme örnek 3: sözleşme örnek 2'nin tablosu `rows: []` ile → columns + `ET0`, rows []. Rakım sütunlu satırsız
tablo → columns + `et0`, rows []. Satırsızken sabit `9000.01` INVALID_INPUT.

## decimal-forms
Sözleşme örnek 1'in birinci ve üçüncü satırı başka yazımlarla (rakım sütunu, decimals 2):
`021.50`, `012.30`, `073.500`, `02.0780`, `13.28000000`, `0100` → değerler 21.5, 12.3, 73.5, 2.078, 13.28, 100;
E50 = 3.7711719444215180638770790104327269929503171078536 → `3.77`.
`35.20`, `018.4`, `40.0`, `3.10`, `20.50`, `0850` → E50 = 9.2081335146464632482082218446420781243512130816357 →
`9.21`. Hücreler olduğu gibi kalır.

## column-name-rules
Sözleşme örnek 1'in birinci ve üçüncü satırı; `tmax_column` `tmax`, tabloda ayrıca `Tmax` (`x`, boş) var ve
denetlenmez; nem sütunu adı `" "`; tabloda `et0` (`eski`, boş) var, `output_column` `ET0` farklı addır → `3.77`,
`9.21`.

## untouched-columns
Sabit z `700` (P = 93.2946672428, γ = 0.0620409537165), decimals 2.
- (29.5, 16.5, 52, 2.4, 17.3): Tmean 23; es = 3.00003065174; ea = 1.56001593890; Δ = 0.169919417968;
  N = 1.85129892953; Dn = 0.282585789917; E50 = 6.5512810466219142974601694212243442335152089919941 → `6.55`.
- (15.8, 6.2, 81, 1.1, 8.9): Tmean 11; es = 1.37166241307; ea = 1.11104655459; Δ = 0.0872546695225;
  N = 0.373202423047; Dn = 0.172498939929; E50 = 2.1635056029945935119773488652729541140148666470533 → `2.16`.
`istasyon`, `tarih`, `not` sütunlarında boş, `abc`, `  5`, `1e3`, `NaN` denetlenmez. Birinci satır birebir
yinelenir ve aynı tarihli üçüncü bir satır daha var: her biri ayrı `6.55` (independent-rows).
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SUT = lambda ad="z": {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731


def B(tablo, rakim, ondalik, cikis="et0", tx="tmax", tn="tmin", rh="rh", u="u2", rn="rn"):
    return {"table": tablo, "tmax_column": tx, "tmin_column": tn, "rh_mean_column": rh, "wind_speed_column": u,
            "net_radiation_column": rn, "altitude": rakim, "output_column": cikis, "decimals": ondalik}


KZ = ["tarih", "tmax", "tmin", "rh", "u2", "rn", "z"]
KS = ["gun", "tmax", "tmin", "rh", "u2", "rn"]
ORNEK1 = [["2026-07-06", "21.5", "12.3", "73.5", "2.078", "13.28", "100"],
          ["2026-01-10", "2", "-5", "90", "0.5", "-3", "1000"],
          ["2026-07-20", "35.2", "18.4", "40", "3.1", "20.5", "850"]]
ORNEK2_K = ["gun", "Tx", "Tn", "RH", "U", "Rn"]
ORNEK2 = [["G1", "30", "20", "50", "0", "15"], ["G2", "10", "10", "100", "2", "5"]]
B2 = lambda satirlar: B(T(ORNEK2_K, satirlar), SAB("0"), 3, "ET0", "Tx", "Tn", "RH", "U", "Rn")  # noqa: E731
YAYLA = [["Y1", "28.4", "14.6", "45", "1.8", "16.2"], ["Y2", "31", "17.5", "38.5", "2.6", "18.75"],
         ["Y3", "24.25", "11", "62", "0.9", "12.4"]]
RAKIM_SUT = [["Z1", "26", "15", "55", "2.2", "17", "-500"], ["Z2", "26", "15", "55", "2.2", "17", "9000"],
             ["Z3", "26", "15", "55", "2.2", "17", "-0"], ["Z4", "26", "15", "55", "2.2", "17", "0"]]
RAKIM_SAB = [["K1", "22.6", "9.8", "58", "3.4", "14.1"], ["K2", "18", "4.5", "71", "1.2", "9.6"]]
SICAKLIK = [["S1", "60", "60", "20", "2", "25"], ["S2", "-60", "-60", "80", "2", "-2"],
            ["S3", "60", "-60", "50", "2", "10"]]
NEM = [["R1", "25", "13", "0", "2", "15"], ["R2", "25", "13", "100", "2", "15"], ["R3", "25", "13", "-0", "2", "15"],
       ["R4", "25", "13", "0.735", "2", "15"], ["R5", "25", "13", "73.5", "2", "15"]]
RUZGAR = [["W1", "27", "16", "48", "0", "16"], ["W2", "27", "16", "48", "-0", "16"],
          ["W3", "27", "16", "48", "0.00000001", "16"], ["W4", "-0", "0", "60", "-0", "-0"],
          ["W5", "0", "-0", "60", "1.5", "4"]]
SEKIZ = [["D1", "23.12345678", "10.87654321", "66.66666667", "2.12345678", "14.98765432"],
         ["D2", "33.5", "21.25", "35", "4.75", "22.4"]]
KIRPMA = [["C1", "5", "-3", "85", "1", "-8"], ["C2", "20", "10", "60", "0", "0"], ["C3", "8", "2", "95", "0.3", "-0.5"],
          ["C4", "20", "10", "30", "4", "-1.5"]]
R31 = "3" + "0" * 31
U31 = "8" + "0" * 31
BUYUK = [["L1", "20", "10", "60", "0", R31, "0"], ["L2", "20", "10", "60", U31, "15", "0"],
         ["L3", "20", "10", "60", "0", "-" + R31, "0"], ["L4", "60", "60", "0", "0", R31, "9000"]]
BICIM = [["2026-07-06", "021.50", "012.30", "073.500", "02.0780", "13.28000000", "0100"],
         ["2026-07-20", "35.20", "018.4", "40.0", "3.10", "20.50", "0850"]]
AD_K = ["Tmax", "tmax", "tmin", " ", "u2", "rn", "z", "et0"]
AD_S = [["x", "21.5", "12.3", "73.5", "2.078", "13.28", "100", "eski"],
        ["", "35.2", "18.4", "40", "3.1", "20.5", "850", ""]]
DOKUNMA_K = ["istasyon", "tarih", "not", "tmax", "tmin", "rh", "u2", "rn"]
DOKUNMA = [["A", "2026-07-01", "abc", "29.5", "16.5", "52", "2.4", "17.3"],
           ["", "", "  5", "15.8", "6.2", "81", "1.1", "8.9"],
           ["A", "2026-07-01", "abc", "29.5", "16.5", "52", "2.4", "17.3"],
           ["A", "2026-07-01", "1e3", "29.5", "16.5", "52", "2.4", "17.3"],
           ["B", "NaN", "", "15.8", "6.2", "81", "1.1", "8.9"]]
TEMEL = [["2026-07-06", "21.5", "12.3", "73.5", "2.078", "13.28", "100"]]
GZ = lambda **degis: [[degis.get(k, v) for k, v in zip(KZ, TEMEL[0])]]  # noqa: E731
GECERSIZ = lambda satirlar, **kw: B(T(KZ, satirlar), SUT(), 2, **kw)  # noqa: E731

VEKTORLER = [
    # bölümler
    {"id": "contract-example-1", "case": "typical", "covers": ["column-altitude", "negative-clip"],
     "oracle": "column-altitude", "input": B(T(KZ, ORNEK1), SUT(), 2),
     "expected": SONUC(KZ + ["et0"], EK(ORNEK1, ["3.77", "0.00", "9.21"]))},
    {"id": "contract-example-2", "case": "typical",
     "covers": ["constant-altitude", "tmin-tmax-order", "zero-vpd", "zero-wind"], "oracle": "constant-altitude",
     "input": B2(ORNEK2), "expected": SONUC(ORNEK2_K + ["ET0"], EK(ORNEK2, ["4.510", "0.859"]))},
    {"id": "constant-altitude-highland", "case": "typical", "covers": ["constant-altitude", "decimals-range"],
     "oracle": "constant-altitude", "input": B(T(KS, YAYLA), SAB("1200"), 0),
     "expected": SONUC(KS + ["et0"], EK(YAYLA, ["6", "8", "4"]))},
    # sınırlar
    {"id": "altitude-range-column", "case": "boundary", "covers": ["altitude-range", "negative-zero"],
     "oracle": "altitude-range", "input": B(T(KS + ["z"], RAKIM_SUT), SUT(), 2),
     "expected": SONUC(KS + ["z", "et0"], EK(RAKIM_SUT, ["5.78", "6.44", "5.82", "5.82"]))},
    {"id": "altitude-constant-max", "case": "boundary", "covers": ["altitude-range", "constant-altitude"],
     "oracle": "altitude-range", "input": B(T(KS, RAKIM_SAB), SAB("9000"), 4),
     "expected": SONUC(KS + ["et0"], EK(RAKIM_SAB, ["5.2879", "3.2240"]))},
    {"id": "temperature-extremes", "case": "boundary",
     "covers": ["altitude-range", "negative-clip", "temperature-range", "tmin-tmax-order"],
     "oracle": "temperature-range", "input": B(T(KS, SICAKLIK), SAB("-500"), 3),
     "expected": SONUC(KS + ["et0"], EK(SICAKLIK, ["14.922", "0.000", "15.374"]))},
    {"id": "rh-extremes", "case": "boundary", "covers": ["negative-zero", "rh-percent-scale", "rh-range", "zero-vpd"],
     "oracle": "rh-range", "input": B(T(KS, NEM), SAB("400"), 3),
     "expected": SONUC(KS + ["et0"], EK(NEM, ["7.195", "3.423", "7.195", "7.167", "4.423"]))},
    {"id": "wind-extremes", "case": "boundary",
     "covers": ["fraction-digits-max", "negative-zero", "tmin-tmax-order", "wind-nonnegative", "zero-wind"],
     "oracle": "wind-nonnegative", "input": B(T(KS, RUZGAR), SAB("250"), 3),
     "expected": SONUC(KS + ["et0"], EK(RUZGAR, ["4.607", "4.607", "4.607", "0.000", "1.058"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max"],
     "oracle": "decimals-range", "input": B(T(KS, SEKIZ), SAB("150"), 8),
     "expected": SONUC(KS + ["et0"], EK(SEKIZ, ["4.44011735", "11.14571243"]))},
    {"id": "negative-clip", "case": "boundary", "covers": ["negative-clip", "negative-radiation", "zero-wind"],
     "oracle": "negative-clip", "input": B(T(KS, KIRPMA), SAB("300"), 2),
     "expected": SONUC(KS + ["et0"], EK(KIRPMA, ["0.00", "0.00", "0.00", "3.60"]))},
    {"id": "large-magnitudes", "case": "boundary", "covers": ["column-altitude", "integer-digits-max"],
     "oracle": "integer-digits-max", "input": B(T(KS + ["z"], BUYUK), SUT(), 8),
     "expected": SONUC(KS + ["z", "et0"], EK(BUYUK, [
         "7585551476543304061182412662319.15159812", "6.55559539", "0.00000000",
         "11969615621408314001451538213755.74942651"]))},
    {"id": "no-rows-constant", "case": "boundary", "covers": ["constant-altitude", "no-rows"], "oracle": "no-rows",
     "input": B2([]), "expected": SONUC(ORNEK2_K + ["ET0"], [])},
    {"id": "no-rows-column", "case": "boundary", "covers": ["column-altitude", "no-rows"], "oracle": "no-rows",
     "input": B(T(KZ, []), SUT(), 2), "expected": SONUC(KZ + ["et0"], [])},
    # uçlar
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": B(T(KZ, BICIM), SUT(), 2), "expected": SONUC(KZ + ["et0"], EK(BICIM, ["3.77", "9.21"]))},
    {"id": "column-name-rules", "case": "edge", "covers": ["column-name-rules"], "oracle": "column-name-rules",
     "input": B(T(AD_K, AD_S), SUT(), 2, "ET0", rh=" "),
     "expected": SONUC(AD_K + ["ET0"], EK(AD_S, ["3.77", "9.21"]))},
    {"id": "untouched-columns", "case": "edge", "covers": ["independent-rows", "untouched-columns"],
     "oracle": "untouched-columns", "input": B(T(DOKUNMA_K, DOKUNMA), SAB("700"), 2),
     "expected": SONUC(DOKUNMA_K + ["et0"], EK(DOKUNMA, ["6.55", "2.16", "6.55", "6.55", "2.16"]))},
    # geçersiz: aralıklar ve sıralama
    {"id": "tmin-above-tmax", "case": "invalid", "covers": ["tmin-tmax-order"], "oracle": "sozlesme",
     "input": GECERSIZ(GZ(tmax="20", tmin="20.00000001"))},
    {"id": "tmax-above-max", "case": "invalid", "covers": ["temperature-range"], "oracle": "sozlesme",
     "input": GECERSIZ(GZ(tmax="60.00000001"))},
    {"id": "tmin-below-min", "case": "invalid", "covers": ["temperature-range"], "oracle": "sozlesme",
     "input": GECERSIZ(GZ(tmin="-60.00000001"))},
    {"id": "rh-above-max", "case": "invalid", "covers": ["rh-range"], "oracle": "sozlesme",
     "input": GECERSIZ(GZ(rh="100.00000001"))},
    {"id": "rh-below-zero", "case": "invalid", "covers": ["rh-range"], "oracle": "sozlesme",
     "input": GECERSIZ(GZ(rh="-0.00000001"))},
    {"id": "wind-negative", "case": "invalid", "covers": ["wind-nonnegative"], "oracle": "sozlesme",
     "input": GECERSIZ(GZ(u2="-0.00000001"))},
    {"id": "altitude-cell-above-max", "case": "invalid", "covers": ["altitude-range"], "oracle": "sozlesme",
     "input": GECERSIZ(TEMEL + GZ(z="9000.00000001"))},
    {"id": "altitude-constant-below-min", "case": "invalid", "covers": ["altitude-range"], "oracle": "sozlesme",
     "input": B(T(KS, YAYLA), SAB("-500.00000001"), 2)},
    {"id": "no-rows-altitude-out-of-range", "case": "invalid", "covers": ["altitude-range", "no-rows"],
     "oracle": "sozlesme", "input": B(T(KS, []), SAB("9000.01"), 2)},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(KZ, TEMEL), SUT(), 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(KZ, TEMEL), SUT(), -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(KZ, TEMEL), SUT(), "2")},
    {"id": "cell-nine-fraction-digits", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": GECERSIZ(GZ(rn="13.280000001"))},
    # geçersiz: hücre biçimi
    {"id": "cell-empty", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ(TEMEL + GZ(rh=""))},
    {"id": "cell-exponent", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ(GZ(u2="1e2"))},
    # geçersiz: adlar ve alanlar
    {"id": "altitude-both-fields", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KZ, TEMEL), {"column": "z", "constant": "100"}, 2)},
    {"id": "altitude-constant-number", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KS, YAYLA), {"constant": 0}, 2)},
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KZ, TEMEL), SUT(), 2, tn="tmax")},
    {"id": "altitude-column-reused", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KZ, TEMEL), SUT("rn"), 2)},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme", "input": B(T(KZ, TEMEL), SUT(), 2, "z")},
    {"id": "unknown-column", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KZ, TEMEL), SUT(), 2, tx="Tmax")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KZ, TEMEL + [TEMEL[0][:6]]), SUT(), 2)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(KZ, TEMEL), SUT(), 2), "soil_heat_flux": "0"}},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in B(T(KZ, TEMEL), SUT(), 2).items() if k != "altitude"}},
]
