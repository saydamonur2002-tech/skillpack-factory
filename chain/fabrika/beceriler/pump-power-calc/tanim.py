from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "pump-power-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute pump hydraulic power, shaft power, input power and optional energy per row from flow, head, "
            "efficiencies and fluid density, exactly, and append them to the shared table. Use it for pump energy "
            "checks.")
GOVDE = (
    "Her satırda debi, toplam basma yüksekliği, pompa verimi ve isteğe bağlı motor verimiyle istekteki akışkan "
    "yoğunluğundan hidrolik gücü, mil gücünü ve şebekeden çekilen gücü (kW), çalışma süresi sütunu verilmişse "
    "enerjiyi (kWh) hesaplar ve yeni sütunlar olarak en sona ekler.\n\n"
    "Girdi: `table`, `flow_column`, `head_column`, `pump_efficiency_column`, `density` (ondalık metin, varsayılanı "
    "yok), `decimals` (0–8 tam sayı) zorunlu; `motor_efficiency_column` ve `hours_column` isteğe bağlı ve "
    "birbirinden bağımsız; başka alan yok (`gravity` geçersizdir). Verilen bütün sütun adları birbirinden "
    "farklıdır. İsteğe bağlı alan verilirse JSON metnidir; `null` geçersizdir.\n\n"
    "Birimler ve aralıklar: Q m³/h, Q ≥ 0; H m, H ≥ 0; η_p birimsiz oran, 0 < η_p ≤ 1 (yüzde değil); η_m "
    "0 < η_m ≤ 1, alan yoksa 1, alan varsa boş hücre geçersiz; t saat, t ≥ 0; ρ kg/m³, ρ > 0, JSON metni. "
    "g = 9.80665 m/s² sabittir. `-0` sıfırdır: ≥ 0 koşullarını sağlar, > 0 koşullarını sağlamaz.\n\n"
    "Hesap: `hydraulic_kw` = ρ · 9.80665 · Q · H / 3600 / 1000; `shaft_kw` = P_h / η_p; `input_kw` = "
    "P_h / (η_p · η_m); `energy_kwh` = P_h / (η_p · η_m) · t (yalnız `hours_column` verilmişse). Ara adımlar "
    "kesin kesirdir; her sonuç kendi kesin değerinden bir kez `decimals` basamağına `half_up` yuvarlanır ve tam "
    "o kadar kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); `-0` yazılmaz.\n\n"
    "Çıkış: girdi sütunları ve hücreleri değişmeden, ardından `hydraulic_kw`, `shaft_kw`, `input_kw` ve "
    "`hours_column` verilmişse `energy_kwh`. Eklenecek adlar tabloda birebir varsa girdi geçersizdir; "
    "`hours_column` yokken `energy_kwh` sütunu sorun değildir. Satırlar bağımsızdır. Satırsız tablo: yalnız yeni "
    "sütun adları eklenir, alanlar yine denetlenir.\n\n"
    "Önkoşullar: ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`; sütun adları birebir, harf duyarlı "
    "eşlenir; adı geçen sütunlar tabloda var; her satır başlık genişliğinde; yalnız adı geçen sütunların hücreleri "
    "denetlenir. Yuvarlanmış bir sonucun tam kısmı 32 basamağı aşarsa girdi geçersizdir. Kurala uymayan tek bir "
    "hücre bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "flow_column", "head_column", "pump_efficiency_column", "density", "decimals"],
    "description": "Tablo, debi, basma yüksekliği, pompa verimi ve isteğe bağlı motor verimi ve süre sütunlarının "
                   "adları, akışkan yoğunluğu (kg/m³, ondalık metin) ve kesir basamağı.",
    "properties": {
        "table": TABLO, "flow_column": SUTUN_ADI, "head_column": SUTUN_ADI, "pump_efficiency_column": SUTUN_ADI,
        "motor_efficiency_column": SUTUN_ADI, "hours_column": SUTUN_ADI,
        "density": {"type": "string", "pattern": ONDALIK},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["hours-only", "motor-and-hours", "motor-only", "pump-only"]
SINIRLAR = ["decimals-range", "density-positive", "efficiency-range", "fraction-digits-max", "integer-digits-max",
            "no-rows", "zero-values"]
UCLAR = ["energy-column-without-hours", "equal-decimal-forms", "exact-chain", "half-up-tie", "independent-rows",
         "name-matching", "negative-zero", "not-a-tie"]
KAPSAM = {
    "motor-and-hours": "Motor verimi ve süre sütunu var: dört yeni sütun (sözleşme örneği 1, ρ 998.2).",
    "pump-only": "İsteğe bağlı sütunlar yok: η_m = 1, `input_kw` = `shaft_kw`, `energy_kwh` yok (örnek 2).",
    "motor-only": "Motor verimi var, süre yok: üç yeni sütun.",
    "hours-only": "Süre var, motor verimi yok: η_m = 1, dört yeni sütun (ρ 1025).",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 INVALID_INPUT.",
    "efficiency-range": "η_p ve η_m için `1` ve `0.00000001` geçerli; `0`, `-0`, `1.00000001`, yüzde yazımı `80` "
                        "ve boş motor verimi hücresi INVALID_INPUT; `motor_efficiency_column` null INVALID_INPUT.",
    "density-positive": "ρ `0.00000001` geçerli; `0`, `-0` (satırsız tabloda da), JSON sayısı ve eksik alan "
                        "INVALID_INPUT.",
    "zero-values": "Q, H, t için `0` ve `-0` geçerli (sonuç sıfır); `-0.00000001` debi ya da süre INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli; 33 basamak ya da yuvarlamayla 10^32 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler geçerli (8. basamakta tam yarı); 9 kesir basamağı "
                           "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: 3 ya da 4 yeni sütun adı, `rows` boş; yeni ad tabloda varsa ya da ρ `-0` ise "
               "INVALID_INPUT.",
    "half-up-tie": "Kesin değer tam yarıysa sıfırdan uzağa: 0.980665 → `0.98067`, 1.22583125 → `1.2258313`.",
    "not-a-tie": "Yarıya 10^-8 göreli uzak değerler en yakına: 1.22583124996… → `1.2258312`.",
    "negative-zero": "`-0` girdi hücreleri sıfır sonuç verir; `-0.000` değil `0.000` yazılır.",
    "equal-decimal-forms": "`36.0`, `010`, `0.80`, `0.900`, `10.00` ve ρ `0998.20` değerleriyle hesaplanır; hücreler "
                           "değişmeden kopyalanır.",
    "exact-chain": "Mil, çekilen güç ve enerji yuvarlanmamış P_h'den: P_h `0.00` yazılırken enerji `27.24`.",
    "name-matching": "`Q` ile `q` ayrı; `\" \"` adlı sütun basma yüksekliği olarak kullanılır; `Shaft_kW` sorun "
                     "değil; adı geçmeyen sütunlardaki boş ve harfli hücreler aynen kopyalanır.",
    "energy-column-without-hours": "`hours_column` yokken tablodaki `energy_kwh` sütunu girdi sütunu olarak kalır.",
    "independent-rows": "Birebir aynı iki satır ayrı ayrı hesaplanır, birleştirilmez.",
}
ORNEK_GECERLI = "motor-and-hours"
ORNEK_GECERSIZ = "pump-efficiency-zero"
OGRETI = ("Hidrolik güç ρ · g · Q · H'dir; debi m³/h'den m³/s'ye 3600'e, W'tan kW'a 1000'e bölünür. Mil gücü "
          "hidrolik gücün pompa verimine, çekilen güç pompa ve motor verimlerinin çarpımına bölümüdür; enerji çekilen "
          "güç çarpı süredir. Hepsi yuvarlanmamış kesin hidrolik güçten hesaplanır ve yalnız sonda bir kez yarımda "
          "sıfırdan uzağa yuvarlanır. Verim oran olarak verilir (0.75), yüzde olarak değil.")
KAYNAK = ("Hidrolik güç tanımı P_h = ρ · g · Q · H (genel fizik; ABD Enerji Bakanlığı, Improving Pumping System "
          "Performance: A Sourcebook for Industry, kamu malı); g_n = 9.80665 m/s² (3. CGPM 1901, NIST SP 330, kamu "
          "malı); verim çıkış gücü / giriş gücü tanımı. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı ve "
          "yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu "
          "değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. P_h = ρ · 9.80665 · Q · H / 3 600 000 (kW); mil = P_h / η_p; çekilen = P_h / (η_p · η_m);
enerji = çekilen · t. Her değer kesin kesirden bir kez `decimals` basamağına yarımda sıfırdan uzağa (`half_up`)
yuvarlandı: kesilen kısım yarıdan küçükse aşağı, yarı ya da büyükse yukarı. Kısa yol: ρ = 1000, Q = 360, H = 1
için P_h = 9806.65 · 360 / 3 600 000 = 0.980665 kesin.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da vektörle sınanamıyor):
- Sonuç `{"table": {...}}` biçimindedir; yeni sütunlar en sona sözleşmedeki sırayla eklenir.
- `decimals` için `2.0` geçersiz sayılır (sözleşme), ama vektör yazılmadı: vectors.json JCS ile yazıldığından
  `2.0` tam sayı `2` olur ve girdi geçerli hâle gelir.
- Yinelenen JSON anahtarı INVALID_JSON'dur; nesne olarak yazılamadığı için vektör yok.
- ρ ve hücreler için üst sınır yoktur; yalnız desen (32 tam, 8 kesir basamağı) sınırlar.

## motor-and-hours
Sözleşme örneği 1, ρ = 998.2, decimals 3. ρ · g = 998.2 · 9.80665 = 9788.99803.
P1: P_h = 9788.99803 · 360 / 3 600 000 = 0.978899803 → 0.979; mil = /0.8 = 1.22362475375 → 1.224;
çekilen = /0.72 = 1.35958305972… → 1.360; enerji · 10 = 13.5958305972… → 13.596.
P2: P_h = 9788.99803 · 3000 / 3 600 000 = 8.15749835833… → 8.157; mil = /0.75 = 10.8766644777… → 10.877;
çekilen = /0.7125 = 11.4491205029… → 11.449; enerji · 8 = 91.592964023… → 91.593.

## pump-only
Sözleşme örneği 2, ρ 1000, decimals 5. a: 0.980665 tam yarı → 0.98067; mil = 0.980665 / 0.5 = 1.96133 →
1.96133; çekilen (η_m = 1) = 1.96133. b: Q = 0 → 0.00000 üçü de. Yeni sütunlar hydraulic_kw, shaft_kw, input_kw.

## motor-only
ρ 1000, decimals 2. M1: Q 72, H 50 → Q·H = 3600 → P_h = 9806.65 · 3600 / 3 600 000 = 9.80665 → 9.81;
mil = 9.80665 / 0.8 = 12.2583125 → 12.26; çekilen = 9.80665 / 0.72 = 13.6203472… → 13.62.
M2: Q 180, H 40 → 7200 → P_h = 19.6133 → 19.61; mil = 19.6133 / 0.65 = 30.1743076… → 30.17;
çekilen = 19.6133 / (0.65 · 0.92 = 0.598) = 32.7981605… → 32.80.

## hours-only
ρ 1025, decimals 3. ρ · g = 1025 · 9.80665 = 10051.81625.
S1: Q 250, H 30 → 7500 → P_h = 10051.81625 · 7500 / 3 600 000 = 20.9412838541… → 20.941; mil = /0.7 =
29.9161197916… → 29.916; çekilen aynı (η_m = 1) → 29.916; enerji · 24 = 717.9868749… → 717.987.
S2: Q 15.5, H 62.4 → 967.2 → P_h = 10051.81625 · 967.2 / 3 600 000 = 9722116.677 / 3 600 000 =
2.7005879658… → 2.701 (kesilen 0.5879… > yarı); mil = /0.55 = 4.91015993… → 4.910; çekilen 4.910; enerji · 7.5 = 36.8261995… → 36.826.

## decimals-range
Örnek 1 verisi. decimals 0: P1 0.9789 → 1, 1.2236 → 1, 1.3596 → 1, 13.5958 → 14; P2 8.1575 → 8,
10.8767 → 11, 11.4491 → 11, 91.5930 → 92; nokta yazılmaz.
decimals 8: P1 0.97889980|3 → 0.97889980; 1.22362475|375 → 1.22362475; 1.35958305|972… → 1.35958306;
enerji 13.59583059|72… → 13.59583060. P2 8.15749835|833… → 8.15749836; 10.87666447|777… →
10.87666448; 11.44912050|29… → 11.44912050; 91.59296402|34… → 91.59296402.
decimals 9 → şema aralığı dışında → INVALID_INPUT.

## efficiency-range
ρ 1000, Q 360, H 1 her satırda → P_h 0.980665 → 0.98 (decimals 2).
r1 η_p 1, η_m 1 → 0.98, 0.98, 0.98. r2 η_p 0.00000001 → mil = 0.980665 · 10^8 = 98066500 → 98066500.00;
çekilen aynı. r3 η_m 0.00000001 → mil 0.98, çekilen 98066500.00.
Geçersiz: η_p `0`, `1.00000001`, `80`; η_m `-0`, `1.00000001`, `""`; motor alanı `null`.

## density-positive
ρ 0.00000001, Q 3 600 000, H 1 000 000, η_p 1, decimals 8: ρ · Q · H = 10^-8 · 3.6 · 10^12 = 36 000;
P_h = 36 000 · 9.80665 / 3 600 000 = 0.0980665 → 0.09806650 (üçü aynı).
Geçersiz: ρ `0`, `-0` (satırsız), JSON sayısı 998.2, eksik alan.

## zero-values
ρ 1000, decimals 3, süre var. r1 Q 0 → hepsi 0.000. r2 H 0 → hepsi 0.000. r3 Q 360, H 1, η_p 0.5, t 0 →
0.981 (0.980665), 1.961 (1.96133), 1.961, enerji 0.000. r4 Q `-0`, H `-0`, t `-0` → hepsi 0.000 (`-0.000`
değil). Geçersiz: Q `-0.00000001`, t `-0.00000001`.

## integer-digits-max
ρ 1000, decimals 0, süre var. N = 32 dokuz.
r1: Q 360, H 1, η_p 0.980665 → P_h 0.980665 → 1; mil = çekilen = 1 kesin → 1; enerji = 1 · N.4 = N.4 → N.
r2: Q = 36 · 10^30 (32 basamak), H 1000, η_p 1, t 1 → P_h = 9.80665 · 36 · 10^33 / 3.6 · 10^6 = 9.80665 · 10^31
= 98066500000000000000000000000000 (32 basamak); dört sonuç da bu değer.
Geçersiz: r2'de H 10000 → 9.80665 · 10^32 (33 basamak). r1'de t = N.5 → enerji N.5 tam yarı → 10^32 (33 basamak).

## fraction-digits-max
ρ 1000, η_p 0.50000000, decimals 8. r1 Q 360.00000000, H 1.00000000 → 0.98066500, 1.96133000, 1.96133000.
r2 Q 0.00000001, H 36 000 000 → Q·H = 0.36 → P_h = 9806.65 · 0.36 / 3 600 000 = 0.000980665 → 8 basamakta
tam yarı → 0.00098067; mil = 0.00196133 → 0.00196133; çekilen aynı.
Geçersiz: Q `360.000000001` (9 kesir basamağı).

## no-rows
Örnek 3: columns id, debi, hm, eta + hydraulic_kw, shaft_kw, input_kw; rows []. Motor ve süre alanlarıyla:
p, q, h, ep, em, t + dört yeni ad; rows []. Satırsız ve tabloda `input_kw` → INVALID_INPUT; satırsız ve ρ `-0` →
INVALID_INPUT.

## half-up-tie
ρ 1000, η_p 0.8, t 0.5, decimals 7 (süre var). r1 Q 360: P_h 0.980665 → 0.9806650; mil = 0.980665 / 0.8 =
1.22583125 → 7. basamaktan sonra tam 5 → yukarı → 1.2258313 (`half_even` 1.2258312 verirdi); çekilen aynı;
enerji = 1.22583125 · 0.5 = 0.612915625 → kesilen 0.25 < yarı → 0.6129156.

## not-a-tie
Aynı vektörün r2 ve r3 satırları. r2 Q 360.00000001: P_h = 0.980665 · (1 + 1/36·10^9) = 0.98066500002724… →
0.9806650; mil = 1.22583125003405… → yarının üstü → 1.2258313; enerji 0.6129156250170… → 0.6129156.
r3 Q 359.99999999: P_h 0.98066499997275… → 0.9806650; mil 1.22583124996594… → yarının altı → 1.2258312;
enerji 0.61291562498297… → 0.6129156.

## negative-zero
zero-values r4: `-0` hücreler, sonuçlar 0.000.

## equal-decimal-forms
Örnek 1 P1'in eşit yazımları: ρ `0998.20`, Q `36.0`, H `010`, η_p `0.80`, η_m `0.900`, t `10.00`, decimals 3 →
0.979, 1.224, 1.360, 13.596 (motor-and-hours P1 ile aynı). Hücreler olduğu gibi kalır.

## exact-chain
ρ 1000, Q 1, H 1, η_p 0.1, η_m 0.1, t 100, decimals 2. P_h = 9806.65 / 3 600 000 = 0.00272406944… → 0.00;
mil = 0.0272406944… → 0.03; çekilen = /0.01 = 0.272406944… → 0.27; enerji · 100 = 27.2406944… → 27.24.
Yazılan 0.00'dan hesaplansaydı hepsi 0.00 olurdu.

## name-matching
Sütunlar Q, q, " ", eta, Shaft_kW, Hydraulic_KW; flow q, head " ", η_p eta; ρ 1000, decimals 5.
r1 q 360, " " 1, eta 0.5 → 0.98067, 1.96133, 1.96133. r2 q 720, " " 0.5 → Q·H 360 → 0.98067; eta 1 → 0.98067,
0.98067. Q sütunundaki `x` ve boş, Shaft_kW'daki boş ve `abc`, Hydraulic_KW'daki `-` denetlenmez, kopyalanır.
Flow `Q` verilseydi `x` hücresi geçersiz olurdu; burada adı geçen `q`'dur.

## energy-column-without-hours
Sütunlar pompa, q, h, ep, em, energy_kwh (içerik `eski`); motor alanı var, süre yok; ρ 1000, decimals 3.
İki birebir aynı satır P, 36, 10, 0.8, 0.9: P_h = 9806.65 · 360 / 3 600 000 = 0.980665 → 0.981; mil =
1.22583125 → 1.226; çekilen = 0.980665 / 0.72 = 1.36203472… → 1.362. Her satır ayrı yazılır; energy_kwh girdi
sütunu yerinde kalır, ardından üç yeni sütun.

## independent-rows
energy-column-without-hours vektöründeki iki aynı satır; birleştirme ya da toplama yok.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + r for s, r in zip(satirlar, sonuclar)]  # noqa: E731
YENI3 = ["hydraulic_kw", "shaft_kw", "input_kw"]
YENI4 = YENI3 + ["energy_kwh"]


def PP(tablo, ondalik, yogunluk="1000", debi="q", yukseklik="h", pompa="ep", motor=None, saat=None):
    girdi = {"table": tablo, "flow_column": debi, "head_column": yukseklik, "pump_efficiency_column": pompa,
             "density": yogunluk, "decimals": ondalik}
    if motor is not None:
        girdi["motor_efficiency_column"] = motor
    if saat is not None:
        girdi["hours_column"] = saat
    return girdi


N = "9" * 32
BUYUK_Q = "36" + "0" * 30
NB = "98066500000000000000000000000000"
O1C = ["pompa", "q", "h", "etap", "etam", "saat"]
O1R = [["P1", "36", "10", "0.8", "0.9", "10"], ["P2", "120", "25", "0.75", "0.95", "8"]]
O1 = lambda ondalik=3, satirlar=O1R, yogunluk="998.2", sutunlar=O1C: PP(  # noqa: E731
    T(sutunlar, satirlar), ondalik, yogunluk, pompa="etap", motor="etam", saat="saat")
O2C = ["id", "debi", "hm", "eta"]
O2R = [["a", "360", "1", "0.5"], ["b", "0", "12", "0.7"]]
O2 = lambda satirlar=O2R, yogunluk="1000", ondalik=5: PP(  # noqa: E731
    T(O2C, satirlar), ondalik, yogunluk, debi="debi", yukseklik="hm", pompa="eta")
QHT = ["q", "h", "ep", "t"]
QHE = ["q", "h", "ep", "em"]
MOTOR = [["M1", "72", "50", "0.8", "0.9"], ["M2", "180", "40", "0.65", "0.92"]]
SAAT = [["S1", "250", "30", "0.7", "24"], ["S2", "15.5", "62.4", "0.55", "7.5"]]
VERIM = [["360", "1", "1", "1"], ["360", "1", "0.00000001", "1"], ["360", "1", "1", "0.00000001"]]
SIFIR = [["0", "10", "0.5", "5"], ["360", "0", "0.5", "5"], ["360", "1", "0.5", "0"], ["-0", "-0", "0.5", "-0"]]
TAMB = [["360", "1", "0.980665", N + ".4"], [BUYUK_Q, "1000", "1", "1"]]
KESIR = [["360.00000000", "1.00000000", "0.50000000"], ["0.00000001", "36000000", "0.50000000"]]
YARI = [["360", "1", "0.8", "0.5"], ["360.00000001", "1", "0.8", "0.5"], ["359.99999999", "1", "0.8", "0.5"]]
BICIM = [["P1", "36.0", "010", "0.80", "0.900", "10.00"]]
ADC = ["Q", "q", " ", "eta", "Shaft_kW", "Hydraulic_KW"]
ADR = [["x", "360", "1", "0.5", "", ""], ["", "720", "0.5", "1", "abc", "-"]]
ENC = ["pompa", "q", "h", "ep", "em", "energy_kwh"]
ENR = [["P", "36", "10", "0.8", "0.9", "eski"], ["P", "36", "10", "0.8", "0.9", "eski"]]
VEKTORLER = [
    {"id": "motor-and-hours", "case": "typical", "covers": ["motor-and-hours"], "oracle": "motor-and-hours",
     "input": O1(),
     "expected": SONUC(O1C + YENI4, EK(O1R, [["0.979", "1.224", "1.360", "13.596"],
                                            ["8.157", "10.877", "11.449", "91.593"]]))},
    {"id": "pump-only", "case": "typical", "covers": ["half-up-tie", "pump-only"], "oracle": "pump-only",
     "input": O2(),
     "expected": SONUC(O2C + YENI3, EK(O2R, [["0.98067", "1.96133", "1.96133"],
                                            ["0.00000", "0.00000", "0.00000"]]))},
    {"id": "motor-only", "case": "typical", "covers": ["motor-only"], "oracle": "motor-only",
     "input": PP(T(["pompa"] + QHE, MOTOR), 2, motor="em"),
     "expected": SONUC(["pompa"] + QHE + YENI3, EK(MOTOR, [["9.81", "12.26", "13.62"], ["19.61", "30.17", "32.80"]]))},
    {"id": "hours-only", "case": "typical", "covers": ["hours-only"], "oracle": "hours-only",
     "input": PP(T(["id"] + QHT, SAAT), 3, "1025", saat="t"),
     "expected": SONUC(["id"] + QHT + YENI4, EK(SAAT, [["20.941", "29.916", "29.916", "717.987"],
                                                       ["2.701", "4.910", "4.910", "36.826"]]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": O1(0), "expected": SONUC(O1C + YENI4, EK(O1R, [["1", "1", "1", "14"], ["8", "11", "11", "92"]]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": O1(8),
     "expected": SONUC(O1C + YENI4, EK(O1R, [["0.97889980", "1.22362475", "1.35958306", "13.59583060"],
                                            ["8.15749836", "10.87666448", "11.44912050", "91.59296402"]]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme", "input": O1(9)},
    {"id": "efficiency-one-and-tiny", "case": "boundary", "covers": ["efficiency-range"],
     "oracle": "efficiency-range", "input": PP(T(QHE, VERIM), 2, motor="em"),
     "expected": SONUC(QHE + YENI3, EK(VERIM, [["0.98", "0.98", "0.98"], ["0.98", "98066500.00", "98066500.00"],
                                              ["0.98", "0.98", "98066500.00"]]))},
    {"id": "pump-efficiency-zero", "case": "invalid", "covers": ["efficiency-range"], "oracle": "sozlesme",
     "input": O1(satirlar=[O1R[0], ["P2", "120", "25", "0", "0.95", "8"]])},
    {"id": "pump-efficiency-above-one", "case": "invalid", "covers": ["efficiency-range"], "oracle": "sozlesme",
     "input": O1(satirlar=[["P1", "36", "10", "1.00000001", "0.9", "10"]])},
    {"id": "pump-efficiency-percent", "case": "invalid", "covers": ["efficiency-range"], "oracle": "sozlesme",
     "input": O1(satirlar=[["P1", "36", "10", "80", "0.9", "10"]])},
    {"id": "motor-efficiency-negative-zero", "case": "invalid", "covers": ["efficiency-range"], "oracle": "sozlesme",
     "input": O1(satirlar=[["P1", "36", "10", "0.8", "-0", "10"]])},
    {"id": "motor-efficiency-above-one", "case": "invalid", "covers": ["efficiency-range"], "oracle": "sozlesme",
     "input": O1(satirlar=[O1R[0], ["P2", "120", "25", "0.75", "1.00000001", "8"]])},
    {"id": "motor-efficiency-empty", "case": "invalid", "covers": ["efficiency-range"], "oracle": "sozlesme",
     "input": O1(satirlar=[["P1", "36", "10", "0.8", "", "10"]])},
    {"id": "motor-column-null", "case": "invalid", "covers": ["efficiency-range"], "oracle": "sozlesme",
     "input": {**O2(), "motor_efficiency_column": None}},
    {"id": "density-tiny", "case": "boundary", "covers": ["density-positive"], "oracle": "density-positive",
     "input": PP(T(["q", "h", "ep"], [["3600000", "1000000", "1"]]), 8, "0.00000001"),
     "expected": SONUC(["q", "h", "ep"] + YENI3, [["3600000", "1000000", "1", "0.09806650", "0.09806650",
                                                  "0.09806650"]])},
    {"id": "density-zero", "case": "invalid", "covers": ["density-positive"], "oracle": "sozlesme",
     "input": O1(yogunluk="0")},
    {"id": "density-number", "case": "invalid", "covers": ["density-positive"], "oracle": "sozlesme",
     "input": {**O1(), "density": 998.2}},
    {"id": "density-missing", "case": "invalid", "covers": ["density-positive"], "oracle": "sozlesme",
     "input": {k: v for k, v in O1().items() if k != "density"}},
    {"id": "zero-values", "case": "boundary", "covers": ["negative-zero", "zero-values"], "oracle": "zero-values",
     "input": PP(T(QHT, SIFIR), 3, saat="t"),
     "expected": SONUC(QHT + YENI4, EK(SIFIR, [["0.000"] * 4, ["0.000"] * 4, ["0.981", "1.961", "1.961", "0.000"],
                                              ["0.000"] * 4]))},
    {"id": "flow-negative", "case": "invalid", "covers": ["zero-values"], "oracle": "sozlesme",
     "input": O1(satirlar=[["P1", "-0.00000001", "10", "0.8", "0.9", "10"]])},
    {"id": "hours-negative", "case": "invalid", "covers": ["zero-values"], "oracle": "sozlesme",
     "input": O1(satirlar=[O1R[0], ["P2", "120", "25", "0.75", "0.95", "-0.00000001"]])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": PP(T(QHT, TAMB), 0, saat="t"),
     "expected": SONUC(QHT + YENI4, EK(TAMB, [["1", "1", "1", N], [NB, NB, NB, NB]]))},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": PP(T(QHT, [[BUYUK_Q, "10000", "1", "1"]]), 0, saat="t")},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": PP(T(QHT, [["360", "1", "0.980665", N + ".5"]]), 0, saat="t")},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max", "half-up-tie"],
     "oracle": "fraction-digits-max", "input": PP(T(["q", "h", "ep"], KESIR), 8),
     "expected": SONUC(["q", "h", "ep"] + YENI3, EK(KESIR, [["0.98066500", "1.96133000", "1.96133000"],
                                                           ["0.00098067", "0.00196133", "0.00196133"]]))},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": PP(T(["q", "h", "ep"], [["360.000000001", "1", "0.5"]]), 8)},
    {"id": "no-rows-pump-only", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": O2(satirlar=[]), "expected": SONUC(O2C + YENI3, [])},
    {"id": "no-rows-motor-and-hours", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": PP(T(["p", "q", "h", "ep", "em", "t"], []), 2, motor="em", saat="t"),
     "expected": SONUC(["p", "q", "h", "ep", "em", "t"] + YENI4, [])},
    {"id": "no-rows-new-name-in-table", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": PP(T(["q", "h", "ep", "input_kw"], []), 2)},
    {"id": "no-rows-density-negative-zero", "case": "invalid", "covers": ["density-positive", "no-rows"],
     "oracle": "sozlesme", "input": O2(satirlar=[], yogunluk="-0")},
    # uçlar
    {"id": "ties-and-near-ties", "case": "edge", "covers": ["half-up-tie", "not-a-tie"], "oracle": "half-up-tie",
     "input": PP(T(QHT, YARI), 7, saat="t"),
     "expected": SONUC(QHT + YENI4, EK(YARI, [["0.9806650", "1.2258313", "1.2258313", "0.6129156"],
                                             ["0.9806650", "1.2258313", "1.2258313", "0.6129156"],
                                             ["0.9806650", "1.2258312", "1.2258312", "0.6129156"]]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": O1(satirlar=BICIM, yogunluk="0998.20"),
     "expected": SONUC(O1C + YENI4, EK(BICIM, [["0.979", "1.224", "1.360", "13.596"]]))},
    {"id": "exact-chain", "case": "edge", "covers": ["exact-chain"], "oracle": "exact-chain",
     "input": PP(T(["q", "h", "ep", "em", "t"], [["1", "1", "0.1", "0.1", "100"]]), 2, motor="em", saat="t"),
     "expected": SONUC(["q", "h", "ep", "em", "t"] + YENI4,
                       [["1", "1", "0.1", "0.1", "100", "0.00", "0.03", "0.27", "27.24"]])},
    {"id": "name-matching", "case": "edge", "covers": ["name-matching"], "oracle": "name-matching",
     "input": PP(T(ADC, ADR), 5, yukseklik=" ", pompa="eta"),
     "expected": SONUC(ADC + YENI3, EK(ADR, [["0.98067", "1.96133", "1.96133"], ["0.98067", "0.98067", "0.98067"]]))},
    {"id": "energy-column-without-hours", "case": "edge", "covers": ["energy-column-without-hours",
                                                                     "independent-rows"],
     "oracle": "energy-column-without-hours", "input": PP(T(ENC, ENR), 3, motor="em"),
     "expected": SONUC(ENC + YENI3, EK(ENR, [["0.981", "1.226", "1.362"], ["0.981", "1.226", "1.362"]]))},
    # alanlar ve önkoşullar
    {"id": "hours-same-as-flow", "case": "invalid", "oracle": "sozlesme",
     "input": PP(T(O1C, O1R), 3, "998.2", pompa="etap", motor="etam", saat="q")},
    {"id": "energy-name-in-table-with-hours", "case": "invalid", "oracle": "sozlesme",
     "input": PP(T(QHT + ["energy_kwh"], [["360", "1", "0.5", "2", "x"]]), 3, saat="t")},
    {"id": "gravity-field", "case": "invalid", "oracle": "sozlesme", "input": {**O1(), "gravity": "9.81"}},
    {"id": "cell-leading-space", "case": "invalid", "oracle": "sozlesme",
     "input": O1(satirlar=[["P1", " 36", "10", "0.8", "0.9", "10"]])},
]
