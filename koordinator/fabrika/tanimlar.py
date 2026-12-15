"""Paket tanımları (fabrikanın girdisi) ve arşiv etiketleri.

Beklenen değerler ELLE yazılmıştır; paket kodu çalıştırılarak üretilmemiştir (§7.1).
Her vektörün `hesap` metni pakete tests/oracle/elle-hesap.md olarak girer.
"""

SURUM = "1.0.0"
GECERSIZ = {"ok": False, "error": {"code": "INVALID_INPUT", "message": "Girdi koşulları karşılanmadı."}}


def basari(sonuc):
    return {"ok": True, "result": sonuc}


def v(kimlik, durum, kapsam, girdi, beklenen, hesap=None):
    """hesap verilirse bağımsız (elle) kanıt, verilmezse sözleşme kanıtı."""
    return {"id": kimlik, "case": durum, "covers": sorted(kapsam), "input": girdi,
            "expected": beklenen, "expected_exit": 0 if beklenen["ok"] else 2, "_hesap": hesap}


def metin_listesi(azami_oge, azami_uzunluk):
    return {"type": "array", "maxItems": azami_oge,
            "items": {"type": "string", "maxLength": azami_uzunluk},
            "description": f"En çok {azami_oge} öğe; her öğe en çok {azami_uzunluk} Unicode kod noktası."}


PAKETLER = []

# ------------------------------------------------------------------ metin-ayir
PAKETLER.append(dict(
    ad="metin-ayir",
    gorev="Metni U+0020 boşluklarından kelimelere ayırır ve kelimeler arasındaki ayraç sayısını verir.",
    aciklama="Bir metni boşluk karakterinden kelimelere ayırır ve kelimeleri ve aralarındaki ayraç sayısını döndürür; metinden kelime listesi gerektiğinde seçilir.",
    sembol="kelimelere_ayir",
    kod='''def kelimelere_ayir(girdi):
    """Ayraç yalnız U+0020'dir; ardışık boşluklar tek ayraç sayılır, boş parçalar atılır."""
    kelimeler = [k for k in girdi["metin"].split(" ") if k]
    return {"kelimeler": kelimeler, "ayrac_sayisi": max(len(kelimeler) - 1, 0)}''',
    girdi={"metin": {"type": "string", "maxLength": 4096,
                     "description": "Ayrılacak metin, en çok 4096 Unicode kod noktası."}},
    zorunlu=["metin"],
    sonuc={"type": "object", "additionalProperties": False, "required": ["ayrac_sayisi", "kelimeler"],
           "properties": {"kelimeler": {"type": "array", "items": {"type": "string", "minLength": 1}},
                          "ayrac_sayisi": {"type": "integer", "minimum": 0}}},
    siniflar={"cok-kelime": "Birden çok kelime içeren metin.", "tek-kelime": "Boşluk içermeyen boş olmayan metin."},
    sinirlar={"metin-azami": "4096 kod noktası kabul edilir, 4097 INVALID_INPUT verir.",
              "metin-bos": "Boş metin boş liste ve 0 ayraç verir."},
    uclar={"ardisik-bosluk": "Ardışık, baştaki ve sondaki boşluklar boş kelime üretmez.",
           "sekme-ayrac-degil": "Sekme (U+0009) ayraç değildir, kelimenin parçası kalır."},
    kurallar=["Ayraç yalnız U+0020 boşluk karakteridir.",
              "Boş parçalar atılır; ayrac_sayisi = max(kelime sayısı - 1, 0)."],
    vektorler=[
        v("tipik-cok-kelime", "typical", ["cok-kelime"], {"metin": "a b c"},
          basari({"kelimeler": ["a", "b", "c"], "ayrac_sayisi": 2}),
          "'a b c' iki boşlukla üç parçaya ayrılır: a, b, c. Üç kelime arasında 2 ayraç vardır."),
        v("tipik-tek-kelime", "typical", ["tek-kelime"], {"metin": "merhaba"},
          basari({"kelimeler": ["merhaba"], "ayrac_sayisi": 0}),
          "Boşluk yok; tek kelime, ayraç 0."),
        v("sinir-bos", "boundary", ["metin-bos"], {"metin": ""},
          basari({"kelimeler": [], "ayrac_sayisi": 0}),
          "Boş metinde boş olmayan parça yoktur; liste boş, ayraç max(0-1,0)=0."),
        v("sinir-azami", "boundary", ["metin-azami"], {"metin": "a" * 4096},
          basari({"kelimeler": ["a" * 4096], "ayrac_sayisi": 0}),
          "4096 adet 'a', boşluk yok: tek kelime, ayraç 0."),
        v("sinir-azami-asimi", "boundary", ["metin-azami"], {"metin": "a" * 4097}, GECERSIZ),
        v("uc-ardisik-bosluk", "edge", ["ardisik-bosluk"], {"metin": "  a   b "},
          basari({"kelimeler": ["a", "b"], "ayrac_sayisi": 1}),
          "Boş parçalar atılınca a ve b kalır; iki kelime arasında 1 ayraç."),
        v("uc-sekme", "edge", ["sekme-ayrac-degil"], {"metin": "a\tb"},
          basari({"kelimeler": ["a\tb"], "ayrac_sayisi": 0}),
          "U+0020 yok; 'a<TAB>b' tek kelimedir, ayraç 0."),
        v("gecersiz-tip", "invalid", [], {"metin": 5}, GECERSIZ),
        v("gecersiz-eksik-alan", "invalid", [], {}, GECERSIZ),
        v("gecersiz-fazla-alan", "invalid", [], {"metin": "a", "dil": "tr"}, GECERSIZ),
    ],
))

