"""Dört vektör-beceri: kural ustanın tümcesidir, olduğu gibi; fazlası değil.

Usta (23 Aralık 2026): "Şimdi=>4 beceride ki bütün kural /varsayımları kaldır." / "Cümlemi oldugu gibi kural yap.
faxlası deil."  Ustanın dosyası S8: "Q ⇒ Ne istiyor? ⇒ 4 vektör-beceri"; S6: "Her parça kendi işini yapar."

Her vektörün kuralı ustanın 19 Aralık 2026 tümcesidir (YUVALAR, aynen). Vektör yalnız o tümcede açıkça yazanı
uygular; tablo, liste, sıra, eşik ya da adlandırma eklenmez. Bilgi yalnız bu dalın dil kümesinden gelir: her sözün
kökü, türü ve ekleri (arayüzün söz kayıtları; en az ekli aday ayrışımlar). Adaylar arasında seçim yapılmaz.
Tümcenin gerektirdiği bilgi dil kümesinde yoksa vektör "bilmiyorum" der ve neyin eksik olduğunu yazar.

Tümceden alınan (tırnak içi ustanın sözü):
  Wittgenstein  "kavram tümceye göre ayrı işleve yönelir"  -> her kavramın (kök) bu tümcedeki işlevi: türü ve ekleri
                Uygulanmayan: "terim basit örnekler ile aktarılır", "aktarılan işi oyunlastırır" (nasıl yapılacağı
                tümcede yazmıyor).
  Weisgerber    "baglama (gramere) göre değişir", "evrensel bir orm yoktur"  -> kavramın anlamı için sabit tablo
                yoktur; anlam kavramın bu tümcedeki bağlamıdır: tümcedeki öteki kavramlar, sırasıyla
                Uygulanmayan: "diger dillere göre degişkenlik" (yalnız Türkçe var).
  Heidegger     "sual hangi nesneyi istiyorsa o verilier"  -> tümcedeki nesne: dil kümesinin belirtme (nesne) hâli
                verdiği söz;  "karsıt olarak aktarılan komut geri yansıtılır" -> olumsuz kurulan emir geri verilir
  Ponty         "subjektif durum bildiren kavramlar", "olumsuz kavrama", "olumlu kavrama"  -> hangi kavramın öznel,
                olumlu ya da olumsuz olduğu dil kümesinde yazmıyor; vektör bilmiyorum der. Öneri tümcesi uydurulmaz.
"""

YUVALAR = [      # ad ve etiket eski arayüzdeki gibidir; kural ustanın sözüdür (19 Aralık 2026, aynen)
    {"ad": "oyun", "etiket": "Wittgenstein (yapı, dil oyunu)",
     "kural": "wittgenstein=>terim basit örnekler ile aktarılır/dilin bir çok kullaım biçim amaclanır.yani kavram "
              "tümceye göre ayrı işleve yönelir/buna dilin oyunu denir.dil herseyi söylemez.aktarılan işi oyunlastırır."},
    {"ad": "anlam", "etiket": "Weisgerber (anlam, yön)",
     "kural": "weisgerber=>dil diıs dünya ile gerçeklik arasında ara dünyadadır.aktarılan tümcenin kavramın anlmaı "
              "diger dillere göre degişkenlik gösterir.evrensel bir orm yoktur.baglama (gramere) göre değişir"},
    {"ad": "nesne", "etiket": "Heidegger (istenen nesne)",
     "kural": "heidegger=>sual hangi nesneyi istiyorsa o verilier.(karsıt olarak aktarılan konut geri yansıtılır) "
              "dil varlığı yansıtır"},
    {"ad": "öznel", "etiket": "Ponty (öznel durum, öneri)",
     "kural": "ponty=>subjektif durum bildiren kavramlar nedensellik dısı tutulur.fenomon dünya görüşü olumsuz "
              "kavrama giderse saglık önerisi sunulur.(kural) .olumlu kavrama giderse (karsıt öneri sunulur(şüphe)"},
]
_KURAL = {y["ad"]: y["kural"] for y in YUVALAR}


