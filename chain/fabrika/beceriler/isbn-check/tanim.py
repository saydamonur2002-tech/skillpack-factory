from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "isbn-check"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Validate the ISBN-10 or ISBN-13 check digit of a column in the shared table and append status, format "
            "and hyphen-free ISBN-13 and ISBN-10 columns. Use it for book list and catalog checks.")
GOVDE = (
    "Her satırda `isbn_column` hücresinin ISBN kontrol hanesini doğrular ve tablonun sonuna sırasıyla "
    "`isbn_status`, `isbn_format`, `isbn13`, `isbn10` sütunlarını ekler. Diğer sütunlar ve satır sırası "
    "değişmez. Kaynak: ISO 2108 ve Uluslararası ISBN Ajansı el kitabındaki kontrol hanesi formülleri. Çıktı resmî "
    "ISBN tahsisi ya da kayıt belgesi değildir; yalnız kontrol hanesinin tuttuğunu gösterir.\n\n"
    "Girdi: `table`, `isbn_column`, `valid_label`, `invalid_label`; dördü de zorunlu, başka alan yok.\n\n"
    "- Hücreden yalnız tire (U+002D) ve boşluk (U+0020) atılır, nerede ve kaç tane olurlarsa olsunlar. Nokta, alt "
    "çizgi, sekme, bölünmez boşluk, uzun tire, `ISBN` öneki, ASCII dışı rakamlar kalır ve hücreyi biçim dışı yapar; "
    "Unicode normalleştirme yok; tire konumları denetlenmez.\n"
    "- Çekirdek tam 10 karakter, ilk 9'u ASCII rakam ve sonuncusu rakam, `X` ya da `x` ise biçim `10`; tam 13 ASCII "
    "rakam ise biçim `13`; aksi hâlde biçim `\"\"`. `X` yalnız ISBN-10'un son hanesinde 10 değerindedir; çıktıda "
    "büyük `X`.\n"
    "- ISBN-10: S = Σ (11 − i) × dᵢ, S mod 11 = 0 ise tutar. ISBN-13: ağırlıklar 1, 3, 1, 3, …; S mod 10 = 0 ve "
    "önek `978` ya da `979` ise geçerli. Tahsis aralıkları denetlenmez.\n"
    "- Geçerli ISBN-10: `isbn13` = `978` + ilk 9 hane + yeniden hesaplanan ISBN-13 hanesi, `isbn10` = çekirdek. "
    "Geçerli 978 ISBN-13: `isbn13` = çekirdek, `isbn10` = 4.–12. haneler + yeniden hesaplanan ISBN-10 hanesi "
    "(10 ise `X`). Geçerli 979 ISBN-13: `isbn10` = `\"\"`. Geçersiz satırda iki normalize sütun boş.\n"
    "- `isbn_status` etiketlerden biri, birebir. `isbn_format` kontrol hanesinden ve önekten bağımsız, yalnız "
    "uzunluk ve karakter kuralına göre. Boş ya da yalnız tire/boşluk hücre `invalid_label` ve biçim `\"\"` alır.\n\n"
    "Önkoşullar: her satır başlık genişliğinde, her hücre JSON dizgisi; `isbn_column` tabloda var (birebir, harf "
    "duyarlı, kırpmasız); dört çıkış adından hiçbiri tabloda yok; etiketler boş olmayan, kırpılmayan ve birbirinden "
    "birebir farklı dizgiler (satır olmasa da). ISBN hücresinin içeriği hiçbir zaman bütün girdiyi geçersiz yapmaz. "
    "Satırsız tablo: dört sütun adı eklenir, `rows` boş.")
ETIKET = {"type": "string", "minLength": 1}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "isbn_column", "valid_label", "invalid_label"],
    "description": "Tablo, ISBN sütununun adı, geçerli ve geçersiz satır etiketleri.",
    "properties": {"table": TABLO, "isbn_column": SUTUN_ADI, "valid_label": ETIKET, "invalid_label": ETIKET},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["isbn10-input", "isbn13-978-input", "isbn13-979-input", "mixed-validity"]
SINIRLAR = ["check-digit-ten", "check-digit-zero", "core-length", "labels", "mod10-check", "mod11-check", "no-rows",
            "prefix", "x-position"]
UCLAR = ["column-name-exact", "duplicate-isbn", "empty-cell", "format-without-check", "label-verbatim",
         "lowercase-x", "other-characters", "other-columns", "separators"]