# ------------------------------------------------------------------ liste-permutasyon
PAKETLER.append(dict(
    ad="liste-permutasyon",
    gorev="Bir metin listesinin bütün permütasyonlarını konum sırasına göre üretir.",
    aciklama="Bir metin listesinin bütün permütasyonlarını (dizilimlerini) konum sözlük sırasıyla üretir; öğelerin tüm sıralanışları gerektiğinde seçilir.",
    sembol="permutasyonlari_uret",
    kod='''import itertools


def permutasyonlari_uret(girdi):
    """Konumlara göre permütasyon; tekrarlı öğeler ayıklanmaz. Sıra: konum sözlük sırası."""
    return {"permutasyonlar": [list(p) for p in itertools.permutations(girdi["liste"])]}''',
    girdi={"liste": metin_listesi(6, 4)},
    zorunlu=["liste"],
    sonuc={"type": "object", "additionalProperties": False, "required": ["permutasyonlar"],
           "properties": {"permutasyonlar": {"type": "array", "items": {"type": "array", "items": {"type": "string"}}}}},
    siniflar={"farkli-ogeler": "Birbirinden farklı öğeli liste."},
    sinirlar={"liste-azami": "6 öğe kabul edilir (720 dizilim), 7 öğe INVALID_INPUT verir.",
              "liste-bos": "Boş liste tek bir boş dizilim verir (0! = 1)."},
    uclar={"tekrarli-oge": "Tekrarlı öğeler konuma göre ayrı sayılır; yinelenen dizilimler ayıklanmaz."},
    kurallar=["Dizilimler girdi konumlarının sözlük sırasıyla üretilir.",
              "n öğe için n! dizilim döner; tekrar ayıklanmaz."],
    vektorler=[
        v("tipik-uc-oge", "typical", ["farkli-ogeler"], {"liste": ["a", "b", "c"]},
          basari({"permutasyonlar": [["a", "b", "c"], ["a", "c", "b"], ["b", "a", "c"],
                                     ["b", "c", "a"], ["c", "a", "b"], ["c", "b", "a"]]}),
          "Konum sözlük sırası: 012, 021, 102, 120, 201, 210 -> abc, acb, bac, bca, cab, cba (3! = 6)."),
        v("tipik-iki-oge", "typical", ["farkli-ogeler"], {"liste": ["x", "y"]},
          basari({"permutasyonlar": [["x", "y"], ["y", "x"]]}), "01, 10 -> xy, yx (2! = 2)."),
        v("sinir-bos", "boundary", ["liste-bos"], {"liste": []},
          basari({"permutasyonlar": [[]]}), "0! = 1: tek dizilim, boş dizilim."),
        v("sinir-azami", "boundary", ["liste-azami"], {"liste": ["a"] * 6},
          basari({"permutasyonlar": [["a"] * 6] * 720}),
          "6 özdeş öğe: 6! = 720 dizilim, hepsi aaaaaa; konuma göre sayıldığı için ayıklanmaz."),
        v("sinir-azami-asimi", "boundary", ["liste-azami"], {"liste": ["a"] * 7}, GECERSIZ),
        v("uc-tekrarli", "edge", ["tekrarli-oge"], {"liste": ["a", "a"]},
          basari({"permutasyonlar": [["a", "a"], ["a", "a"]]}), "Konum 01 ve 10, ikisi de aa."),
        v("gecersiz-oge-tipi", "invalid", [], {"liste": [1]}, GECERSIZ),
        v("gecersiz-uzun-oge", "invalid", [], {"liste": ["abcde"]}, GECERSIZ),
    ],
))

