"""tr-soz-kur tanımı. Beklenen sonuçlar beceri koşusundan önce, kaynağın (TRmorph) yayımladığı test çiftlerinden
elle yazıldı (references/expected-results.md); becerinin çıktısından türetilmedi."""

AD = "tr-soz-kur"
SURUM = "0.1.0"
GOMULU = ["../leibniz/beceriler/leibniz-ayir/perform.py"]
DOGRULUK = "kismi"
ACIKLAMA = ("Build one Turkish word from its parts: touch consonant, root sound, rest of the root, root class and an "
            "ordered list of suffix tags, using the TRmorph lexicon and suffix order. Use when a word must be "
            "inflected or derived deterministically; returns bilmiyorum for an unknown root or suffix order.")
GOVDE = (
    "Parçalarından bir Türkçe söz kurar. Kök = `deginge` + `kokses` + `kalan`; kararlı kök = `deginge` + `kokses` "
    "(kökses ünlü + ünsüz; değinge köksesin önündeki tek ünsüz ya da boş). Kararlı kök yapısına uymayan kök "
    "(`su`, `o`, `ve`) `deginge` ve `kokses` boş bırakılarak bütünüyle `kalan`da verilir. `tur` kökün sınıfı, "
    "`ekler` sırasıyla ek etiketleridir (TRmorph etiketleri, açılı ayraçsız: `N`, `V`, `N:prop`, `Prn:pers:1s`; "
    "`pl`, `acc`, `dat`, `loc`, `abl`, `gen`, `ins`, `p1s`, `past`, `cont`, `neg`, `1s` …).\n\n"
    "Kök sözlükte aranır; yalnız kaynağın izin verdiği ek sırasıyla ilerlenir; etiket dizisi girdiye tam eşit olan "
    "yolda ses kuralları uygulanır (ünlü uyumu, tampon ses, ünsüz yumuşaması, ünlü düşmesi, zamir çekimi). Beceri "
    "ek eklemez, çıkarmaz, sırayı değiştirmez. Yazım: özel ada (`N:prop`) gelen ek kesme imiyle ayrılır, cins ada "
    "gelen ek ve özel ada gelen yapım eki (ilk ekten hemen sonra yeni tür etiketi gelir: `li`, `Adj`) ayrılmaz.\n\n"
    "Sonuç `durum: tamam` ise `soz` (yazılış), `kok`, `kararli_kok` (yapısız kökte boş) ve `parcalar` (yazılıştaki "
    "kök ve ek öbekleri; özel adda kesme imi ayrı parça). `durum: bilmiyorum` ise `neden`: `kok-yok`, "
    "`ek-dizisi-yok` ya da `cok-bicim` (birden çok yazılış; hepsi `bicimler`de, biri seçilmez). Kök tahmin edilmez.\n\n"
    "Girdi: beş alan da zorunlu, başka alan yok; harfler küçük Türkçe harf; en çok 16 ek. Birim, saat, yerel ayar "
    "kullanılmaz. Veri paketin `assets/` dizinindedir (TRmorph, MIT).")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["deginge", "kokses", "kalan", "tur", "ekler"],
    "description": "Bir sözün parçaları: değinge, kökses, kökün kalanı, kök türü ve sıralı ek etiketleri.",
    "properties": {
        "deginge": {"type": "string", "maxLength": 1, "description": "Köksesin önündeki tek ünsüz ya da boş."},
        "kokses": {"type": "string", "maxLength": 2, "description": "Ünlü + ünsüz; yapısız kökte boş."},
        "kalan": {"type": "string", "maxLength": 40, "description": "Kökün kararlı kökten sonraki harfleri."},
        "tur": {"type": "string", "minLength": 1, "maxLength": 40, "description": "Kök sınıfı etiketi, ör. N, V."},
        "ekler": {"type": "array", "maxItems": 16, "items": {"type": "string", "minLength": 1, "maxLength": 40},
                  "description": "Sıralı ek etiketleri."},
    },
}
_DIZGI = {"type": "string"}
SONUC_SEMASI = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["durum", "soz", "kok", "kararli_kok", "parcalar"],
     "properties": {"durum": {"const": "tamam"}, "soz": _DIZGI, "kok": _DIZGI, "kararli_kok": _DIZGI,
                    "parcalar": {"type": "array", "items": _DIZGI}}},
    {"type": "object", "additionalProperties": False, "required": ["durum", "neden", "bicimler"],
     "properties": {"durum": {"const": "bilmiyorum"}, "neden": {"enum": ["kok-yok", "ek-dizisi-yok", "cok-bicim"]},
                    "bicimler": {"type": "array", "items": _DIZGI}}},
]}
BOLUMLER = ["ad-cekimi", "eylem-cekimi", "yapisiz-kok", "zamir-cekimi"]
SINIRLAR = ["eksiz-soz"]
UCLAR = ["bilinmeyen-kok", "kok-degisimi", "kurulamayan-ek-dizisi", "ozel-ad-kesme-imi", "ozel-ad-yapim-eki",
         "unsuz-yumusamasi"]
