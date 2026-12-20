import heapq as _rfc_heapq

_RFC_OLGU_EN_COK = 100
_RFC_FACTS_EN_COK = 1000
_RFC_RULES_EN_COK = 1000
_RFC_IF_EN_COK = 50


def _rfc_olgu_denetle(olgu):
    """Olgu: 1–100 karakterlik metin; birebir karşılaştırılır, kırpılmaz."""
    if not isinstance(olgu, str) or not 1 <= len(olgu) <= _RFC_OLGU_EN_COK:
        raise ValueError("olgu gecersiz")


def _rfc_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != {"facts", "rules"}:
        raise ValueError("istek alanlari")
    olgular = request["facts"]
    kurallar = request["rules"]
    if not isinstance(olgular, list) or len(olgular) > _RFC_FACTS_EN_COK:
        raise ValueError("facts gecersiz")
    for olgu in olgular:
        _rfc_olgu_denetle(olgu)
    if not isinstance(kurallar, list) or len(kurallar) > _RFC_RULES_EN_COK:
        raise ValueError("rules gecersiz")
    for kural in kurallar:
        if not isinstance(kural, dict) or set(kural) != {"if", "then"}:
            raise ValueError("kural alanlari")
        kosullar = kural["if"]
        if not isinstance(kosullar, list) or len(kosullar) > _RFC_IF_EN_COK:
            raise ValueError("if gecersiz")
        for olgu in kosullar:
            _rfc_olgu_denetle(olgu)
        _rfc_olgu_denetle(kural["then"])


def _rfc_zincirle(olgular, kurallar):
    """Sözleşmedeki tur tanımının olay güdümlü, birebir eşdeğer hesabı.

    Tur: kurallar 0'dan sona taranır; `if` olgularının hepsi o an biliniyor ve `then` bilinmiyorsa `then` eklenir,
    aynı turda sonraki kurallar onu görür. Bir turda hiç ekleme olmazsa durulur.
    Eşdeğerlik: bir turda kural i taranırken ateşlenir ancak ve ancak o an hazırsa (eksik koşulu yok) ve `then`
    bilinmiyorsa. Taranan son konumdan sonraki bir kural tur içinde hazır olursa aynı turda, önceki ya da aynı
    konumdaki bir kural hazır olursa sonraki turda taranır. Hazır olup `then`'i bilinen kural bir daha hiç
    ateşlenemez (bilgi yalnız büyür); bu yüzden atılır.
    """
    bilinen = []
    bilinen_kume = set()
    for olgu in olgular:
        if olgu not in bilinen_kume:
            bilinen_kume.add(olgu)
            bilinen.append(olgu)

    eksik = []
    bekleyen = {}
    hazir = []
    for i, kural in enumerate(kurallar):
        kosul_kumesi = []
        gorulen = set()
        for olgu in kural["if"]:
            if olgu not in gorulen:
                gorulen.add(olgu)
                kosul_kumesi.append(olgu)
        sayi = 0
        for olgu in kosul_kumesi:
            if olgu not in bilinen_kume:
                sayi += 1
                bekleyen.setdefault(olgu, []).append(i)
        eksik.append(sayi)
        if sayi == 0:
            hazir.append(i)

    turetilen = []
    while True:
        bu_tur = hazir
        _rfc_heapq.heapify(bu_tur)
        sonraki_tur = []
        konum = -1
        eklendi = False
        while bu_tur:
            i = _rfc_heapq.heappop(bu_tur)
            sonuc = kurallar[i]["then"]
            if sonuc in bilinen_kume:
                continue
            bilinen_kume.add(sonuc)
            bilinen.append(sonuc)
            turetilen.append({"fact": sonuc, "rule": i})
            eklendi = True
            konum = i
            for j in bekleyen.pop(sonuc, ()):
                eksik[j] -= 1
                if eksik[j] == 0:
                    if j > konum:
                        _rfc_heapq.heappush(bu_tur, j)
                    else:
                        sonraki_tur.append(j)
        if not eklendi:
            break
        hazir = sonraki_tur
    return bilinen, turetilen


def perform(request):
    _rfc_istek_denetle(request)
    bilinen, turetilen = _rfc_zincirle(request["facts"], request["rules"])
    return {"facts": bilinen, "derived": turetilen}