KAPSAM = {
    "isbn10-input": "Tireli ve boşluklu geçerli ISBN-10'lar: `isbn13` 978 önekiyle yeniden hesaplanır, `isbn10` "
                    "çekirdek.",
    "isbn13-978-input": "Geçerli 978 önekli ISBN-13'ler: `isbn10` 4.–12. hanelerden yeniden hesaplanır (`X` ve `0` "
                        "kontrol haneleri dahil).",
    "isbn13-979-input": "Geçerli 979 önekli ISBN-13'ler: `isbn10` boş.",
    "mixed-validity": "Geçerli ve geçersiz hücreler bir arada: geçersizler satır etiketi alır, girdiyi bozmaz.",
    "core-length": "Çekirdek uzunluğu 10 ve 13 biçimli; 9, 11, 12, 14 biçimsiz.",
    "check-digit-ten": "Kontrol hanesi 10 (`X`): `X` geçerli, aynı yerde `0` ya da `9` geçersiz; 978 ISBN-13'ten "
                       "çevrilen `isbn10` `X` ile biter.",
    "check-digit-zero": "Kontrol hanesi 0: ISBN-10 `0` ile geçerli, `X` ile geçersiz; çevrilen `isbn13` `0` ile "
                        "biter; 978 ISBN-13 `0` ile geçerli, `9` ile geçersiz.",
    "mod11-check": "S mod 11 = 0 geçerli; kontrol hanesi bir eksik, `0` ya da `X` olunca geçersiz, biçim `10`.",
    "mod10-check": "S mod 10 = 0 geçerli; kontrol hanesi bir eksik ya da bir fazla geçersiz, biçim `13`.",
    "prefix": "`978` ve `979` geçerli; mod 10 kontrolü tutan `977` ve `980` önekli numaralar geçersiz, biçim `13`.",
    "x-position": "`X` yalnız 10'uncu konumda; 9'uncu ya da 1'inci konumda ve 13 karakterlik çekirdekte biçimsiz.",
    "labels": "Yalnız harf büyüklüğüyle ayrılan ve yalnız boşluktan oluşan farklı etiketler geçerli; aynı etiketler "
              "(satırsız tabloda da) ve boş etiket INVALID_INPUT.",
    "no-rows": "Satırsız tablo: dört çıkış sütun adı eklenir, `rows` boş.",
    "separators": "Baştaki, sondaki ve art arda tire/boşluk atılır; ISBN hücresi çıktıda olduğu gibi kalır.",
    "other-characters": "Nokta, alt çizgi, sekme, U+00A0, U+2013, `ISBN ` öneki, tam genişlikli ve Arap-Hint "
                        "rakamları atılmaz: biçimsiz, geçersiz.",
    "lowercase-x": "Küçük `x` kontrol hanesi kabul edilir, `isbn10` büyük `X` ile yazılır.",
    "empty-cell": "Boş, yalnız tire ve yalnız boşluk hücreleri biçimsiz ve geçersiz; girdi hatası değil.",
    "duplicate-isbn": "Aynı ISBN birden çok satırda (farklı yazımlarla da) her satırda ayrı işlenir.",
    "format-without-check": "Biçim, kontrol hanesi ve önekten bağımsız yazılır: tutmayan 10 ve 13 haneli numara "
                            "`10`/`13` ve geçersiz.",
    "other-columns": "Adı geçmeyen sütunlardaki her dizgi (boş, boşluklu, sekmeli) birebir kopyalanır.",
    "column-name-exact": "Sütun adı birebir eşleşir: `ISBN` ile `isbn` ayrı; yalnız boşluk olan ad da eşleşir.",
    "label-verbatim": "Baş ve son boşluklu etiketler kırpılmadan yazılır.",
}
ORNEK_GECERLI = "mixed-validity"
ORNEK_GECERSIZ = "isbn-column-case"
OGRETI = ("Hücreden yalnız tire ve boşluk atılır; kalan çekirdeğin uzunluğu ve karakterleri biçimi belirler. "
          "ISBN-10 soldan 10…1 ağırlıklı toplamı 11'e, ISBN-13 1, 3 ağırlıklı toplamı 10'a bölünüyorsa ve ISBN-13 "
          "öneki 978 ya da 979 ise numara geçerlidir. Geçerli numara iki normalize biçime çevrilir; kontrol haneleri "
          "her çeviride yeniden hesaplanır. Hücre içeriği yalnız satırın etiketini değiştirir, girdiyi reddetmez.")