KAPSAM = {
    "ad-cekimi": "Kararlı köklü ad ve ad ekleri: `ev` + çoğul + bulunma → `evlerde`.",
    "eylem-cekimi": "Eylem kökü, zaman ve kişi: `oku` + geçmiş + 1. tekil → `okudum`; şimdiki zamanda `okuyorum`.",
    "yapisiz-kok": "Kararlı kök yapısına uymayan kök `kalan`da verilir: `su` + belirtme → `suyu` (araya y girer).",
    "zamir-cekimi": "Kişi zamiri: `sen` + yönelme → `sana`.",
    "eksiz-soz": "Ek listesi boş: söz kökün kendisidir (`ev`).",
    "bilinmeyen-kok": "Sözlükte olmayan kök: `bilmiyorum`, neden `kok-yok`.",
    "kok-degisimi": "`ben` + yönelme → `bana`: yazılışta kök `ban`, kök kimliği `ben` kalır.",
    "kurulamayan-ek-dizisi": "Ada eylem eki: `ev` + geçmiş zaman kurulamaz: `bilmiyorum`, neden `ek-dizisi-yok`.",
    "ozel-ad-kesme-imi": "Özel ada gelen ek kesme imiyle ayrılır: `Ali` + bulunma → `Ali'de`.",
    "ozel-ad-yapim-eki": "Özel ada gelen yapım eki kesme imiyle ayrılmaz: `Ali` + `li` (sıfat) → `Alili`.",
    "unsuz-yumusamasi": "Kök sonundaki sert ünsüz ünlüyle başlayan ek önünde yumuşar: `ağaç` + belirtme → `ağacı`.",
}
ORNEK_GECERLI = "ornek-evlerde"
ORNEK_GECERSIZ = "kokses-tek-harf"
OGRETI = (
    "Söz, parçalarının bütünüdür: kök (değinge + kökses + kalan) ve sırayla ekler. Kök değişmez kimliktir; ek, "
    "kaynağın izin verdiği sırada gelir ve yazılışı ses kuralları belirler. Beceri yalnız verilen parçaları "
    "birleştirir: ek eklemez, çıkarmaz, sırayı değiştirmez, kök tahmin etmez. Kurulamayan söz için `bilmiyorum` der "
    "ve nedenini yazar. Dayanak: ustanın işleyiş metni (parçalar → dağıtık kod → çıktı; sembollerin sırası anlamı "
    "belirler; konu hakkında olmayan datada iş yapılmaz) ve Kökses Teorisi'nin kararlı kök yapısı.")
KAYNAK = ""
KAPSANMAYAN = ("Kapsanmayan: sayı yazımı, m'li ikileme, isteğe bağlı konuşma dili biçimleri (`burda`), birleşik adlar "
               "(`buzdolabı`), tümce kurma ve anlam. Doğruluk düzeyi `kismi`: bağımsız beklenenler kaynağın test "
               "çiftlerinden; `bilinmeyen-kok` ve `kurulamayan-ek-dizisi` sözleşmeye dayanır.")

BEKLENEN_MD = '''# Önceden belirlenmiş beklenen sonuçlar

Beklenen yazılışlar, kaynağın (TRmorph, commit fbceb1133fbdc51bd63693d448b7cb75672e2256) yazarının yayımladığı test
çiftlerinden alındı (`references/upstream/test/*.test`; satır biçimi `A;A;yazılış;çözümleme`). Bu çiftler beceri
koşusundan önce vardı ve becerinin çıktısından türetilmedi. `parcalar` bölünmesi yazılıştan elle yazıldı.

## evlerde
`nominal-morphology.test` satır 42: `A;A;evlerde;ev<N><pl><loc>` → söz `evlerde`; parçalar ev + ler + de.
Kök `ev`: değinge yok, kökses `ev`, kalan yok; kararlı kök `ev`.

## okudum
`basic-tam.test` satır 1: `A;A;okudum;oku<V><past><1s>` → `okudum`; parçalar oku + du + m. Kararlı kök `ok`, kalan `u`.

## okuyorum
`basic-tam.test` satır 25: `A;A;okuyorum;oku<V><cont><1s>` → `okuyorum`; parçalar oku + yor + um.

## suyu
`su-exception.test` satır 5: `A;A;suyu;su<N><acc>` → `suyu`; parçalar su + yu. `su` ünsüz + ünlü ile biter, kararlı
kök yapısına uymaz: `kalan` = `su`, kararlı kök boş.

## sana
`pronouns.test` satır 8: `A;A;sana;sen<Prn:pers:2s><dat>` → `sana`; parçalar san + a. Kök `sen`, kararlı kök `sen`.

## ev
`nominal-morphology.test` satır 4: `A;A;ev;ev<N>` → `ev`; tek parça ev.

## bana
`pronouns.test` satır 7: `A;A;bana;ben<Prn:pers:1s><dat>` → `bana`; parçalar ban + a. Kök kimliği `ben` kalır.

## ali-de
`proper_names.test` satır 4: `A;A;Ali'de;Ali<N:prop><loc>` → `Ali'de`; parçalar Ali + ' + de. Kök küçük harfle
`ali` verilir (kararlı kök `al`, kalan `i`); yazılıştaki büyük harf sözlükten gelir.

## agaci
`devoicing.test` satır 13: `A;A;ağacı;ağaç<N><acc>` → `ağacı`; parçalar ağac + ı. Kararlı kök `ağ`, kalan `aç`.
'''