def _kucuk(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def _bilmiyorum(ad, neden):
    return {"durum": "bilmiyorum", "neden": neden, "kural": _KURAL[ad]}


def vektorler(mesaj, sozler):
    """Dört vektör. sozler: arayüzün söz kayıtları ({"soz", "aday_ayrisimlar": [{"kok", "tur", "ekler"}]})."""
    kavramlar = []      # dil kümesinin tanıdığı sözler, sırasıyla
    for s in sozler:
        if s["aday_ayrisimlar"]:
            kavramlar.append({"sozcuk": s["soz"], "kavram": "/".join(sorted({_kucuk(a["kok"]) for a in s["aday_ayrisimlar"]})),
                              "adaylar": s["aday_ayrisimlar"]})
    if not kavramlar:
        return {y["ad"]: _bilmiyorum(y["ad"], "kavram-yok") for y in YUVALAR}
    # Wittgenstein: "kavram tümceye göre ayrı işleve yönelir" — kavramın bu tümcedeki işlevi türü ve ekleridir
    oyun = []
    for k in kavramlar:
        islevler = []
        for a in k["adaylar"]:
            islev = " ".join([a["tur"]] + a["ekler"])
            if islev not in islevler:
                islevler.append(islev)
        oyun.append({"sozcuk": k["sozcuk"], "kavram": k["kavram"], "islev": islevler})
    # Weisgerber: "baglama (gramere) göre değişir" — kavramın anlamı bu tümcedeki bağlamıdır: öteki kavramlar, sırayla
    anlam = [{"sozcuk": k["sozcuk"], "kavram": k["kavram"],
              "baglam": [o["kavram"] for o in kavramlar if o is not k]} for k in kavramlar]
    # Heidegger: "sual hangi nesneyi istiyorsa o verilier" — dil kümesinin nesne (belirtme) hâli verdiği sözler;
    # "karsıt olarak aktarılan komut geri yansıtılır" — olumsuz kurulan emir geri verilir
    nesneler = [{"sozcuk": k["sozcuk"], "kavram": k["kavram"]} for k in kavramlar
                if any("acc" in a["ekler"] for a in k["adaylar"])]
    karsit = [{"sozcuk": k["sozcuk"], "kavram": k["kavram"]} for k in kavramlar
              if all("neg" in a["ekler"] and "imp" in a["ekler"] for a in k["adaylar"])]
    nesne = {"durum": "kesin", "kural": _KURAL["nesne"], "nesne": nesneler, "karsit": karsit} if nesneler or karsit \
        else _bilmiyorum("nesne", "nesne-yok")
    return {"oyun": {"durum": "kesin", "kural": _KURAL["oyun"], "oyun": oyun},
            "anlam": {"durum": "kesin", "kural": _KURAL["anlam"], "anlam": anlam},
            "nesne": nesne,
            "öznel": _bilmiyorum("öznel", "oznel-kavram-bilgisi-yok")}


def yazi(ad, r):
    """Vektörün arayüz satırındaki yazısı."""
    if r["durum"] != "kesin":
        return "bilmiyorum (" + r["neden"] + ")"
    if ad == "oyun":
        return "; ".join(o["kavram"] + " = " + " | ".join(o["islev"]) for o in r["oyun"])
    if ad == "anlam":
        return "; ".join(o["kavram"] + " ← " + (" + ".join(o["baglam"]) or "tek başına") for o in r["anlam"])
    return "; ".join((["istenen nesne: " + ", ".join(n["sozcuk"] for n in r["nesne"])] if r["nesne"] else []) +
                     (["geri yansıtılan: " + ", ".join(k["sozcuk"] for k in r["karsit"])] if r["karsit"] else []))