# ------------------------------------------------------------------ liste-altdizi
_C8 = [1, 8, 28, 56, 70, 56, 28, 8, 1]
PAKETLER.append(dict(
    ad="liste-altdizi",
    gorev="Bir metin listesinin boş dizi dahil bütün alt dizilerini uzunluk ve konum sırasıyla üretir.",
    aciklama="Bir metin listesinin boş dizi dahil bütün alt dizilerini (sırası korunmuş seçimleri) uzunluk ve konum sırasıyla üretir; öğe alt kümeleri gerektiğinde seçilir.",
    sembol="altdizileri_uret",
    kod='''import itertools


def altdizileri_uret(girdi):
    """Önce uzunluk (0..n), sonra konum sözlük sırası; tekrarlı öğeler ayıklanmaz."""
    xs = girdi["liste"]
    return {"altdiziler": [list(c) for r in range(len(xs) + 1) for c in itertools.combinations(xs, r)]}''',
    girdi={"liste": metin_listesi(8, 4)},
    zorunlu=["liste"],
    sonuc={"type": "object", "additionalProperties": False, "required": ["altdiziler"],
           "properties": {"altdiziler": {"type": "array", "items": {"type": "array", "items": {"type": "string"}}}}},
    siniflar={"farkli-ogeler": "Birbirinden farklı öğeli liste."},
    sinirlar={"liste-azami": "8 öğe kabul edilir (256 alt dizi), 9 öğe INVALID_INPUT verir.",
              "liste-bos": "Boş liste yalnız boş alt diziyi verir."},
    uclar={"tekrarli-oge": "Tekrarlı öğeler konuma göre ayrı sayılır."},
    kurallar=["n öğe için 2^n alt dizi döner.", "Sıra: uzunluk artan, eşit uzunlukta konum sözlük sırası."],
    vektorler=[
        v("tipik-uc-oge", "typical", ["farkli-ogeler"], {"liste": ["a", "b", "c"]},
          basari({"altdiziler": [[], ["a"], ["b"], ["c"], ["a", "b"], ["a", "c"], ["b", "c"], ["a", "b", "c"]]}),
          "Uzunluk 0: (); 1: a,b,c; 2: ab,ac,bc; 3: abc. Toplam 2^3 = 8."),
        v("sinir-bos", "boundary", ["liste-bos"], {"liste": []},
          basari({"altdiziler": [[]]}), "2^0 = 1: yalnız boş alt dizi."),
        v("sinir-azami", "boundary", ["liste-azami"], {"liste": ["a"] * 8},
          basari({"altdiziler": [["a"] * k for k in range(9) for _ in range(_C8[k])]}),
          "8 özdeş öğe: k uzunluğunda C(8,k) adet a^k; C(8,k) = 1,8,28,56,70,56,28,8,1; toplam 256."),
        v("sinir-azami-asimi", "boundary", ["liste-azami"], {"liste": ["a"] * 9}, GECERSIZ),
        v("uc-tekrarli", "edge", ["tekrarli-oge"], {"liste": ["a", "a"]},
          basari({"altdiziler": [[], ["a"], ["a"], ["a", "a"]]}), "(), konum0, konum1, konum01."),
        v("gecersiz-oge-tipi", "invalid", [], {"liste": [True]}, GECERSIZ),
    ],
))