def _g(deginge, kokses, kalan, tur, ekler):
    return {"deginge": deginge, "kokses": kokses, "kalan": kalan, "tur": tur, "ekler": ekler}


def _t(soz, kok, kararli, parcalar):
    return {"durum": "tamam", "soz": soz, "kok": kok, "kararli_kok": kararli, "parcalar": parcalar}


def _b(neden):
    return {"durum": "bilmiyorum", "neden": neden, "bicimler": []}


VEKTORLER = [
    {"id": "ornek-evlerde", "case": "typical", "covers": ["ad-cekimi"], "oracle": "evlerde",
     "input": _g("", "ev", "", "N", ["pl", "loc"]), "expected": _t("evlerde", "ev", "ev", ["ev", "ler", "de"])},
    {"id": "okudum", "case": "typical", "covers": ["eylem-cekimi"], "oracle": "okudum",
     "input": _g("", "ok", "u", "V", ["past", "1s"]), "expected": _t("okudum", "oku", "ok", ["oku", "du", "m"])},
    {"id": "okuyorum", "case": "typical", "covers": ["eylem-cekimi"], "oracle": "okuyorum",
     "input": _g("", "ok", "u", "V", ["cont", "1s"]), "expected": _t("okuyorum", "oku", "ok", ["oku", "yor", "um"])},
    {"id": "suyu", "case": "typical", "covers": ["yapisiz-kok"], "oracle": "suyu",
     "input": _g("", "", "su", "N", ["acc"]), "expected": _t("suyu", "su", "", ["su", "yu"])},
    {"id": "sana", "case": "typical", "covers": ["zamir-cekimi"], "oracle": "sana",
     "input": _g("s", "en", "", "Prn:pers:2s", ["dat"]), "expected": _t("sana", "sen", "sen", ["san", "a"])},
    {"id": "ev-eksiz", "case": "boundary", "covers": ["eksiz-soz"], "oracle": "ev",
     "input": _g("", "ev", "", "N", []), "expected": _t("ev", "ev", "ev", ["ev"])},
    {"id": "bana", "case": "edge", "covers": ["kok-degisimi"], "oracle": "bana",
     "input": _g("b", "en", "", "Prn:pers:1s", ["dat"]), "expected": _t("bana", "ben", "ben", ["ban", "a"])},
    {"id": "ali-de", "case": "edge", "covers": ["ozel-ad-kesme-imi"], "oracle": "ali-de",
     "input": _g("", "al", "i", "N:prop", ["loc"]), "expected": _t("Ali'de", "ali", "al", ["Ali", "'", "de"])},
    {"id": "agaci", "case": "edge", "covers": ["unsuz-yumusamasi"], "oracle": "agaci",
     "input": _g("", "ağ", "aç", "N", ["acc"]), "expected": _t("ağacı", "ağaç", "ağ", ["ağac", "ı"])},
    {"id": "alili", "case": "edge", "covers": ["ozel-ad-yapim-eki"], "oracle": "sozlesme",
     "input": _g("", "al", "i", "N:prop", ["li", "Adj"]), "expected": _t("Alili", "ali", "al", ["Ali", "li"])},
    {"id": "bilinmeyen-kok", "case": "edge", "covers": ["bilinmeyen-kok"], "oracle": "sozlesme",
     "input": _g("z", "ıv", "q", "N", []), "expected": _b("kok-yok")},
    {"id": "ada-eylem-eki", "case": "edge", "covers": ["kurulamayan-ek-dizisi"], "oracle": "sozlesme",
     "input": _g("", "ev", "", "N", ["past"]), "expected": _b("ek-dizisi-yok")},
    {"id": "kokses-tek-harf", "case": "invalid", "covers": [], "oracle": "sozlesme",
     "input": _g("", "e", "v", "N", [])},
    {"id": "eksik-alan", "case": "invalid", "covers": [], "oracle": "sozlesme",
     "input": {"deginge": "", "kokses": "ev", "kalan": "", "tur": "N"}},
    {"id": "fazla-alan", "case": "invalid", "covers": [], "oracle": "sozlesme",
     "input": dict(_g("", "ev", "", "N", []), dil="tr")},
    {"id": "yapili-kok-kalanda", "case": "invalid", "covers": [], "oracle": "sozlesme",
     "input": _g("", "", "ev", "N", [])},
    {"id": "deginge-unlu", "case": "invalid", "covers": [], "oracle": "sozlesme",
     "input": _g("a", "ev", "", "N", [])},
    {"id": "buyuk-harf", "case": "invalid", "covers": [], "oracle": "sozlesme",
     "input": _g("", "Ev", "", "N", [])},
    {"id": "ek-ayracli", "case": "invalid", "covers": [], "oracle": "sozlesme",
     "input": _g("", "ev", "", "N", ["<pl>"])},
]
