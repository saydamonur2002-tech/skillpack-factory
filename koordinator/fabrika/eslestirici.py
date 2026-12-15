"""skillpack-eslestirici paket tanımı.

Tek görev: arşivdeki etiketlere bakarak istenen çıktıya giden aday zincirleri listeler.
Hiçbir paketi çağırmaz, iş akışı yürütmez (§3). Çalıştırma ve doğrulama §10 akış
yürütücüsünün (yurutucu.py) işidir.
"""
from tanimlar import GECERSIZ, SURUM, basari, v

KOD = '''import itertools

TAVAN = 20000
KABUL = {
    "yayin": lambda k: k["karar"] == "RELEASE_READY",
    "gelistirme": lambda k: k["karar"] in ("BLOCKED", "RELEASE_READY", "TECHNICALLY_ACCEPTED")
    and k["on_test"] == "PASS",
}


def _etiket(sozluk, ad):
    ad = sozluk["takma_adlar"].get(ad, ad)
    if ad not in sozluk["etiketler"]:
        raise GirdiHatasi()
    n = 1
    for ozellik in sozluk["etiketler"][ad]:
        n *= sozluk["ozellikler"][ozellik]
    return n


def _adim(d):
    return 0 if "baslangic" in d else 1 + sum(_adim(c) for c in d["adim"]["girdiler"].values())


def aday_zincirleri_listele(girdi):
    """Çıktıdan geriye: hedef | sağlanan ise eşleşir (Leibniz bölünebilirliği)."""
    sozluk = json.loads((KOK / "assets" / "sozluk.json").read_text("utf-8"))
    satirlar = [json.loads(s) for s in (KOK / "assets" / "arsiv.jsonl").read_text("utf-8").splitlines() if s]
    hedef = _etiket(sozluk, girdi["cikti"])
    kaynak = sorted((alan, _etiket(sozluk, ad)) for alan, ad in girdi["girdiler"].items())
    onek = girdi["uygulama"] + "/"
    gorulen, paketler = set(), []
    for s in satirlar:
        anahtar = (s["kume"], s["islev_etiketi"])
        if anahtar in gorulen:          # benzersizlik kuralı (savunma; fabrika zaten eler)
            continue
        gorulen.add(anahtar)
        if s["kume"].startswith(onek) and KABUL[girdi["kabul"]](s["kanit"]):
            paketler.append(s)
    indeks = {}                         # asal -> [(satır, çıktı alanı)]
    for s in paketler:
        for alan, c in sorted(s["cikti"].items()):
            for p in sozluk["ozellikler"].values():
                if c % p == 0:
                    indeks.setdefault(p, []).append((s, alan))
    asallar = sorted(sozluk["ozellikler"].values())
    sayac, kesildi, bellek = [0], [False], {}

    def geri(h, derinlik):
        if (h, derinlik) in bellek:
            return bellek[(h, derinlik)]
        sonuc = [{"baslangic": alan} for alan, etiket in kaynak if etiket % h == 0]
        if derinlik > 0:
            h_asal = [p for p in asallar if h % p == 0]
            adaylar = min((indeks.get(p, []) for p in h_asal), key=len) if h_asal else []
            for s, calan in adaylar:
                if s["cikti"][calan] % h:
                    continue
                alanlar = sorted(s["girdi"])
                alt = [geri(s["girdi"][a], derinlik - 1) for a in alanlar]
                ad, surum = s["kimlik"].split("@")
                for kombin in itertools.product(*alt):
                    sayac[0] += 1
                    if sayac[0] > TAVAN:
                        kesildi[0] = True
                        break
                    sonuc.append({"adim": {"paket": ad, "surum": surum, "archive_sha256": s["ozet"],
                                           "cikti_alani": calan, "girdiler": dict(zip(alanlar, kombin))}})
        bellek[(h, derinlik)] = sonuc
        return sonuc

    tekil = {}
    for d in geri(hedef, girdi["maks_derinlik"]):
        if "adim" in d:
            tekil[jcs(d)] = d
    sirali = sorted(tekil.values(), key=lambda d: (_adim(d), jcs(d)))
    if len(sirali) > girdi["maks_aday"]:
        kesildi[0] = True
    return {"adaylar": [{"adim_sayisi": _adim(d), "plan": d} for d in sirali[:girdi["maks_aday"]]],
            "kesildi": kesildi[0]}'''


