"""Dört vektör-beceri: kuralı usta yazdı; olduğu gibi, fazlası değil.

Usta (23 Aralık 2026): "Şimdi=>4 beceride ki bütün kural /varsayımları kaldır." / "Cümlemi oldugu gibi kural yap.
faxlası deil." / "Tamam kuralı ben yazacam bekle" — ardından aşağıdaki tümceleri yazdı. YUVALAR içindeki "kural"
alanları o tümcelerdir, harfi harfine (yazım düzeltilmedi). Önceki 19 Aralık tümceleri ve onlardan çıkarılan her şey
kaldırıldı. Ustanın dosyası S8: "Q ⇒ Ne istiyor? ⇒ 4 vektör-beceri"; S6: "Her parça kendi işini yapar."

Vektör YÖNERGEDİR: okur ve bildirir; seçmez, elemez, karar vermez (usta: "vektorlerin yönerge olduguny seçimin
eşlestirici arayüze<ulaga> ait oldıgunu unutma."; dosya S7 "Tek iş = Vektör = Yönerge"). Seçim eşleştirici arayüzün,
yani Ulak'ındır (arayuz/kopru.py ulak_is_ve_konu, ulak_secer).

Vektör yalnız tümcede açıkça yazanı uygular; tablo, liste, eşik, adlandırma eklenmez. Bilgi yalnız bu dalın dil
kümesinden gelir: her sözün kökü, türü ve ekleri (arayüzün söz kayıtları; en az ekli aday ayrışımlar). Adaylar
arasında seçim yapılmaz. Tümcenin gerektirdiği bilgi dil kümesinde yoksa vektör "bilmiyorum" der.

Tümceden uygulanan (Claude'un okuması; tırnak içi ustanın sözü):
  Wittgenstein  "Kavram sadece istenen seyi yansıtır"      -> tümcenin kavramları (kökler), sırasıyla; başka bir şey değil
  Weisgerber    "Gramer baglamı kurar."                     -> tümcenin gramer bağlamı: her sözün türü ve ekleri, sırasıyla
  Heidegger     "Tümcenşn hitap ettigi nesneyi bilirler."   -> dil kümesinin nesne (belirtme) hâli verdiği söz
                "Özne-nesne ilişkisini belirtir"            -> özne: eylemin kişi eki (dil kümesinde yazıyorsa)
  Ponty         "Olumsuz öznel kavrama hitaben öneri sunar." "Olumlu kavrama karşıt öneri sunar."
                -> hangi kavramın öznel, olumlu ya da olumsuz olduğu ve önerinin ne olduğu dil kümesinde ve tümcede
                   yazmıyor; vektör bilmiyorum der, öneri uydurulmaz
Uygulanmayan (nasıl yapılacağı tümcede yazmıyor; ustanın sözü olarak kuralda durur): "Basit ve güvenilir tümceler
<yazılan epistemeler> dogru ise işlevlidir", "Dil gramere uyar.gramer neden-sonuc ilişkisi ile yazılır .",
"sözün dikte ettigi cevabı değiştirir.", "Nesnel bir durum bildirme en tutarlı olandır.", "Mantık işlevseldir".
"""

YUVALAR = [      # ad ve etiket eski arayüzdeki gibidir; kural ustanın 23 Aralık 2026 tümceleridir, aynen
    {"ad": "oyun", "etiket": "Wittgenstein (yapı, dil oyunu)", "kural": [
        "Basit ve güvenilir tümceler <yazılan epistemeler> dogru ise işlevlidir",
        "Dil gramere uyar.gramer neden-sonuc ilişkisi ile yazılır .",
        "Kavram sadece istenen seyi yansıtır"]},
    {"ad": "anlam", "etiket": "Weisgerber (anlam, yön)", "kural": [
        "Gramer baglamı kurar.sözün dikte ettigi cevabı değiştirir.",
        "Nesnel bir durum bildirme en tutarlı olandır.",
        "Mantık işlevseldir"]},
    {"ad": "nesne", "etiket": "Heidegger (istenen nesne)", "kural": [
        "Tümcenşn hitap ettigi nesneyi bilirler.",
        "Özne-nesne ilişkisini belirtir"]},
    {"ad": "öznel", "etiket": "Ponty (öznel durum, öneri)", "kural": [
        "Olumsuz öznel kavrama hitaben öneri sunar.",
        "Olumlu kavrama karşıt öneri sunar."]},
]
_KURAL = {y["ad"]: y["kural"] for y in YUVALAR}
_KISI = ("1s", "2s", "3s", "1p", "2p", "3p")


