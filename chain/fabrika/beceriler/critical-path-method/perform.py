_CPM_CIKIS_ADLARI = ("es", "ef", "ls", "lf", "total_float", "critical")


def _cpm_istek_denetle(request, alanlar):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(alanlar):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _cpm_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _cpm_yaz(deger):
    """Kesin Decimal → en kısa metin (sondaki kesir sıfırları ve boş nokta atılır, -0 yok); 32 tam basamak sınırı."""
    if deger.is_zero():
        return "0"
    metin = format(deger, "f")
    if "." in metin:
        metin = metin.rstrip("0").rstrip(".")
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _cpm_istek_denetle(request, ("table", "activity_column", "duration_column", "predecessors_column"))
    is_adi = _cpm_ad(request["activity_column"])
    sure_adi = _cpm_ad(request["duration_column"])
    oncul_adi = _cpm_ad(request["predecessors_column"])
    if len({is_adi, sure_adi, oncul_adi}) != 3:
        raise ValueError("ayni sutun")
    sutunlar, satirlar = tablo_ac(request["table"])
    i_yer = sutun_yeri(sutunlar, is_adi)
    s_yer = sutun_yeri(sutunlar, sure_adi)
    o_yer = sutun_yeri(sutunlar, oncul_adi)
    for ad in _CPM_CIKIS_ADLARI:
        yeni_sutun(sutunlar, ad)

    # İş kimlikleri: boş değil, ';' içermez, birebir eşitlikle benzersiz.
    sira_no = {}
    for no, satir in enumerate(satirlar):
        kimlik = satir[i_yer]
        if kimlik == "" or ";" in kimlik:
            raise ValueError("gecersiz is kimligi")
        if kimlik in sira_no:
            raise ValueError("yinelenen is kimligi")
        sira_no[kimlik] = no

    sureler = []
    for satir in satirlar:
        sure = ondalik(satir[s_yer])
        if sure < 0:
            raise ValueError("negatif sure")
        sureler.append(sure)

    n = len(satirlar)
    onculler = [[] for _ in range(n)]  # satır no listesi, hücredeki ilk geçiş sırasıyla, yinelenen tek
    ardillar = [[] for _ in range(n)]
    for no, satir in enumerate(satirlar):
        hucre = satir[o_yer]
        if hucre == "":
            continue
        for parca in hucre.split(";"):
            if parca == "":
                raise ValueError("bos oncul parcasi")
            if parca not in sira_no:
                raise ValueError("bilinmeyen oncul")
            oncul = sira_no[parca]
            if oncul == no:
                raise ValueError("kendine oncul")
            if oncul not in onculler[no]:
                onculler[no].append(oncul)
                ardillar[oncul].append(no)

    # Topolojik sıra (Kahn); hazır işler satır sırasıyla işlenir, döngüde bazı işler sıraya girmez.
    kalan = [len(o) for o in onculler]
    topo = [no for no in range(n) if kalan[no] == 0]
    i = 0
    while i < len(topo):
        no = topo[i]
        i += 1
        for ardil in ardillar[no]:
            kalan[ardil] -= 1
            if kalan[ardil] == 0:
                topo.append(ardil)
    if len(topo) != n:
        raise ValueError("dongu")

    es, ef = [None] * n, [None] * n
    for no in topo:
        baslangic = Decimal(0)
        for oncul in onculler[no]:
            if ef[oncul] > baslangic:
                baslangic = ef[oncul]
        es[no] = baslangic
        ef[no] = BAGLAM.add(baslangic, sureler[no])
    proje = Decimal(0)
    for deger in ef:
        if deger > proje:
            proje = deger

    ls, lf = [None] * n, [None] * n
    for no in reversed(topo):
        bitis = proje
        if ardillar[no]:
            bitis = min(ls[ardil] for ardil in ardillar[no])
        lf[no] = bitis
        ls[no] = BAGLAM.subtract(bitis, sureler[no])

    yeni = []
    for no, satir in enumerate(satirlar):
        bolluk = BAGLAM.subtract(ls[no], es[no])
        if bolluk < 0:
            raise ValueError("negatif bolluk")
        yeni.append(satir + [_cpm_yaz(es[no]), _cpm_yaz(ef[no]), _cpm_yaz(ls[no]), _cpm_yaz(lf[no]),
                             _cpm_yaz(bolluk), "true" if bolluk.is_zero() else "false"])
    return {"table": {"columns": sutunlar + list(_CPM_CIKIS_ADLARI), "rows": yeni}}