KAYNAK = ("Kontrol hanesi formülleri: ISO 2108 ve Uluslararası ISBN Ajansı kullanıcı el kitabı (ISBN-10 mod 11, "
          "10…1 ağırlık; ISBN-13 mod 10, 1-3 ağırlık; 978 önekli ISBN-13 ile ISBN-10 arasında çeviri). "
          "Vektörlerdeki ISBN'ler uydurmadır. Beklenen sonuçlar beceri koşusundan önce elle, ağırlıklı toplamlar "
          "terim terim yazılarak hesaplandı; ayrıca yalnız aritmetik denetimi için ayrı küçük bir toplam hesabıyla "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. ISBN-10: S₉ = 10·d₁ + 9·d₂ + … + 2·d₉; S = S₉ + d₁₀ (X = 10); S mod 11 = 0 ise tutar;
yeniden hesaplanan hane (11 − S₉ mod 11) mod 11, 10 ise X. ISBN-13: S₁₂ = d₁ + 3·d₂ + d₃ + … + 3·d₁₂ (terimler
aşağıda çarpılmış yazıldı); S = S₁₂ + d₁₃; S mod 10 = 0 ise tutar; yeniden hesaplanan hane (10 − S₁₂ mod 10) mod 10.
Çıkış sütunları her vektörde girdi sütunları + isbn_status, isbn_format, isbn13, isbn10. Etiketler, aksi
yazılmadıkça `geçerli` / `geçersiz`. ISBN'ler uydurmadır.

Varsayımlar (sözleşme açıkça söylemiyor ya da yalnız dolaylı söylüyor):
- Etiketlerin "boş olmayan" kuralı girdi şemasında `minLength: 1` olarak yazıldı.
- Geçersiz satırda `isbn_format` yine çekirdek kuralına göre yazılır (sözleşmede açık: K4, K8).
- Tam sayı alanı olmadığından JSON 2.0 / 2 tuzağı bu becerinin girdisinde yoktur.
- 979-0 (müzik notası ISMN aralığı) için sözleşme özel kural koymaz; bu aralık vektörle sınanmadı.

Ortak hesaplar (vektörlerde tekrar kullanılır):
- 604127389: S₉ = 60 + 0 + 32 + 7 + 12 + 35 + 12 + 24 + 18 = 200; 200 mod 11 = 2 → hane 9. 978604127389:
  S₁₂ = 9 + 21 + 8 + 18 + 0 + 12 + 1 + 6 + 7 + 9 + 8 + 27 = 126 → hane 4 → 9786041273894.
- 739214268: S₉ = 70 + 27 + 72 + 14 + 6 + 20 + 8 + 18 + 16 = 251; mod 11 = 9 → hane 2. 978739214268: S₁₂ = 134 →
  hane 6 → 9787392142686.
- 846213279: S₉ = 80 + 36 + 48 + 14 + 6 + 15 + 8 + 21 + 18 = 246; mod 11 = 4 → hane 7. 978846213279: S₁₂ = 132 →
  hane 8 → 9788462132798.
- 315927648: S₉ = 30 + 9 + 40 + 63 + 12 + 35 + 24 + 12 + 16 = 241; mod 11 = 10 → hane 1. 978315927648: S₁₂ = 131
  → hane 9 → 9783159276489.
- 726149383: S₉ = 70 + 18 + 48 + 7 + 24 + 45 + 12 + 24 + 6 = 254; mod 11 = 1 → hane 10 = X. 978726149383:
  S₁₂ = 9 + 21 + 8 + 21 + 2 + 18 + 1 + 12 + 9 + 9 + 8 + 9 = 127 → hane 3 → 9787261493833.
- 318629477: S₉ = 30 + 9 + 64 + 42 + 12 + 45 + 16 + 21 + 14 = 253 = 23 × 11 → hane 0. 978318629477: S₁₂ = 133 →
  hane 7 → 9783186294777.
- 602718394: S₉ = 60 + 0 + 16 + 49 + 6 + 40 + 12 + 27 + 8 = 218; mod 11 = 9 → hane 2. 978602718394:
  S₁₂ = 9 + 21 + 8 + 18 + 0 + 6 + 7 + 3 + 8 + 9 + 9 + 12 = 110 → hane 0 → 9786027183940.
- 712398642: S₉ = 70 + 9 + 16 + 21 + 54 + 40 + 24 + 12 + 4 = 250; mod 11 = 8 → hane 3. 978712398642:
  S₁₂ = 9 + 21 + 8 + 21 + 1 + 6 + 3 + 27 + 8 + 18 + 4 + 6 = 132 → hane 8 → 9787123986428.
- 438126917: S₉ = 40 + 27 + 64 + 7 + 12 + 30 + 36 + 3 + 14 = 233; mod 11 = 2 → hane 9. 978438126917: S₁₂ = 139 →
  hane 1 → 9784381269171.
- 829347163: S₉ = 80 + 18 + 72 + 21 + 24 + 35 + 4 + 18 + 6 = 278; mod 11 = 3 → hane 8. 978829347163: S₁₂ = 131 →
  hane 9 → 9788293471639.
- 318629472: S₉ = 30 + 9 + 64 + 42 + 12 + 45 + 16 + 21 + 4 = 243; mod 11 = 1 → hane X. 978318629472:
  S₁₂ = 9 + 21 + 8 + 9 + 1 + 24 + 6 + 6 + 9 + 12 + 7 + 6 = 118 → hane 2 → 9783186294722.
- 726149388: S₉ = 70 + 18 + 48 + 7 + 24 + 45 + 12 + 24 + 16 = 264 = 24 × 11 → hane 0. 978726149388: S₁₂ = 142 →
  hane 8 → 9787261493888.
- 934126278: S₉ = 90 + 27 + 32 + 7 + 12 + 30 + 8 + 21 + 16 = 243; mod 11 = 1 → hane X. 978934126278:
  S₁₂ = 9 + 21 + 8 + 27 + 3 + 12 + 1 + 6 + 6 + 6 + 7 + 24 = 130 → hane 0 → 9789341262780.
- 979126483917: S₁₂ = 9 + 21 + 9 + 3 + 2 + 18 + 4 + 24 + 3 + 27 + 1 + 21 = 142 → hane 8.
- 979834716295: S₁₂ = 9 + 21 + 9 + 24 + 3 + 12 + 7 + 3 + 6 + 6 + 9 + 15 = 124 → hane 6.
- 979128937462: S₁₂ = 9 + 21 + 9 + 3 + 2 + 24 + 9 + 9 + 7 + 12 + 6 + 6 = 117 → hane 3.
- 979864213793: S₁₂ = 9 + 21 + 9 + 24 + 6 + 12 + 2 + 3 + 3 + 21 + 9 + 9 = 128 → hane 2.
- 977712398642: S₁₂ = 9 + 21 + 7 + 21 + 1 + 6 + 3 + 27 + 8 + 18 + 4 + 6 = 131 → hane 9.
- 980712398642: S₁₂ = 9 + 24 + 0 + 21 + 1 + 6 + 3 + 27 + 8 + 18 + 4 + 6 = 127 → hane 3.

## isbn10-input
`6-04127-389-9` → 6041273899, S = 200 + 9 = 209 = 19 × 11 → geçerli, 10, 9786041273894, 6041273899.
`739-214268-2` → S = 253 → geçerli, 9787392142686, 7392142682.
`84 621 3279 7` → S = 253 → geçerli, 9788462132798, 8462132797.
`3-15927-648-1` → S = 242 = 22 × 11 → geçerli, 9783159276489, 3159276481.
ISBN hücreleri olduğu gibi kalır.

## isbn13-978-input
`978-7-12398-642-8` → S = 132 + 8 = 140 → geçerli, 13, 9787123986428, isbn10 7123986423.
`978 4 38126 917 1` → S = 140 → geçerli, 9784381269171, 4381269179.
`978-8-29347-163-9` → S = 140 → geçerli, 9788293471639, 8293471638.
`978-3-18629-472-2` → S = 120 → geçerli, 9783186294722, isbn10 318629472X (S₉ mod 11 = 1).
`9787261493888` → S = 150 → geçerli, isbn10 7261493880 (S₉ = 264, mod 11 = 0).

## isbn13-979-input
`979-1-26483-917-8` → S = 150; `979-8-34716-295-6` → S = 130; `979-1-28937-462-3` → S = 120;
`9798642137932` → S = 130. Hepsi geçerli, 13, isbn13 çekirdek, isbn10 boş.

## mixed-validity
M1 `6-04127-389-9` geçerli 10 → 9786041273894 / 6041273899. M2 `978-7-12398-642-8` geçerli 13 → 9787123986428 /
7123986423. M3 `979-8-34716-295-6` geçerli 13 → 9798347162956 / boş. M4 `978-7-12398-642-7`: S = 139 → geçersiz,
biçim 13. M5 `604-127389-8`: S = 208, 208 mod 11 = 10 → geçersiz, biçim 10. M6 `60412738`: 8 karakter → biçimsiz.
M7 `ISBN-6041273899`: tire atılınca `ISBN6041273899` (14 karakter, harf) → biçimsiz. M8 boş → biçimsiz.

## core-length
`726149383` (9) → biçimsiz. `726149383X` (10) → geçerli → 9787261493833 / 726149383X. `97872614938` (11) →
biçimsiz. `978726149383` (12) → biçimsiz. `9787261493833` (13) → S = 127 + 3 = 130 → geçerli → isbn10
726149383X. `97872614938330` (14) → biçimsiz.

## check-digit-ten
`726149383X` → S = 254 + 10 = 264 = 24 × 11 → geçerli. `7261493830` → S = 254, mod 11 = 1 → geçersiz, 10.
`7261493839` → S = 263, mod 11 = 10 → geçersiz, 10. `9783186294722` → geçerli, isbn10 318629472X.

## check-digit-zero
`3186294770` → S = 253 → geçerli → 9783186294777 / 3186294770. `318629477X` → S = 263 → geçersiz, 10.
`6027183942` → S = 220 = 20 × 11 → geçerli → isbn13 9786027183940 (S₁₂ = 110, hane 0).
`9789341262780` → S = 130 → geçerli → isbn10 934126278X. `9789341262789` → S = 139 → geçersiz, 13.

## mod11-check
S₉(604127389) = 200. Son hane 9: 209 → geçerli. 8: 208 mod 11 = 10 → geçersiz. 0: 200 mod 11 = 2 → geçersiz.
X: 210 mod 11 = 1 → geçersiz. Geçersizlerin biçimi 10.

## mod10-check
S₁₂(978712398642) = 132: son hane 8 → 140 geçerli; 7 → 139 geçersiz; 9 → 141 geçersiz.
S₁₂(979126483917) = 142: 8 → 150 geçerli; 9 → 151 geçersiz. Geçersizlerin biçimi 13.

## prefix
`9787123986428` geçerli; `9791264839178` geçerli (isbn10 boş). `9777123986429`: S = 131 + 9 = 140 → mod 10 tutar
ama önek 977 → geçersiz, 13. `9807123986423`: S = 127 + 3 = 130 → tutar ama önek 980 → geçersiz, 13.

## x-position
`726149383X` → geçerli. `72614938X3` (X 9'uncu konumda) → biçimsiz. `X261493833` (X 1'inci konumda) → biçimsiz.
`978726149383X` (13 karakter, X içerir) → biçimsiz.

## labels
Etiketler `Gecerli` / `gecerli` (birebir farklı) → geçerli girdi: `726149383X` → `Gecerli`, `7261493830` →
`gecerli`. Etiketler ` ` (bir boşluk) / `  ` (iki boşluk) → geçerli girdi, aynı satırlar ` ` ve `  ` alır.
İki etiket `geçerli` / `geçerli` → INVALID_INPUT (satırlı ve satırsız). `invalid_label` `""` → INVALID_INPUT.

## no-rows
columns [kod, isbn], rows [] → columns [kod, isbn, isbn_status, isbn_format, isbn13, isbn10], rows [].

## separators
`--726149383X--` → 726149383X geçerli. `  9787261493833  ` → geçerli. `9-7-8-7-2-6-1-4-9-3-8-3-3` → geçerli.
`978--726  149383--3` → 9787261493833 geçerli. ` - 3186294770 - ` → 3186294770 geçerli → 9783186294777.
ISBN hücreleri tire ve boşluklarıyla olduğu gibi kalır.

## other-characters
Her hücre 9787261493833 rakamlarını taşır ama atılmayan bir karakterle: `978.7261493833`, `978_7261493833`,
sekme, U+00A0, U+2013 ayraçlı (14 karakter); `ISBN 9787261493833` (boşluk atılınca `ISBN9787261493833`, 17
karakter); tam genişlikli rakamlar (U+FF10–U+FF19, 13 karakter ama ASCII değil); Arap-Hint rakamları (U+0660–U+0669).
Hepsi biçimsiz, geçersiz, normalize sütunlar boş.

## lowercase-x
`726149383x` → geçerli → 9787261493833 / 726149383X. `3-18629-472-x` → S = 243 + 10 = 253 → geçerli →
9783186294722 / 318629472X.

## empty-cell
`""`, `-`, ` `, `- -`, `--  --` → çekirdek boş → biçimsiz, geçersiz.

## duplicate-isbn
`9787123986428`, `7123986423` (S = 250 + 3 = 253), `978-7-12398-642-8`, `9787123986428` → dört satır da geçerli,
hepsinde 9787123986428 / 7123986423; ISBN-10 satırının biçimi 10, diğerleri 13. Satır silinmez.

## format-without-check
`9787123986427` → 13, geçersiz. `6041273898` → 10, geçersiz. `9777123986429` → 13, geçersiz. `978712398642` →
12 karakter, biçimsiz.

## other-columns
not ve bos sütunlarındaki `  iki boşluk  `, `""`, `ç\\tğ` (sekmeli), `-` birebir kopyalanır; ISBN sütunu ortada.
`726149383X` geçerli; `x` biçimsiz.

## column-name-exact
columns [ISBN, isbn, ` `]; isbn_column ` ` → üçüncü sütun `9787123986428` geçerli (ilk iki sütun okunmaz:
`9787123986427` geçersiz olurdu). İkinci vektör: columns [ISBN, isbn], isbn_column `ISBN` → `9787123986428`
geçerli; `isbn` sütunundaki `9787123986427` okunmaz.

## label-verbatim
Etiketler ` evet ` ve `hayır ` kırpılmadan: `726149383X` → ` evet `; `7261493839` → `hayır `.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
EKLER = ["isbn_status", "isbn_format", "isbn13", "isbn10"]
GE, GZ = "geçerli", "geçersiz"


def IS(sutunlar, satirlar, sutun="isbn", gecerli=GE, gecersiz=GZ):
    return {"table": T(sutunlar, satirlar), "isbn_column": sutun, "valid_label": gecerli,
            "invalid_label": gecersiz}


def SONUC(sutunlar, satirlar):
    return {"table": T(sutunlar + EKLER, satirlar)}


def EK(satirlar, sonuclar):
    return [s + list(r) for s, r in zip(satirlar, sonuclar)]


def TEK(hucreler):
    return [[h] for h in hucreler]


def V(fmt, i13, i10, etiket=GE):
    return (etiket, fmt, i13, i10)


BOZUK = lambda fmt="", etiket=GZ: (etiket, fmt, "", "")  # noqa: E731
KI = ["kod", "isbn"]
I1 = ["isbn"]
ISBN10 = [["A1", "6-04127-389-9"], ["A2", "739-214268-2"], ["A3", "84 621 3279 7"], ["A4", "3-15927-648-1"]]
ISBN978 = [["B1", "978-7-12398-642-8"], ["B2", "978 4 38126 917 1"], ["B3", "978-8-29347-163-9"],
           ["B4", "978-3-18629-472-2"], ["B5", "9787261493888"]]
ISBN979 = [["C1", "979-1-26483-917-8"], ["C2", "979-8-34716-295-6"], ["C3", "979-1-28937-462-3"],
           ["C4", "9798642137932"]]
KARISIK = [["M1", "6-04127-389-9"], ["M2", "978-7-12398-642-8"], ["M3", "979-8-34716-295-6"],
           ["M4", "978-7-12398-642-7"], ["M5", "604-127389-8"], ["M6", "60412738"], ["M7", "ISBN-6041273899"],
           ["M8", ""]]
TAM_GENIS = "".join(chr(0xFF10 + int(c)) for c in "9787261493833")
ARAP_HINT = "".join(chr(0x0660 + int(c)) for c in "9787261493833")
DIGER = ["978.7261493833", "978_7261493833", "978\t7261493833", "978\u00a07261493833", "978\u20137261493833",
         "ISBN 9787261493833", TAM_GENIS, ARAP_HINT]
AYRAC = ["--726149383X--", "  9787261493833  ", "9-7-8-7-2-6-1-4-9-3-8-3-3", "978--726  149383--3",
         " - 3186294770 - "]
BOS = ["", "-", " ", "- -", "--  --"]
X10 = V("10", "9787261493833", "726149383X")
X13 = V("13", "9787261493833", "726149383X")
A13 = V("13", "9787123986428", "7123986423")
VEKTORLER = [
    {"id": "isbn10-input", "case": "typical", "covers": ["isbn10-input"], "oracle": "isbn10-input",
     "input": IS(KI, ISBN10),
     "expected": SONUC(KI, EK(ISBN10, [V("10", "9786041273894", "6041273899"),
                                       V("10", "9787392142686", "7392142682"),
                                       V("10", "9788462132798", "8462132797"),
                                       V("10", "9783159276489", "3159276481")]))},
    {"id": "isbn13-978-input", "case": "typical", "covers": ["check-digit-ten", "check-digit-zero",
                                                              "isbn13-978-input"],
     "oracle": "isbn13-978-input", "input": IS(KI, ISBN978),
     "expected": SONUC(KI, EK(ISBN978, [A13, V("13", "9784381269171", "4381269179"),
                                        V("13", "9788293471639", "8293471638"),
                                        V("13", "9783186294722", "318629472X"),
                                        V("13", "9787261493888", "7261493880")]))},
    {"id": "isbn13-979-input", "case": "typical", "covers": ["isbn13-979-input"], "oracle": "isbn13-979-input",
     "input": IS(KI, ISBN979),
     "expected": SONUC(KI, EK(ISBN979, [V("13", "9791264839178", ""), V("13", "9798347162956", ""),
                                        V("13", "9791289374623", ""), V("13", "9798642137932", "")]))},
    {"id": "mixed-validity", "case": "typical", "covers": ["mixed-validity"], "oracle": "mixed-validity",
     "input": IS(KI, KARISIK),
     "expected": SONUC(KI, EK(KARISIK, [V("10", "9786041273894", "6041273899"), A13,
                                        V("13", "9798347162956", ""), BOZUK("13"), BOZUK("10"), BOZUK(), BOZUK(),
                                        BOZUK()]))},
    # sınırlar
    {"id": "core-length", "case": "boundary", "covers": ["core-length"], "oracle": "core-length",
     "input": IS(I1, TEK(["726149383", "726149383X", "97872614938", "978726149383", "9787261493833",
                          "97872614938330"])),
     "expected": SONUC(I1, EK(TEK(["726149383", "726149383X", "97872614938", "978726149383", "9787261493833",
                                   "97872614938330"]), [BOZUK(), X10, BOZUK(), BOZUK(), X13, BOZUK()]))},
    {"id": "check-digit-ten", "case": "boundary", "covers": ["check-digit-ten"], "oracle": "check-digit-ten",
     "input": IS(I1, TEK(["726149383X", "7261493830", "7261493839", "9783186294722"])),
     "expected": SONUC(I1, EK(TEK(["726149383X", "7261493830", "7261493839", "9783186294722"]),
                              [X10, BOZUK("10"), BOZUK("10"), V("13", "9783186294722", "318629472X")]))},
    {"id": "check-digit-zero", "case": "boundary", "covers": ["check-digit-zero"], "oracle": "check-digit-zero",
     "input": IS(I1, TEK(["3186294770", "318629477X", "6027183942", "9789341262780", "9789341262789"])),
     "expected": SONUC(I1, EK(TEK(["3186294770", "318629477X", "6027183942", "9789341262780", "9789341262789"]),
                              [V("10", "9783186294777", "3186294770"), BOZUK("10"),
                               V("10", "9786027183940", "6027183942"), V("13", "9789341262780", "934126278X"),
                               BOZUK("13")]))},
    {"id": "mod11-check", "case": "boundary", "covers": ["mod11-check"], "oracle": "mod11-check",
     "input": IS(I1, TEK(["6041273899", "6041273898", "6041273890", "604127389X"])),
     "expected": SONUC(I1, EK(TEK(["6041273899", "6041273898", "6041273890", "604127389X"]),
                              [V("10", "9786041273894", "6041273899"), BOZUK("10"), BOZUK("10"), BOZUK("10")]))},
    {"id": "mod10-check", "case": "boundary", "covers": ["mod10-check"], "oracle": "mod10-check",
     "input": IS(I1, TEK(["9787123986428", "9787123986427", "9787123986429", "9791264839178", "9791264839179"])),
     "expected": SONUC(I1, EK(TEK(["9787123986428", "9787123986427", "9787123986429", "9791264839178",
                                   "9791264839179"]),
                              [A13, BOZUK("13"), BOZUK("13"), V("13", "9791264839178", ""), BOZUK("13")]))},
    {"id": "prefix", "case": "boundary", "covers": ["prefix"], "oracle": "prefix",
     "input": IS(I1, TEK(["9787123986428", "9791264839178", "9777123986429", "9807123986423"])),
     "expected": SONUC(I1, EK(TEK(["9787123986428", "9791264839178", "9777123986429", "9807123986423"]),
                              [A13, V("13", "9791264839178", ""), BOZUK("13"), BOZUK("13")]))},
    {"id": "x-position", "case": "boundary", "covers": ["x-position"], "oracle": "x-position",
     "input": IS(I1, TEK(["726149383X", "72614938X3", "X261493833", "978726149383X"])),
     "expected": SONUC(I1, EK(TEK(["726149383X", "72614938X3", "X261493833", "978726149383X"]),
                              [X10, BOZUK(), BOZUK(), BOZUK()]))},
    {"id": "labels-case-differ", "case": "boundary", "covers": ["labels"], "oracle": "labels",
     "input": IS(I1, TEK(["726149383X", "7261493830"]), gecerli="Gecerli", gecersiz="gecerli"),
     "expected": SONUC(I1, EK(TEK(["726149383X", "7261493830"]),
                              [V("10", "9787261493833", "726149383X", "Gecerli"), BOZUK("10", "gecerli")]))},
    {"id": "labels-whitespace", "case": "boundary", "covers": ["labels"], "oracle": "labels",
     "input": IS(I1, TEK(["726149383X", "7261493830"]), gecerli=" ", gecersiz="  "),
     "expected": SONUC(I1, EK(TEK(["726149383X", "7261493830"]),
                              [V("10", "9787261493833", "726149383X", " "), BOZUK("10", "  ")]))},
    {"id": "labels-same", "case": "invalid", "covers": ["labels"], "oracle": "sozlesme",
     "input": IS(KI, ISBN10, gecerli=GE, gecersiz=GE)},
    {"id": "labels-same-no-rows", "case": "invalid", "covers": ["labels", "no-rows"], "oracle": "sozlesme",
     "input": IS(KI, [], gecerli=GE, gecersiz=GE)},
    {"id": "label-empty", "case": "invalid", "covers": ["labels"], "oracle": "sozlesme",
     "input": IS(KI, ISBN10, gecersiz="")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": IS(KI, []), "expected": SONUC(KI, [])},
    # uçlar
    {"id": "separators", "case": "edge", "covers": ["separators"], "oracle": "separators",
     "input": IS(I1, TEK(AYRAC)),
     "expected": SONUC(I1, EK(TEK(AYRAC), [X10, X13, X13, X13, V("10", "9783186294777", "3186294770")]))},
    {"id": "other-characters", "case": "edge", "covers": ["other-characters"], "oracle": "other-characters",
     "input": IS(I1, TEK(DIGER)), "expected": SONUC(I1, EK(TEK(DIGER), [BOZUK()] * len(DIGER)))},
    {"id": "lowercase-x", "case": "edge", "covers": ["lowercase-x"], "oracle": "lowercase-x",
     "input": IS(I1, TEK(["726149383x", "3-18629-472-x"])),
     "expected": SONUC(I1, EK(TEK(["726149383x", "3-18629-472-x"]),
                              [X10, V("10", "9783186294722", "318629472X")]))},
    {"id": "empty-cell", "case": "edge", "covers": ["empty-cell"], "oracle": "empty-cell",
     "input": IS(KI, [["E" + str(i), h] for i, h in enumerate(BOS, 1)]),
     "expected": SONUC(KI, EK([["E" + str(i), h] for i, h in enumerate(BOS, 1)], [BOZUK()] * len(BOS)))},
    {"id": "duplicate-isbn", "case": "edge", "covers": ["duplicate-isbn"], "oracle": "duplicate-isbn",
     "input": IS(KI, [["D1", "9787123986428"], ["D2", "7123986423"], ["D3", "978-7-12398-642-8"],
                      ["D4", "9787123986428"]]),
     "expected": SONUC(KI, EK([["D1", "9787123986428"], ["D2", "7123986423"], ["D3", "978-7-12398-642-8"],
                               ["D4", "9787123986428"]], [A13, V("10", "9787123986428", "7123986423"), A13, A13]))},
    {"id": "format-without-check", "case": "edge", "covers": ["format-without-check"],
     "oracle": "format-without-check",
     "input": IS(I1, TEK(["9787123986427", "6041273898", "9777123986429", "978712398642"])),
     "expected": SONUC(I1, EK(TEK(["9787123986427", "6041273898", "9777123986429", "978712398642"]),
                              [BOZUK("13"), BOZUK("10"), BOZUK("13"), BOZUK()]))},
    {"id": "other-columns", "case": "edge", "covers": ["other-columns"], "oracle": "other-columns",
     "input": IS(["not", "isbn", "bos"], [["  iki boşluk  ", "726149383X", ""], ["ç\tğ", "x", "-"]]),
     "expected": SONUC(["not", "isbn", "bos"], [["  iki boşluk  ", "726149383X", "", *X10],
                                                ["ç\tğ", "x", "-", *BOZUK()]])},
    {"id": "column-name-whitespace", "case": "edge", "covers": ["column-name-exact"], "oracle": "column-name-exact",
     "input": IS(["ISBN", "isbn", " "], [["9787123986427", "9787123986427", "9787123986428"]], sutun=" "),
     "expected": SONUC(["ISBN", "isbn", " "], [["9787123986427", "9787123986427", "9787123986428", *A13]])},
    {"id": "column-name-case", "case": "edge", "covers": ["column-name-exact"], "oracle": "column-name-exact",
     "input": IS(["ISBN", "isbn"], [["9787123986428", "9787123986427"]], sutun="ISBN"),
     "expected": SONUC(["ISBN", "isbn"], [["9787123986428", "9787123986427", *A13]])},
    {"id": "label-verbatim", "case": "edge", "covers": ["label-verbatim"], "oracle": "label-verbatim",
     "input": IS(I1, TEK(["726149383X", "7261493839"]), gecerli=" evet ", gecersiz="hayır "),
     "expected": SONUC(I1, EK(TEK(["726149383X", "7261493839"]),
                              [V("10", "9787261493833", "726149383X", " evet "), BOZUK("10", "hayır ")]))},
    # önkoşullar ve şema
    {"id": "isbn-column-case", "case": "invalid", "covers": ["column-name-exact"], "oracle": "sozlesme",
     "input": IS(KI, ISBN10, sutun="ISBN")},
    {"id": "isbn-column-missing", "case": "invalid", "oracle": "sozlesme", "input": IS(KI, ISBN10, sutun="kitap")},
    {"id": "output-column-isbn13", "case": "invalid", "oracle": "sozlesme",
     "input": IS(["isbn", "isbn13"], [["9787123986428", "x"]])},
    {"id": "output-column-status-no-rows", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": IS(["isbn", "isbn_status"], [])},
    {"id": "isbn-cell-not-string", "case": "invalid", "oracle": "sozlesme",
     "input": IS(KI, [["A1", "6041273899"], ["A2", 7392142682]])},
    {"id": "other-cell-null", "case": "invalid", "oracle": "sozlesme",
     "input": IS(KI, [[None, "6041273899"]])},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": IS(KI, [["A1", "6041273899"], ["A2"]])},
    {"id": "duplicate-column-names", "case": "invalid", "oracle": "sozlesme",
     "input": IS(["isbn", "isbn"], [["6041273899", "6041273899"]])},
    {"id": "label-not-string", "case": "invalid", "oracle": "sozlesme",
     "input": {**IS(KI, ISBN10), "valid_label": True}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**IS(KI, ISBN10), "mode": "strict"}},
    {"id": "missing-invalid-label", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in IS(KI, ISBN10).items() if k != "invalid_label"}},
    {"id": "missing", "case": "invalid", "oracle": "sozlesme", "input": {}},
]