# ------------------------------------------------------------------ liste-say
PAKETLER.append(dict(
    ad="liste-say",
    gorev="Bir JSON dizisinin üst düzey öğe sayısını verir.",
    aciklama="Bir JSON dizisinin üst düzey öğe sayısını döndürür; iç içe öğeleri açmaz; bir listenin kaç öğe içerdiği gerektiğinde seçilir.",
    sembol="ogeleri_say",
    kod='''def ogeleri_say(girdi):
    """Yalnız üst düzey öğeler sayılır."""
    return {"adet": len(girdi["liste"])}''',
    girdi={"liste": {"type": "array", "maxItems": 4096,
                     "description": "Herhangi JSON değerlerinden oluşan dizi, en çok 4096 öğe."}},
    zorunlu=["liste"],
    sonuc={"type": "object", "additionalProperties": False, "required": ["adet"],
           "properties": {"adet": {"type": "integer", "minimum": 0, "maximum": 4096}}},
    siniflar={"duz-liste": "Skaler öğeli dizi.", "ic-ice-liste": "Dizi öğeli dizi."},
    sinirlar={"liste-azami": "4096 öğe kabul edilir, 4097 INVALID_INPUT verir.", "liste-bos": "Boş dizi 0 verir."},
    uclar={"karisik-tipler": "null, dize, nesne ve dizi öğeleri aynı biçimde birer öğe sayılır."},
    kurallar=["Sonuç üst düzey öğe sayısıdır; iç içe diziler açılmaz."],
    vektorler=[
        v("tipik-duz", "typical", ["duz-liste"], {"liste": [1, 2, 3]}, basari({"adet": 3}), "Üç öğe."),
        v("tipik-ic-ice", "typical", ["ic-ice-liste"], {"liste": [[1, 2], [3]]}, basari({"adet": 2}),
          "Üst düzeyde iki dizi öğe var; iç öğeler sayılmaz."),
        v("sinir-bos", "boundary", ["liste-bos"], {"liste": []}, basari({"adet": 0}), "Öğe yok."),
        v("sinir-azami", "boundary", ["liste-azami"], {"liste": [0] * 4096}, basari({"adet": 4096}), "4096 sıfır."),
        v("sinir-azami-asimi", "boundary", ["liste-azami"], {"liste": [0] * 4097}, GECERSIZ),
        v("uc-karisik", "edge", ["karisik-tipler"], {"liste": [None, "a", {"b": 1}, []]}, basari({"adet": 4}),
          "Dört üst düzey öğe: null, 'a', nesne, boş dizi."),
        v("gecersiz-tip", "invalid", [], {"liste": "abc"}, GECERSIZ),
    ],
))

# ------------------------------------------------------------------ liste-sirala
PAKETLER.append(dict(
    ad="liste-sirala",
    gorev="Bir metin listesini Unicode kod noktası sırasına göre artan sıralar.",
    aciklama="Bir metin listesini Unicode kod noktası sırasına göre artan sıralar; dile duyarlı değildir; metin öğelerinin sabit ve tekrarlanabilir sırası gerektiğinde seçilir.",
    sembol="kod_noktasina_gore_sirala",
    kod='''def kod_noktasina_gore_sirala(girdi):
    """Unicode kod noktası sözlük sırası; yerel ayar kullanılmaz."""
    return {"sirali": sorted(girdi["liste"])}''',
    girdi={"liste": metin_listesi(256, 64)},
    zorunlu=["liste"],
    sonuc={"type": "object", "additionalProperties": False, "required": ["sirali"],
           "properties": {"sirali": {"type": "array", "items": {"type": "string"}}}},
    siniflar={"sirasiz": "Sırasız liste.", "zaten-sirali": "Zaten sıralı liste."},
    sinirlar={"liste-azami": "256 öğe kabul edilir, 257 INVALID_INPUT verir.", "liste-bos": "Boş liste boş döner."},
    uclar={"buyuk-harf-once": "Büyük ASCII harfler küçüklerden önce gelir (B < a).",
           "turkce-harf": "Türkçe harfler alfabe sırasına değil kod noktasına göre dizilir (c < d < ç)."},
    kurallar=["Karşılaştırma Unicode kod noktası dizisi üzerinden yapılır.", "Yerel ayar ve harf katlama uygulanmaz."],
    vektorler=[
        v("tipik-sirasiz", "typical", ["sirasiz"], {"liste": ["c", "a", "b"]}, basari({"sirali": ["a", "b", "c"]}),
          "a(61) < b(62) < c(63)."),
        v("tipik-sirali", "typical", ["zaten-sirali"], {"liste": ["a", "b"]}, basari({"sirali": ["a", "b"]}),
          "Zaten sıralı."),
        v("sinir-bos", "boundary", ["liste-bos"], {"liste": []}, basari({"sirali": []}), "Boş."),
        v("sinir-azami", "boundary", ["liste-azami"], {"liste": ["z"] * 256}, basari({"sirali": ["z"] * 256}),
          "256 özdeş öğe; sıra değişmez."),
        v("sinir-azami-asimi", "boundary", ["liste-azami"], {"liste": ["z"] * 257}, GECERSIZ),
        v("uc-buyuk-harf", "edge", ["buyuk-harf-once"], {"liste": ["b", "B", "a"]},
          basari({"sirali": ["B", "a", "b"]}), "B(42) < a(61) < b(62)."),
        v("uc-turkce", "edge", ["turkce-harf"], {"liste": ["ç", "d", "c"]},
          basari({"sirali": ["c", "d", "ç"]}), "c(63) < d(64) < ç(E7)."),
        v("gecersiz-oge-tipi", "invalid", [], {"liste": [1]}, GECERSIZ),
    ],
))

