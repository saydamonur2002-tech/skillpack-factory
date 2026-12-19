from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "ifrs16-lease-liability"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Discount per-period lease payments at a periodic rate to the initial lease liability and append "
            "opening, interest, closing and discount factor columns as an exact amortization table. Use it for "
            "lease liability schedules.")
GOVDE = (
    "Dönem dönem verilmiş kira ödemelerini dönemlik iskonto oranıyla bugüne indirerek başlangıç kira "
    "yükümlülüğünü (L0) bulur ve tabloya `opening_column`, `interest_column`, `closing_column`, "
    "`discount_factor_column` adlı dört sütunu bu sırayla, girdi sütunlarının ardına ekler. Girdi sütunları, "
    "hücreleri ve satır sırası değişmez. Bu beceri muhasebe, denetim, vergi ya da hukuki görüş değildir; yalnız "
    "verilen ödeme ve oranla aritmetik yapar.\n\n"
    "Girdi: `table`, `period_column`, `payment_column`, `period_rate` (ondalık metin), `timing` (`end` ya da "
    "`start`), dört yeni sütun adı, `decimals` (0–8) ve `factor_decimals` (1–8) JSON tam sayıları; on bir alanın "
    "hepsi zorunludur, başka alan yoktur.\n\n"
    "- Bir satır bir dönemdir. i. satırın dönem hücresi tam olarak `i` metnidir (`^[1-9][0-9]*$`, 1–600); bu "
    "yüzden tablo en çok 600 satırdır.\n"
    "- Ödeme hücreleri ve `period_rate` ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` "
    "sıfırdır). Ödeme ≥ 0; oran r dönemliktir ve 0 ≤ r ≤ 1. Yıllık oran çevirmesi yapılmaz.\n"
    "- v = 1/(1+r). `end`: L0 = Σ p_t × v^t; `start`: L0 = Σ p_t × v^(t−1).\n"
    "- İtfa: açılış_1 = L0, açılış_(t+1) = kapanış_t. `end`: faiz = açılış × r, kapanış = açılış + faiz − ödeme. "
    "`start`: faiz = (açılış − ödeme) × r, kapanış = açılış − ödeme + faiz. İskonto faktörü `end` için v^t, "
    "`start` için v^(t−1).\n"
    "- Hesap kesin kesirle yapılır; ara yuvarlama yoktur. Açılış, faiz ve kapanış her biri kendi kesin değerinden "
    "`decimals` basamağına, faktör `factor_decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır "
    "ve tam o kadar basamakla yazılır (`decimals` 0 ise nokta yok). Yazılmış kalemlerden yeniden toplama yapılmaz; "
    "son kapanış `0`, `0.00` … biçiminde yazılır; `-0` yazılmaz.\n\n"
    "Önkoşullar: adlar boş olmayan dizgilerdir ve birebir (harf duyarlı, kırpmasız) karşılaştırılır. "
    "`period_column` ile `payment_column` tabloda vardır ve farklıdır; dört yeni ad tabloda yoktur ve birbirinden "
    "farklıdır. Adı geçmeyen sütunların hücreleri denetlenmez. Alanlar satır olmasa da doğrulanır. Yazılacak bir "
    "değer 32 tam basamağı aşarsa bütün girdi geçersizdir. Kurala uymayan tek bir hücre bütün girdiyi "
    "INVALID_INPUT yapar. Satırsız tablo: dört yeni sütun adı eklenir, `rows` boş.\n\n"
    "Kapsam dışı: kullanım hakkı varlığı, başlangıç doğrudan maliyetleri, teşvikler, değişken ya da endeksli kira, "
    "yeniden ölçüm, muafiyetler, vergi, kur, gün sayımı ve tarih hesabı, yıllık orandan dönemlik orana çevirme.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "period_column", "payment_column", "period_rate", "timing", "opening_column",
                 "interest_column", "closing_column", "discount_factor_column", "decimals", "factor_decimals"],
    "description": "Ödeme planı tablosu, dönem ve ödeme sütunları, dönemlik oran, ödeme zamanı, dört yeni sütun "
                   "adı ve tutar ile faktör kesir basamakları.",
    "properties": {
        "table": TABLO, "period_column": SUTUN_ADI, "payment_column": SUTUN_ADI,
        "period_rate": {"type": "string", "pattern": ONDALIK},
        "timing": {"enum": ["end", "start"]},
        "opening_column": SUTUN_ADI, "interest_column": SUTUN_ADI, "closing_column": SUTUN_ADI,
        "discount_factor_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "factor_decimals": {"type": "integer", "minimum": 1, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["timing-end", "timing-start"]
SINIRLAR = ["decimals-range", "factor-decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows",
            "non-negative-payment", "period-count", "rate-range"]
UCLAR = ["equal-decimal-forms", "exact-names", "factor-half-up-tie", "half-up-tie", "period-sequence",
         "rounding-drift", "zero-payments"]
KAPSAM = {
    "timing-end": "Dönem sonu ödeme (sözleşme Örnek 1, %25 oranla sıfır ödemeli ara dönem): faktör v^t.",
    "timing-start": "Dönem başı ödeme (sözleşme Örnek 2, %3 ve %25 oran): faiz ödeme düşüldükten sonra işler; "
                    "faktör dönem 1'de tam 1.",
    "rate-range": "Oran `0`, `1` ve `1.00000000` geçerli; `1.00000001`, `-0.00000001` ve JSON sayısı INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "factor-decimals-range": "`factor_decimals` 1 ve 8 geçerli; 0 (satırsız tabloda da) ve 9 INVALID_INPUT.",
    "period-count": "600 satır (dönem 1–600) geçerli; 601 satır INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız dört sütun adı eklenir; alanlar yine doğrulanır.",
    "non-negative-payment": "Ödeme `0`, `-0`, `0.000` geçerli; `-0.00000001` ve boş hücre INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı yazılan değer geçerli; toplamla ya da `half_up` yuvarlamayla 33 basamak "
                          "INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı ödeme ve oran kesin işlenir; 9 kesir basamaklı ödeme INVALID_INPUT.",
    "half-up-tie": "Tutar tam yarıda sıfırdan uzağa: 12.345 → 12.35 (sözleşme Örnek 3).",
    "factor-half-up-tie": "Faktör tam yarıda yukarı: r = 1 için 0.25 → 0.3.",
    "rounding-drift": "Yazılmış açılış + faiz − ödeme ile yazılmış kapanış son basamakta bir birim ayrılabilir; "
                      "kapanış ile sonraki açılış her zaman aynı.",
    "zero-payments": "Bütün ödemeler sıfırken bütün tutarlar sıfır; faktörler yine yazılır; `-0` hücre aynen kalır.",
    "equal-decimal-forms": "`0100`, `100.00` ödemeleri ve `0.10` oran sayısal değeriyle işlenir; hücreler aynen "
                           "kalır.",
    "exact-names": "Adlar harf duyarlı: `donem`/`Donem`, `odeme`/`Odeme`, `Faiz`/`faiz` ayrı; `\" \"` ve `\"  \"` "
                   "ayrı adlar; adı geçmeyen sütunların hücreleri denetlenmeden kopyalanır.",
    "period-sequence": "Dönem sütunu ödeme sütunundan sonra gelebilir; dönem i. satırda tam `i`: atlanan, yinelenen, "
                       "0'dan başlayan ya da `01` yazılan dönem INVALID_INPUT.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "period-skipped"
OGRETI = ("Başlangıç kira yükümlülüğü, ödemelerin dönemlik oranla bugüne indirilmiş toplamıdır: her ödeme v = "
          "1/(1+r) faktörünün dönem sayısı kadar kuvvetiyle çarpılır (dönem başı ödemede bir eksik kuvvet). İtfa "
          "tablosunda faiz kalan bakiyeye işler, ödeme bakiyeden düşülür ve son kapanış kesin olarak sıfırdır. "
          "Hesap kesin kesirle yapılır, her yazılan değer kendi kesin değerinden bir kez `half_up` ile yuvarlanır; "
          "bu yüzden yazılmış kalemler arasında son basamakta bir birim fark olabilir.")
KAYNAK = ("Bugünkü değer ve iskonto faktörü 1/(1+i)^t: ABD hükümeti belgesi OMB Circular A-94 (kamu malı). Dönem "
          "faizinin kalan bakiyeye işletilip ödemenin bakiyeden düşülmesi: 12 CFR Part 1026 Ek J (Regulation Z, "
          "aktüeryal yöntem; kamu malı). Tanımlar kendi sözlerimizle yazıldı; IFRS 16 / TFRS 16 metninden alıntı "
          "yoktur. Beklenen sonuçlar beceri koşusundan önce elle, kesirlerle hesaplandı; yalnız aritmetik denetimi "
          "için ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Sözleşmenin dört "
          "elle hesaplanmış başarı örneği aynen vektördür. Ortak `fabrika/tablo.py` gömülü.")

N = "9" * 32

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. v = 1/(1+r). `end`: L0 = Σ p_t v^t, faiz = açılış × r, kapanış = açılış + faiz − ödeme;
`start`: L0 = Σ p_t v^(t−1), faiz = (açılış − ödeme) × r, kapanış = açılış − ödeme + faiz. Açılış_(t+1) =
kapanış_t (kesin). Her yazılan değer kendi kesin değerinden `half_up` ile yuvarlanır ve tam basamakla yazılır.
Yeni sütunlar girdi sütunlarının ardına: açılış, faiz, kapanış, faktör. Girdi hücreleri aynen kalır.

Varsayımlar ve notlar:
- Sonuç `{"table": {...}}` biçimindedir (sözleşmenin Çıkış bölümü).
- `decimals` ya da `factor_decimals` için JSON `2.0` değeri sözleşmeye göre geçersizdir; ama vectors.json JCS ile
  yazıldığından `2.0` `2` olarak yazılır ve girdi geçerli hâle gelir. Bu yüzden bu durum için vektör yazılmadı;
  yalnız burada not edildi.
- `N` = 32 dokuz (99999999999999999999999999999999).

## contract-example-1
Sözleşme Örnek 1 aynen. r = 0.1, end, decimals 2, factor_decimals 6. v = 10/11.
L0 = 1000 × (13310 + 12100 + 11000 + 10000)/14641 = 46410000/14641 = 3169.865446… → `3169.87`.
S1 faiz 4641000/14641 = 316.986544… → `316.99`; kapanış 3310000/1331 = 2486.851991… → `2486.85`.
Yazılmışlardan 3169.87 + 316.99 − 1000 = 2486.86 olurdu; beklenen `2486.85` (kesin değerden).
S2 açılış `2486.85`; faiz 331000/1331 = 248.685199… → `248.69`; kapanış 2310000/1331 = 1735.537190… → `1735.54`.
S3 faiz 21000/121 = 173.553719… → `173.55`; kapanış 10000/11 = 909.0909… → `909.09`.
S4 faiz 1000/11 = 90.9090… → `90.91`; kapanış 0 → `0.00`.
Faktörler 10/11 → `0.909091`; 100/121 = 0.8264462… → `0.826446`; 1000/1331 = 0.7513148… → `0.751315`;
10000/14641 = 0.6830134… → `0.683013`.

## contract-example-2
Sözleşme Örnek 2 aynen (start). L0 = 1000 × (1331 + 1210 + 1100 + 1000)/1331 = 4641000/1331 = 3486.851991… →
`3486.85`. S1 faiz (4641000/1331 − 1000) × 0.1 = 331000/1331 → `248.69`; kapanış 331000/121 = 2735.537190… →
`2735.54`. S2 faiz 21000/121 → `173.55`; kapanış 21000/11 = 1909.0909… → `1909.09`. S3 faiz 1000/11 → `90.91`;
kapanış 1000 → `1000.00`. S4 faiz 0 → `0.00`; kapanış 0 → `0.00`. Faktörler `1.000000`, `0.909091`, `0.826446`,
`0.751315`.

## contract-example-3
Sözleşme Örnek 3 aynen. r = 0, v = 1. L0 = 2 + 10.345 = 12.345 → tam yarı → `12.35`. S1 faiz `0.00`, kapanış
10.345 → `10.35`. S2 açılış `10.35`, faiz `0.00`, kapanış 0 → `0.00`. Faktörler `1.0`. Ödeme sütunu önce gelir.

## contract-example-4
Sözleşme Örnek 4 aynen: columns [donem, odeme], rows [] → columns [donem, odeme, acilis, faiz, kapanis, iskonto],
rows []. Aynı girdide `factor_decimals` 0 → INVALID_INPUT.

## end-quarter-rate
r = 0.25, end, decimals 2, factor_decimals 3. v = 4/5; v, v², v³ = 0.8, 0.64, 0.512.
Ödemeler 100, 0, 200. L0 = 100 × 0.8 + 0 + 200 × 0.512 = 80 + 102.4 = 182.4.
S1 faiz 182.4 × 0.25 = 45.6; kapanış 182.4 + 45.6 − 100 = 128. S2 faiz 32; kapanış 128 + 32 − 0 = 160.
S3 faiz 40; kapanış 160 + 40 − 200 = 0. `not` sütunu (`a`, boş, `son`) aynen.

## start-quarter-rate
Aynı tablo, start, decimals 1, factor_decimals 2. Faktörler 1, 0.8, 0.64.
L0 = 100 + 0 + 200 × 0.64 = 228. S1 faiz (228 − 100) × 0.25 = 32; kapanış 228 − 100 + 32 = 160.
S2 faiz (160 − 0) × 0.25 = 40; kapanış 200. S3 faiz (200 − 200) × 0.25 = 0; kapanış 0.

## start-three-percent
r = 0.03, start, decimals 4, factor_decimals 8. Sütunlar ay, kira; üç dönem 500. v = 100/103, v² = 10000/10609.
L0 = 500 × (10609 + 10300 + 10000)/10609 = 15454500/10609 = 1456.73484777… → `1456.7348`.
S1 faiz (15454500 − 5304500)/10609 × 0.03 = 304500/10609 = 28.70204543… → `28.7020`; kapanış
10454500/10609 = 101500/103 = 985.43689320… → `985.4369`.
S2 faiz (101500/103 − 500) × 0.03 = 1500/103 = 14.56310679… → `14.5631`; kapanış 51500/103 = 500 → `500.0000`.
S3 faiz 0 → `0.0000`; kapanış 0 → `0.0000`.
Faktörler 1 → `1.00000000`; 100/103 = 0.97087378|64… → `0.97087379`; 10000/10609 = 0.94259590|91… →
`0.94259591`.

## rate-one-end
r = 1, end, decimals 0, factor_decimals 1. v = 1/2. Ödemeler 8, 8, 8. L0 = 4 + 2 + 1 = 7.
S1 faiz 7, kapanış 7 + 7 − 8 = 6. S2 faiz 6, kapanış 4. S3 faiz 4, kapanış 0. Nokta yazılmaz.
Faktörler 0.5 → `0.5`; 0.25 → tam yarı → `0.3`; 0.125 → `0.1`.

## rate-one-start
r = `1.00000000` (= 1), start, decimals 8, factor_decimals 2. Faktörler 1, 0.5, 0.25. Ödemeler 8, 8, 8.
L0 = 8 + 4 + 2 = 14. S1 faiz (14 − 8) × 1 = 6, kapanış 12. S2 faiz 4, kapanış 8. S3 faiz 0, kapanış 0.
Tutarlar 8 kesir basamağıyla (`14.00000000`).

## rows-600
600 satır, dönem t = 1…600, ödeme `1`, r = 0, start, decimals 0, factor_decimals 1. v = 1, L0 = 600.
t. satır: açılış 601 − t, faiz 0, kapanış 600 − t, faktör `1.0`. Son satır `1`, `0`, `0`.

## integer-digits-max
Tek satır ödeme `N.995`, r = 0, end, decimals 3, factor_decimals 1. L0 = N.995 (32 tam basamak) → `N.995`;
faiz `0.000`; kapanış 0 → `0.000`; faktör `1.0`.
Geçersiz: aynı girdi decimals 2 ile `half_up` → N + 1 = 10^32 (33 basamak). Ödemeler N ve 1, r = 0 → L0 = 10^32.

## fraction-digits-max
r = `0.00000001`, end, decimals 8, factor_decimals 8. v = 100000000/100000001. Ödemeler `1.00000001`, `0`.
L0 = 1.00000001 × v = 1 → `1.00000000`. S1 faiz 1 × 0.00000001 → `0.00000001`; kapanış 1 + 0.00000001 −
1.00000001 = 0. S2 açılış, faiz, kapanış 0 → `0.00000000`.
Faktörler v = 0.99999999|000000009… → `0.99999999`; v² = 0.99999998|00000003… → `0.99999998`.

## all-zero-payments
r = 0.1, end, decimals 2, factor_decimals 4. Ödemeler `0`, `-0`, `0.000`. L0 = 0; bütün tutarlar `0.00`
(`-0.00` değil). Faktörler 10/11 = 0.90909… → `0.9091`; 100/121 = 0.826446… → `0.8264`; 1000/1331 = 0.751314… →
`0.7513`. Ödeme hücreleri aynen.

## exact-names
Sütunlar Donem, donem, Odeme, odeme, `" "`; dönem `donem`, ödeme `odeme`; yeni adlar `"  "` (iki boşluk), Faiz,
faiz, iskonto. Donem, Odeme ve `" "` hücreleri (`x`, `abc`, `-`, boş) denetlenmez. r = 0.5, end, decimals 1,
factor_decimals 3. v = 2/3. Ödemeler 9, 9. L0 = 9 × 2/3 + 9 × 4/9 = 6 + 4 = 10.
S1 faiz 5, kapanış 10 + 5 − 9 = 6. S2 faiz 3, kapanış 0. Faktörler 2/3 = 0.6666… → `0.667`; 4/9 = 0.4444… →
`0.444`.

## equal-decimal-forms
Ödemeler `0100`, `100.00` (ikisi de 100), r = `0.10`, start, decimals 2, factor_decimals 2. v = 10/11.
L0 = 100 + 100 × 10/11 = 2100/11 = 190.9090… → `190.91`. S1 faiz (2100/11 − 100) × 0.1 = 100/11 = 9.0909… →
`9.09`; kapanış 1000/11 + 100/11 = 100 → `100.00`. S2 faiz 0 → `0.00`; kapanış 0 → `0.00`.
Faktörler `1.00`, 10/11 = 0.909… → `0.91`.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def B(tablo, oran, zaman, ondalik, faktor, donem="donem", odeme="odeme", acilis="acilis", faiz="faiz",
      kapanis="kapanis", iskonto="iskonto"):
    return {"table": tablo, "period_column": donem, "payment_column": odeme, "period_rate": oran, "timing": zaman,
            "opening_column": acilis, "interest_column": faiz, "closing_column": kapanis,
            "discount_factor_column": iskonto, "decimals": ondalik, "factor_decimals": faktor}


SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, ekler: [s + e for s, e in zip(satirlar, ekler)]  # noqa: E731
DO = ["donem", "odeme"]
YENI = ["acilis", "faiz", "kapanis", "iskonto"]
DOA = ["donem", "odeme", "aciklama"]
ORNEK1 = [["1", "1000", "ilk"], ["2", "1000", ""], ["3", "1000", "x"], ["4", "1000", ""]]
ORNEK3 = [["2", "1"], ["10.345", "2"]]
CEYREK = [["1", "100", "a"], ["2", "0", ""], ["3", "200", "son"]]
KIRA = [["1", "500"], ["2", "500"], ["3", "500"]]
SEKIZ = [["1", "8"], ["2", "8"], ["3", "8"]]
ALTIYUZ = [[str(t), "1"] for t in range(1, 601)]
SIFIR = [["1", "0"], ["2", "-0"], ["3", "0.000"]]
ADLAR = [["x", "1", "abc", "9", "-"], ["", "2", "", "9", ""]]
BICIM = [["1", "0100"], ["2", "100.00"]]
O1 = lambda **k: B(T(DOA, ORNEK1), "0.1", "end", 2, 6, **k)  # noqa: E731
O1T = lambda satirlar: B(T(DOA, satirlar), "0.1", "end", 2, 6)  # noqa: E731

VEKTORLER = [
    {"id": "contract-example-1", "case": "typical", "covers": ["rounding-drift", "timing-end"],
     "oracle": "contract-example-1", "input": O1(),
     "expected": SONUC(DOA + YENI, EK(ORNEK1, [["3169.87", "316.99", "2486.85", "0.909091"],
                                              ["2486.85", "248.69", "1735.54", "0.826446"],
                                              ["1735.54", "173.55", "909.09", "0.751315"],
                                              ["909.09", "90.91", "0.00", "0.683013"]]))},
    {"id": "contract-example-2", "case": "typical", "covers": ["timing-start"], "oracle": "contract-example-2",
     "input": B(T(DOA, ORNEK1), "0.1", "start", 2, 6),
     "expected": SONUC(DOA + YENI, EK(ORNEK1, [["3486.85", "248.69", "2735.54", "1.000000"],
                                              ["2735.54", "173.55", "1909.09", "0.909091"],
                                              ["1909.09", "90.91", "1000.00", "0.826446"],
                                              ["1000.00", "0.00", "0.00", "0.751315"]]))},
    {"id": "contract-example-3", "case": "edge",
     "covers": ["factor-decimals-range", "half-up-tie", "period-sequence", "rate-range", "rounding-drift"],
     "oracle": "contract-example-3", "input": B(T(["odeme", "donem"], ORNEK3), "0", "end", 2, 1),
     "expected": SONUC(["odeme", "donem"] + YENI, EK(ORNEK3, [["12.35", "0.00", "10.35", "1.0"],
                                                             ["10.35", "0.00", "0.00", "1.0"]]))},
    {"id": "contract-example-4", "case": "boundary", "covers": ["no-rows"], "oracle": "contract-example-4",
     "input": B(T(DO, []), "0.1", "end", 2, 6), "expected": SONUC(DO + YENI, [])},
    {"id": "end-quarter-rate", "case": "typical", "covers": ["timing-end", "zero-payments"],
     "oracle": "end-quarter-rate", "input": B(T(["donem", "odeme", "not"], CEYREK), "0.25", "end", 2, 3),
     "expected": SONUC(["donem", "odeme", "not"] + YENI, EK(CEYREK, [["182.40", "45.60", "128.00", "0.800"],
                                                                    ["128.00", "32.00", "160.00", "0.640"],
                                                                    ["160.00", "40.00", "0.00", "0.512"]]))},
    {"id": "start-quarter-rate", "case": "typical", "covers": ["timing-start", "zero-payments"],
     "oracle": "start-quarter-rate", "input": B(T(["donem", "odeme", "not"], CEYREK), "0.25", "start", 1, 2),
     "expected": SONUC(["donem", "odeme", "not"] + YENI, EK(CEYREK, [["228.0", "32.0", "160.0", "1.00"],
                                                                    ["160.0", "40.0", "200.0", "0.80"],
                                                                    ["200.0", "0.0", "0.0", "0.64"]]))},
    {"id": "start-three-percent", "case": "typical", "covers": ["factor-decimals-range", "timing-start"],
     "oracle": "start-three-percent",
     "input": B(T(["ay", "kira"], KIRA), "0.03", "start", 4, 8, donem="ay", odeme="kira"),
     "expected": SONUC(["ay", "kira"] + YENI, EK(KIRA, [["1456.7348", "28.7020", "985.4369", "1.00000000"],
                                                       ["985.4369", "14.5631", "500.0000", "0.97087379"],
                                                       ["500.0000", "0.0000", "0.0000", "0.94259591"]]))},
    # sınırlar
    {"id": "rate-one-end", "case": "boundary",
     "covers": ["decimals-range", "factor-decimals-range", "factor-half-up-tie", "rate-range", "timing-end"],
     "oracle": "rate-one-end", "input": B(T(DO, SEKIZ), "1", "end", 0, 1),
     "expected": SONUC(DO + YENI, EK(SEKIZ, [["7", "7", "6", "0.5"], ["6", "6", "4", "0.3"],
                                            ["4", "4", "0", "0.1"]]))},
    {"id": "rate-one-start", "case": "boundary", "covers": ["decimals-range", "rate-range", "timing-start"],
     "oracle": "rate-one-start", "input": B(T(DO, SEKIZ), "1.00000000", "start", 8, 2),
     "expected": SONUC(DO + YENI, EK(SEKIZ, [["14.00000000", "6.00000000", "12.00000000", "1.00"],
                                            ["12.00000000", "4.00000000", "8.00000000", "0.50"],
                                            ["8.00000000", "0.00000000", "0.00000000", "0.25"]]))},
    {"id": "rows-600", "case": "boundary", "covers": ["period-count", "period-sequence"], "oracle": "rows-600",
     "input": B(T(DO, ALTIYUZ), "0", "start", 0, 1),
     "expected": SONUC(DO + YENI, [[str(t), "1", str(601 - t), "0", str(600 - t), "1.0"] for t in range(1, 601)])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": B(T(DO, [["1", N + ".995"]]), "0", "end", 3, 1),
     "expected": SONUC(DO + YENI, [["1", N + ".995", N + ".995", "0.000", "0.000", "1.0"]])},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["factor-decimals-range", "fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": B(T(DO, [["1", "1.00000001"], ["2", "0"]]), "0.00000001", "end", 8, 8),
     "expected": SONUC(DO + YENI, [["1", "1.00000001", "1.00000000", "0.00000001", "0.00000000", "0.99999999"],
                                   ["2", "0", "0.00000000", "0.00000000", "0.00000000", "0.99999998"]])},
    {"id": "all-zero-payments", "case": "boundary", "covers": ["non-negative-payment", "zero-payments"],
     "oracle": "all-zero-payments", "input": B(T(DO, SIFIR), "0.1", "end", 2, 4),
     "expected": SONUC(DO + YENI, EK(SIFIR, [["0.00", "0.00", "0.00", "0.9091"], ["0.00", "0.00", "0.00", "0.8264"],
                                            ["0.00", "0.00", "0.00", "0.7513"]]))},
    # uçlar
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": B(T(["Donem", "donem", "Odeme", "odeme", " "], ADLAR), "0.5", "end", 1, 3,
                acilis="  ", faiz="Faiz", kapanis="faiz", iskonto="iskonto"),
     "expected": SONUC(["Donem", "donem", "Odeme", "odeme", " ", "  ", "Faiz", "faiz", "iskonto"],
                       EK(ADLAR, [["10.0", "5.0", "6.0", "0.667"], ["6.0", "3.0", "0.0", "0.444"]]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": B(T(DO, BICIM), "0.10", "start", 2, 2),
     "expected": SONUC(DO + YENI, EK(BICIM, [["190.91", "9.09", "100.00", "1.00"],
                                            ["100.00", "0.00", "0.00", "0.91"]]))},
    # geçersiz: sınırların hemen dışı
    {"id": "period-skipped", "case": "invalid", "covers": ["period-sequence"], "oracle": "sozlesme",
     "input": O1T([["1", "1000", "ilk"], ["2", "1000", ""], ["4", "1000", "x"], ["5", "1000", ""]])},
    {"id": "period-duplicate", "case": "invalid", "covers": ["period-sequence"], "oracle": "sozlesme",
     "input": O1T([["1", "1000", "ilk"], ["1", "1000", ""], ["2", "1000", "x"], ["3", "1000", ""]])},
    {"id": "period-starts-zero", "case": "invalid", "covers": ["period-sequence"], "oracle": "sozlesme",
     "input": O1T([["0", "1000", "ilk"], ["1", "1000", ""]])},
    {"id": "period-leading-zero", "case": "invalid", "covers": ["period-sequence"], "oracle": "sozlesme",
     "input": O1T([["01", "1000", "ilk"], ["2", "1000", ""]])},
    {"id": "rows-601", "case": "invalid", "covers": ["period-count"], "oracle": "sozlesme",
     "input": B(T(DO, [[str(t), "1"] for t in range(1, 602)]), "0", "start", 0, 1)},
    {"id": "payment-negative", "case": "invalid", "covers": ["non-negative-payment"], "oracle": "sozlesme",
     "input": B(T(DO, [["1", "10"], ["2", "-0.00000001"]]), "0.1", "end", 2, 6)},
    {"id": "payment-empty", "case": "invalid", "covers": ["non-negative-payment"], "oracle": "sozlesme",
     "input": B(T(DO, [["1", "10"], ["2", ""]]), "0.1", "end", 2, 6)},
    {"id": "payment-fraction-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(T(DO, [["1", "1.000000001"]]), "0.1", "end", 8, 8)},
    {"id": "rate-over-one", "case": "invalid", "covers": ["rate-range"], "oracle": "sozlesme",
     "input": B(T(DO, SEKIZ), "1.00000001", "end", 2, 6)},
    {"id": "rate-negative", "case": "invalid", "covers": ["rate-range"], "oracle": "sozlesme",
     "input": B(T(DO, SEKIZ), "-0.00000001", "end", 2, 6)},
    {"id": "rate-json-number", "case": "invalid", "covers": ["rate-range"], "oracle": "sozlesme",
     "input": B(T(DO, SEKIZ), 0.1, "end", 2, 6)},
    {"id": "timing-capitalized", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(DO, SEKIZ), "0.1", "End", 2, 6)},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(DO, SEKIZ), "0.1", "end", 9, 6)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(DO, SEKIZ), "0.1", "end", -1, 6)},
    {"id": "factor-decimals-zero-no-rows", "case": "invalid", "covers": ["factor-decimals-range", "no-rows"],
     "oracle": "sozlesme", "input": B(T(DO, []), "0.1", "end", 2, 0)},
    {"id": "factor-decimals-nine", "case": "invalid", "covers": ["factor-decimals-range"], "oracle": "sozlesme",
     "input": B(T(DO, SEKIZ), "0.1", "end", 2, 9)},
    {"id": "integer-digits-over-sum", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(DO, [["1", N], ["2", "1"]]), "0", "end", 0, 1)},
    {"id": "integer-digits-over-rounding", "case": "invalid", "covers": ["half-up-tie", "integer-digits-max"],
     "oracle": "sozlesme", "input": B(T(DO, [["1", N + ".995"]]), "0", "end", 2, 1)},
    # geçersiz: adlar ve şema
    {"id": "new-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": O1(acilis="aciklama")},
    {"id": "new-columns-same", "case": "invalid", "oracle": "sozlesme",
     "input": O1(kapanis="faiz")},
    {"id": "payment-column-case", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": B(T(["donem", "Odeme"], [["1", "10"]]), "0.1", "end", 2, 6)},
    {"id": "period-equals-payment", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(DO, [["1", "1"]]), "0.1", "end", 2, 6, odeme="donem")},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in O1().items() if k != "timing"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(DO, []), "0.1", "end", 2, 6), "annual_rate": "0.1"}},
]
