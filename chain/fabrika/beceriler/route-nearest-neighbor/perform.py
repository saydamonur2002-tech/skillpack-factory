_RNN_ALANLAR = ("table", "id_column", "x_column", "y_column", "start_id", "decimals")
_RNN_SECIMLI = ("return_to_start",)
_RNN_YENI_ADLAR = ("sequence", "leg_distance", "cumulative_distance")
_RNN_EN_COK_SATIR = 500
_RNN_SINIR = 1000000000 * 10 ** 8  # |x|, |y| ≤ 10⁹, 10⁻⁸ birimle tam sayı
_RNN_OLCEK = 10 ** 8


def _rnn_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_RNN_ALANLAR) <= set(request) <= set(_RNN_ALANLAR) | set(
            _RNN_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _rnn_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _rnn_koordinat(metin):
    """Ondalık metin → 10⁻⁸ birimle kesin tam sayı; desen ve ±10⁹ aralığı denetlenir."""
    deger = ondalik(metin)
    tam = int(deger.scaleb(8, context=BAGLAM))  # en çok 8 kesir basamağı: kesin
    if not -_RNN_SINIR <= tam <= _RNN_SINIR:
        raise ValueError("koordinat aralik disi")
    return tam


def _rnn_kare(p, q):
    """Kesin kare uzaklık, 10⁻¹⁶ birimle tam sayı."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    return dx * dx + dy * dy


def _rnn_kok(kare_tam):
    """√(kare_tam·10⁻¹⁶); 100 anlamlı basamakla doğru yuvarlanmış karekök (değer < 3·10⁹, hata < 1e-89)."""
    return BAGLAM.sqrt(Decimal(kare_tam).scaleb(-16, context=BAGLAM))


def _rnn_yaz(deger, basamak):
    """Önce 30 kesir basamağına half_even, sonra `basamak` basamağına half_up."""
    return ondalik_yaz(yuvarla(yuvarla(deger, 30, "half_even"), basamak, "half_up"))


def perform(request):
    _rnn_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    id_adi, x_adi, y_adi = _rnn_ad(request["id_column"]), _rnn_ad(request["x_column"]), _rnn_ad(
        request["y_column"])
    if len({id_adi, x_adi, y_adi}) != 3:
        raise ValueError("sutun adlari ayni")
    i_yer, x_yer, y_yer = sutun_yeri(sutunlar, id_adi), sutun_yeri(sutunlar, x_adi), sutun_yeri(sutunlar, y_adi)
    for ad in _RNN_YENI_ADLAR:
        yeni_sutun(sutunlar, ad)
    baslangic_id = request["start_id"]
    if not isinstance(baslangic_id, str):
        raise ValueError("start_id metin degil")
    donus = request.get("return_to_start", False)
    if not isinstance(donus, bool):
        raise ValueError("return_to_start bool degil")
    basamak = request["decimals"]
    if not isinstance(basamak, int) or isinstance(basamak, bool) or not 0 <= basamak <= 8:
        raise ValueError("decimals")
    if not 1 <= len(satirlar) <= _RNN_EN_COK_SATIR:
        raise ValueError("satir sayisi")

    noktalar, yer = [], {}
    for sira, satir in enumerate(satirlar):
        kimlik = satir[i_yer]
        if kimlik == "":
            raise ValueError("bos kimlik")
        if kimlik in yer:
            raise ValueError("yinelenen kimlik")
        yer[kimlik] = sira
        noktalar.append((_rnn_koordinat(satir[x_yer]), _rnn_koordinat(satir[y_yer])))
    if baslangic_id not in yer:
        raise ValueError("start_id tabloda yok")

    mevcut = yer[baslangic_id]
    duzen, kareler = [mevcut], [0]
    kalan = [i for i in range(len(noktalar)) if i != mevcut]  # satır sırasıyla
    while kalan:
        en_iyi_k, en_iyi_kare = 0, _rnn_kare(noktalar[mevcut], noktalar[kalan[0]])
        for k in range(1, len(kalan)):
            kare = _rnn_kare(noktalar[mevcut], noktalar[kalan[k]])
            if kare < en_iyi_kare:  # eşitlikte satır sırası önce olan kalır
                en_iyi_k, en_iyi_kare = k, kare
        mevcut = kalan.pop(en_iyi_k)
        duzen.append(mevcut)
        kareler.append(en_iyi_kare)
    if donus:
        duzen.append(duzen[0])
        kareler.append(_rnn_kare(noktalar[mevcut], noktalar[duzen[0]]))

    yeni, toplam = [], Decimal(0)
    for numara, (sira, kare) in enumerate(zip(duzen, kareler), start=1):
        bacak = _rnn_kok(kare)
        toplam = BAGLAM.add(toplam, bacak)
        yeni.append(list(satirlar[sira]) + [str(numara), _rnn_yaz(bacak, basamak), _rnn_yaz(toplam, basamak)])
    return {"table": {"columns": sutunlar + list(_RNN_YENI_ADLAR), "rows": yeni}}