def tanim(sha):
    """sha: paket adı -> archive_sha256 (katalogdan; beklenen değerin parçası, paket çıktısı değil)."""
    def adim(paket, cikti, girdiler):
        return {"adim": {"paket": paket, "surum": SURUM, "archive_sha256": sha[paket],
                         "cikti_alani": cikti, "girdiler": girdiler}}
    ayir = adim("metin-ayir", "kelimeler", {"metin": {"baslangic": "metin"}})
    sirala_ayir = adim("liste-sirala", "sirali", {"liste": ayir})
    istek = {"uygulama": "metin_araclari", "girdiler": {"metin": "ifade"}, "cikti": "kelime_listesi",
             "maks_derinlik": 2, "kabul": "gelistirme"}
    return dict(
        ad="skillpack-eslestirici",
        gorev="Arşivdeki etiketlere bakarak istenen çıktı etiketine giden aday Skillpack zincirlerini listeler.",
        aciklama="Skillpack arşivindeki girdi ve çıktı etiketlerini asal bölünebilirliğiyle eşleyerek istenen çıktıya giden aday zincirleri geriye doğru listeler; paket çağırmaz; hangi paketlerin zincirlenebileceği sorulduğunda seçilir.",
        sembol="aday_zincirleri_listele",
        kod=KOD,
        girdi={
            "uygulama": {"type": "string", "pattern": "^[a-z0-9_]+$", "maxLength": 64,
                         "description": "Küme önekini seçen uygulama adı."},
            "girdiler": {"type": "object", "minProperties": 1, "maxProperties": 16,
                         "propertyNames": {"type": "string", "pattern": "^[a-z_][a-z0-9_]*$", "maxLength": 64},
                         "additionalProperties": {"type": "string", "maxLength": 64},
                         "description": "Başlangıç alanı -> sözlükteki etiket adı veya takma adı."},
            "cikti": {"type": "string", "maxLength": 64, "description": "İstenen çıktının etiket adı."},
            "maks_derinlik": {"type": "integer", "minimum": 1, "maximum": 5, "default": 4},
            "maks_aday": {"type": "integer", "minimum": 1, "maximum": 50, "default": 20},
            "kabul": {"type": "string", "enum": ["gelistirme", "yayin"], "default": "yayin",
                      "description": "yayin: yalnız RELEASE_READY. gelistirme: kararı FAIL olmayan ve ön testi geçen aday."},
        },
        zorunlu=["cikti", "girdiler", "uygulama"],
        sonuc={"type": "object", "additionalProperties": False, "required": ["adaylar", "kesildi"],
               "properties": {"kesildi": {"type": "boolean"},
                              "adaylar": {"type": "array", "items": {
                                  "type": "object", "additionalProperties": False,
                                  "required": ["adim_sayisi", "plan"],
                                  "properties": {"adim_sayisi": {"type": "integer", "minimum": 1},
                                                 "plan": {"$ref": "#/$defs/dugum"}}}}}},
        defs={"dugum": {"oneOf": [
            {"type": "object", "additionalProperties": False, "required": ["baslangic"],
             "properties": {"baslangic": {"type": "string"}}},
            {"type": "object", "additionalProperties": False, "required": ["adim"],
             "properties": {"adim": {"type": "object", "additionalProperties": False,
                                     "required": ["archive_sha256", "cikti_alani", "girdiler", "paket", "surum"],
                                     "properties": {"paket": {"type": "string"}, "surum": {"type": "string"},
                                                    "archive_sha256": {"type": "string", "pattern": "^[a-f0-9]{64}$"},
                                                    "cikti_alani": {"type": "string"},
                                                    "girdiler": {"type": "object",
                                                                 "additionalProperties": {"$ref": "#/$defs/dugum"}}}}}}]}},
        siniflar={"zincir-var": "Hedefe arşivde en az bir zincir var.",
                  "zincir-yok": "Hedefe kabul edilen paketlerle zincir yok; boş aday listesi döner."},
        sinirlar={"derinlik-asgari": "maks_derinlik 1 yalnız tek adımlı zincirleri verir; 0 ve 6 INVALID_INPUT."},
        uclar={"bilinmeyen-etiket": "Sözlükte olmayan etiket adı INVALID_INPUT verir (alan kuralı).",
               "takma-ad": "Takma ad (ör. ifade) sözlükteki etikete çözülür."},
        kurallar=["Eşleşme: istenen etiket sağlanan etiketi tam böler (istenen | sağlanan).",
                  "Aynı küme ve işlev etiketine sahip ikinci kayıt yok sayılır.",
                  "Adaylar adım sayısı, sonra planın JCS metni sırasıyla dizilir.",
                  "Paket çağrılmaz; doğrulama akış yürütücüsünündür."],
        vektorler=[
            v("uc-takma-ad", "edge", ["takma-ad"],
              dict(istek, girdiler={"metin": "sonuc_metni"}, cikti="sozcukler", maks_derinlik=1),
              basari({"adaylar": [{"adim_sayisi": 1, "plan": ayir}], "kesildi": False}),
              "'sonuc_metni' -> metin (3), 'sozcukler' -> kelime_listesi (26). Derinlik 1'de 26'yı veren ve "
              "girdisi başlangıçtan karşılanan tek paket metin-ayir; liste-sirala girdisi (26) başlangıçta yok."),
            v("tipik-zincir-var", "typical", ["zincir-var"], istek,
              basari({"adaylar": [{"adim_sayisi": 1, "plan": ayir}, {"adim_sayisi": 2, "plan": sirala_ayir}],
                      "kesildi": False}),
              "Hedef kelime_listesi = liste*metin_ogesi = 2*13 = 26; 'ifade' takma adı metin = 3. "
              "26'yı bölen çıktılar: metin-ayir.kelimeler (26) ve liste-sirala.sirali (2*13*7 = 182). "
              "metin-ayir girdisi metin(3) başlangıçtan karşılanır -> 1 adım. liste-sirala girdisi 26; "
              "başlangıç 3'ü 26 bölmez, derinlik 1'de metin-ayir verir -> 2 adım. tarih-bul ön testte "
              "kaldığı için, tablo_araclari satırı başka uygulama olduğu için girmez. Başka aday yok."),
            v("tipik-zincir-yok", "typical", ["zincir-yok"],
              dict(istek, cikti="tarih", girdiler={"metin": "metin"}),
              basari({"adaylar": [], "kesildi": False}),
              "tarih = 17. 17'yi bölen tek çıktı tarih-bul.tarih; ön test FAIL -> kabul dışı. Aday yok."),
            v("sinir-derinlik-1", "boundary", ["derinlik-asgari"], dict(istek, maks_derinlik=1),
              basari({"adaylar": [{"adim_sayisi": 1, "plan": ayir}], "kesildi": False}),
              "Derinlik 1'de liste-sirala'nın girdisi (26) başlangıçtan karşılanamaz; yalnız metin-ayir."),
            v("sinir-derinlik-asimi", "boundary", ["derinlik-asgari"], dict(istek, maks_derinlik=6), GECERSIZ),
            v("uc-bilinmeyen-etiket", "edge", ["bilinmeyen-etiket"], dict(istek, cikti="renk"), GECERSIZ),
            v("gecersiz-eksik-cikti", "invalid", [], {"uygulama": "metin_araclari", "girdiler": {"metin": "metin"}},
              GECERSIZ),
            v("gecersiz-kabul", "invalid", [], dict(istek, kabul="hepsi"), GECERSIZ),
            # ECMA-262: `$` sondaki LF'den önce eşleşmez (Python re.search eşleşirdi)
            v("gecersiz-sondaki-lf", "invalid", [], dict(istek, uygulama="metin_araclari\n"), GECERSIZ),
        ],
    )