# ------------------------------------------------------------------ liste-birlestir
PAKETLER.append(dict(
    ad="liste-birlestir",
    gorev="Bir metin listesinin öğelerini aralarına tek U+0020 koyarak tek metinde birleştirir.",
    aciklama="Bir metin listesinin öğelerini aralarına tek boşluk koyarak tek bir metinde birleştirir; kelime listesinden düz metin gerektiğinde seçilir.",
    sembol="bosluklu_birlestir",
    kod='''def bosluklu_birlestir(girdi):
    """Öğeler arasına tek U+0020 konur; öğe içi boşluklar korunur."""
    return {"metin": " ".join(girdi["liste"])}''',
    girdi={"liste": metin_listesi(256, 64)},
    zorunlu=["liste"],
    sonuc={"type": "object", "additionalProperties": False, "required": ["metin"],
           "properties": {"metin": {"type": "string"}}},
    siniflar={"cok-oge": "Bir veya daha çok öğeli liste."},
    sinirlar={"liste-azami": "256 öğe kabul edilir, 257 INVALID_INPUT verir.", "liste-bos": "Boş liste boş metin verir."},
    uclar={"bosluklu-oge": "Boşluk içeren öğe korunur; birleştirme geri ayrılınca aynı listeyi vermeyebilir."},
    kurallar=["Ayraç tek U+0020'dir.", "İşlem kayıplıdır: boşluklu öğeler geri ayırmada bölünür."],
    vektorler=[
        v("tipik-uc-oge", "typical", ["cok-oge"], {"liste": ["a", "b", "c"]}, basari({"metin": "a b c"}),
          "a + ' ' + b + ' ' + c."),
        v("sinir-bos", "boundary", ["liste-bos"], {"liste": []}, basari({"metin": ""}), "Öğe yok, boş metin."),
        v("sinir-azami", "boundary", ["liste-azami"], {"liste": ["x"] * 256}, basari({"metin": "x" + " x" * 255}),
          "256 adet x, aralarında 255 boşluk: uzunluk 511."),
        v("sinir-azami-asimi", "boundary", ["liste-azami"], {"liste": ["x"] * 257}, GECERSIZ),
        v("uc-bosluklu", "edge", ["bosluklu-oge"], {"liste": ["a b", "c"]}, basari({"metin": "a b c"}),
          "'a b' + ' ' + 'c'."),
        v("gecersiz-oge-tipi", "invalid", [], {"liste": [None]}, GECERSIZ),
    ],
))