def _kucuk(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def _bilmiyorum(ad, neden):
    return {"durum": "bilmiyorum", "neden": neden, "kural": _KURAL[ad]}


def vektorler(mesaj, sozler):
    """Dört vektör. sozler: arayüzün söz kayıtları ({"soz", "aday_ayrisimlar": [{"kok", "tur", "ekler"}]})."""
    bilinen = [s for s in sozler if s["aday_ayrisimlar"]]
    if not bilinen:
        return {y["ad"]: _bilmiyorum(y["ad"], "kavram-yok") for y in YUVALAR}
    kavram = lambda s: "/".join(sorted({_kucuk(a["kok"]) for a in s["aday_ayrisimlar"]}))

    def gramer(s):      # sözün türü ve ekleri; adaylar seçilmeden, hepsi
        g = []
        for a in s["aday_ayrisimlar"]:
            yazi = " ".join([a["tur"]] + a["ekler"])
            if yazi not in g:
                g.append(yazi)
        return g

    nesneler = [{"sozcuk": s["soz"], "kavram": kavram(s)} for s in bilinen
                if any("acc" in a["ekler"] for a in s["aday_ayrisimlar"])]
    # özne olabilecek söz: dil kümesinin yalın (eksiz) ad ya da zamir olarak da okuduğu söz
    yalinlar = [{"sozcuk": s["soz"], "kavram": kavram(s)} for s in bilinen
                if any(a["tur"].split(":")[0] in ("N", "Prn") and not a["ekler"] for a in s["aday_ayrisimlar"])]
    ozneler = []      # eylemin kişi eki: bütün adaylar eylemse ve aynı kişiyi veriyorsa
    for s in bilinen:
        kisiler = {next((e for e in a["ekler"] if e in _KISI), None) if a["tur"].split(":")[0] == "V" else None
                   for a in s["aday_ayrisimlar"]}
        if len(kisiler) == 1 and None not in kisiler:
            ozneler.append({"sozcuk": s["soz"], "kisi": kisiler.pop()})
    nesne = {"durum": "kesin", "kural": _KURAL["nesne"], "nesne": nesneler, "ozne": ozneler, "yalin": yalinlar} \
        if nesneler or ozneler or yalinlar else _bilmiyorum("nesne", "nesne-yok")
    return {"oyun": {"durum": "kesin", "kural": _KURAL["oyun"], "kavramlar": [kavram(s) for s in bilinen]},
            "anlam": {"durum": "kesin", "kural": _KURAL["anlam"],
                      "baglam": [{"sozcuk": s["soz"], "gramer": gramer(s)} for s in bilinen]},
            "nesne": nesne,
            "öznel": _bilmiyorum("öznel", "oznel-kavram-ve-oneri-bilgisi-yok")}


def yazi(ad, r):
    """Vektörün arayüz satırındaki yazısı."""
    if r["durum"] != "kesin":
        return "bilmiyorum (" + r["neden"] + ")"
    if ad == "oyun":
        return "kavramlar: " + " + ".join(r["kavramlar"])
    if ad == "anlam":
        return "gramer bağlamı: " + " + ".join("[" + " | ".join(b["gramer"]) + "]" for b in r["baglam"])
    return "; ".join((["nesne: " + ", ".join(n["sozcuk"] for n in r["nesne"])] if r["nesne"] else []) +
                     (["özne: " + ", ".join(o["kisi"] + " (" + o["sozcuk"] + ")" for o in r["ozne"])] if r["ozne"] else []) +
                     (["yalın: " + ", ".join(y["sozcuk"] for y in r["yalin"])] if r["yalin"] else [])) or "bilmiyorum (nesne-yok)"