# ------------------------------------------------------------------ tarih-bul (KASITLI KUSURLU)
PAKETLER.append(dict(
    ad="tarih-bul",
    gorev="Metindeki gün ay yıl biçimli Türkçe tarihi ISO 8601 takvim tarihine çevirir.",
    aciklama="Metindeki gün-ay-yıl biçimli Türkçe tarihi ISO 8601 takvim tarihine çevirir; metinden tarih çıkarmak gerektiğinde seçilir.",
    sembol="tarihi_bul",
    kod='''def tarihi_bul(girdi):
    # KASITLI KUSUR: saplama (stub). Standart §3 bunu yasaklar; kanıt kapısının
    # bu paketi elediğini göstermek için fabrikaya bilerek böyle verilmiştir.
    return {"tarih": "2026-01-01"}''',
    girdi={"metin": {"type": "string", "maxLength": 256}},
    zorunlu=["metin"],
    sonuc={"type": "object", "additionalProperties": False, "required": ["tarih"],
           "properties": {"tarih": {"type": "string", "pattern": "^[0-9]{4}-[0-9]{2}-[0-9]{2}$"}}},
    siniflar={"gun-ay-yil": "Gün, Türkçe ay adı ve dört haneli yıl içeren metin."},
    sinirlar={}, uclar={},
    gerekce_bos="Sınır ve uç durum tanımı yapılmadı; paket kasıtlı kusurlu gösterim paketidir.",
    kurallar=["Ay adları Türkçe yazılır (Ocak..Aralık)."],
    vektorler=[
        v("tipik-aralik", "typical", ["gun-ay-yil"], {"metin": "15 Aralık 2026 toplantısı"},
          basari({"tarih": "2026-12-15"}), "Gün 15, Aralık = 12. ay, yıl 2026 -> 2026-12-15."),
        v("gecersiz-tip", "invalid", [], {"metin": 1}, GECERSIZ),
    ],
))

# ------------------------------------------------------------------ ARŞİV ETİKETLERİ
# Etiketler sozluk.json'daki ELLE YÖNETİLEN sözlükten gelir (anlama göre, alan adına göre değil).
# (paket, küme, işlev metni, işlev özellikleri, girdi alanı->etiket, çıktı alanı->etiket)
ARSIV = [
    ("metin-ayir", "metin_araclari/metin", "Metni boşluklardan kelimelere ayırır", ["ayirma"],
     {"metin": "ifade"}, {"kelimeler": "sozcukler", "ayrac_sayisi": "adet"}),
    ("liste-permutasyon", "metin_araclari/kombinatorik", "Listenin bütün permütasyonlarını üretir",
     ["uretim", "permutasyon"], {"liste": "kelime_listesi"}, {"permutasyonlar": "liste_listesi"}),
    ("liste-altdizi", "metin_araclari/kombinatorik", "Listenin bütün alt dizilerini üretir",
     ["uretim", "altdizi"], {"liste": "kelime_listesi"}, {"altdiziler": "liste_listesi"}),
    ("liste-say", "metin_araclari/kombinatorik", "Listenin öğe sayısını verir", ["sayma"],
     {"liste": "liste"}, {"adet": "tamsayi"}),
    ("liste-sirala", "metin_araclari/liste", "Kelime listesini kod noktası sırasına dizer", ["siralama"],
     {"liste": "kelime_listesi"}, {"sirali": "sirali_kelime_listesi"}),
    # Aynı program başka kümede: AYRI işlev kaydı, AYNI arşiv özeti (kod çoğaltılmaz)
    ("liste-sirala", "tablo_araclari/siralama", "Tablo sütun değerlerini sıralar", ["siralama"],
     {"liste": "kelime_listesi"}, {"sirali": "sirali_kelime_listesi"}),
    ("liste-birlestir", "metin_araclari/metin", "Kelime listesini boşlukla metne birleştirir", ["birlestirme"],
     {"liste": "kelime_listesi"}, {"metin": "sonuc_metni"}),
    ("tarih-bul", "metin_araclari/metin", "Metinden tarih çıkarır", ["ayirma", "tarih"],
     {"metin": "metin"}, {"tarih": "tarih"}),
    # BENZERSİZLİK İHLALİ: aynı kümede permütasyonla eş anlamlı işlev -> arşive alınmaz
    ("liste-permutasyon", "metin_araclari/kombinatorik", "Bütün sıralanışları üretir",
     ["permutasyon", "uretim"], {"liste": "kelime_listesi"}, {"permutasyonlar": "liste_listesi"}),
]
