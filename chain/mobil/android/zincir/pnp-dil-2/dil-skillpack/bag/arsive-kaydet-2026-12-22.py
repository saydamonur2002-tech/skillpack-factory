import json, hashlib, sys
from pathlib import Path
KOK = Path(sys.argv[1]); ES = KOK / "bag/skillpack-eslestirici-dil"
soz = json.loads((ES / "assets/sozluk.json").read_text("utf-8"))
satirlar = [json.loads(s) for s in (ES / "assets/arsiv.jsonl").read_text("utf-8").splitlines() if s]
plan = json.loads((KOK / "bag/sohbet-plani.json").read_text("utf-8"))
D, T, SZ = "dil-kodu", "tumce", "sozcuk"
YENI = {  # paket: (küme, işlev, işlev açıklaması, girdi etiketleri, çıktı alanı, çıktı etiketi)
 "skillpack-dil-selamlama": ("dil/sohbet", "dil-selamlama", "Tümcenin selam olup olmadığını bulur", {"dil": D, "tumce": T}, "durum", "selamlama-durumu"),
 "skillpack-dil-persona": ("dil/sohbet", "dil-persona", "Arketipin yuvaya göre hitap işaretini verir", {"dil": D, "arketip": "arketip-adi", "yuva": "persona-yuvasi"}, "durum", "persona-durumu"),
 "skillpack-dil-tumce-dizme": ("dil/sohbet", "dil-tumce-dizme", "Öğeleri kurala göre tümceye dizer", {"dil": D, "ogeler": "tumce-ogeleri"}, "durum", "tumce-dizme-durumu"),
 "skillpack-dil-bildirme-karsilik": ("dil/sohbet", "dil-bildirme-karsilik", "Bildirme tümcesine öznel yuvaya göre karşılık seçer", {"oznel": "oznel-yuva-sonucu"}, "durum", "bildirme-karsilik-durumu"),
 "skillpack-dil-baglam-surekliligi": ("dil/sohbet", "dil-baglam-surekliligi", "Nesneyi oturum bağlamıyla sürdürür ya da sorar", {"dil": D, "nesne": "istenen-nesne", "baglam": "oturum-baglami"}, "durum", "baglam-surekliligi-durumu"),
 "skillpack-dil-rol-atama": ("dil/sohbet", "dil-rol-atama", "Dil oyunundaki kavramlara rol atar, ağacı kurar", {"dil": D, "oyun": "dil-oyunu-listesi", "tur": "dil-oyunu-turu", "nesne": "baglam-nesnesi", "kokler": "kok-tablosu"}, "durum", "rol-atama-durumu"),
 "skillpack-dil-soru-cevap": ("dil/sohbet", "dil-soru-cevap", "Soruyu oturum kaydına göre cevaplar", {"agac": "rol-agaci", "soru_ekleri": "soru-eki-listesi", "kayit": "oturum-kaydi"}, "durum", "soru-cevap-durumu"),
 "skillpack-dil-cekim-plani-tr": ("dil/sohbet", "dil-cekim-plani-tr", "Ağaçtan Türkçe çekim çağrılarını planlar", {"agac": "rol-agaci"}, "durum", "cekim-plani-durumu"),
 "skillpack-dil-iz-anlatim": ("dil/sohbet", "dil-iz-anlatim", "Yürütme izini önermelere çevirir", {"adimlar": "iz-adimlari", "yuklem": "cekimli-fiil"}, "durum", "iz-anlatim-durumu"),
 "skillpack-dil-soylem-bag": ("dil/sohbet", "dil-soylem-bag", "Önermeler arasına söylem bağı koyar", {"dil": D, "adimlar": "onerme-siralari"}, "durum", "soylem-bag-durumu"),
 "skillpack-dil-paragraf-kur": ("dil/sohbet", "dil-paragraf-kur", "Giriş, gelişme ve sonuçtan paragraf kurar", {"dil": D, "giris": "giris-tumcesi", "gelisme": "gelisme-tumceleri", "sonuc": "sonuc-tumcesi", "hedef": "sozcuk-hedefi"}, "durum", "paragraf-kur-durumu"),
 "skillpack-dil-internet-esle": ("dil/sohbet", "dil-internet-esle", "Bilinmeyen sözcüğü internet kaynağıyla eşler", {"sozcuk": SZ}, "durum", "internet-esle-durumu"),
 "github-blob-read": ("veri/kaynak", "github-blob-okuma", "GitHub deposundan blob içeriğini okur", {"owner": "github-sahibi", "repo": "github-deposu", "blob_sha": "git-blob-ozeti"}, "status", "http-durum-kodu"),
 "tiered-rate-apply": ("veri/tablo", "kademeli-oran", "Tabloya kademeli oran uygular", {"table": "ortak-tablo", "quantity_column": "miktar-sutunu", "tiers": "kademe-listesi", "output_column": "cikti-sutunu", "decimals": "ondalik-basamak"}, "table", "kademeli-tablo"),
}
ESKI = {"skillpack-dil-ad-cekimi": "ad-cekimi-durumu", "skillpack-dil-ek-cozumleme": "ek-cozumleme-durumu",
        "skillpack-dil-fiil-cekimi": "fiil-cekimi-durumu", "skillpack-dil-kok-bulma": "kok-bulma-durumu"}
def asal_sonraki(n):
    while True:
        n += 1
        if all(n % k for k in range(2, int(n ** .5) + 1)): return n
son = max(soz["ozellikler"].values())
def etiket(ad):
    global son
    if ad in soz["etiketler"] or ad in soz["takma_adlar"]: return
    assert ad not in soz["ozellikler"], ad
    son = asal_sonraki(son); soz["ozellikler"][ad] = son; soz["etiketler"][ad] = [ad]
def islev(ad):
    global son
    if ad in soz["islevler"]: return
    oz = ad if ad not in soz["ozellikler"] else "islev:" + ad
    son = asal_sonraki(son); soz["ozellikler"][oz] = son; soz["islevler"][ad] = [oz]
kimlikler = {s["kimlik"].split("@")[0]: s for s in satirlar}
sorgular = {}
for ad, (kume, isl, aciklama, girdi, calan, cetiket) in YENI.items():
    assert ad not in kimlikler, ad
    m = KOK / "paketler" / ad / "manifest.json"
    man = json.loads(m.read_text("utf-8"))
    sema = json.loads((KOK / "paketler" / ad / "schema/input.schema.json").read_text("utf-8"))
    assert set(sema.get("required", [])) <= set(girdi), (ad, sema.get("required"))
    for e in list(girdi.values()) + [cetiket]: etiket(e)
    islev(isl)
    satirlar.append({"belirsiz": None, "bicim": None, "cikti": {calan: cetiket}, "girdi": girdi, "islev": aciklama,
                     "islev_etiketi": isl, "istege_bagli_girdi": {},
                     "kanit": {"karar": "USTA_ONAYI_BEKLIYOR", "not": "sohbet planı eşleştiriciye çevrilirken kaydedildi (22 Ara 2026); etiketleri Claude yazdı, fabrika doğrulaması ve usta onayı yok", "on_test": "PASS", "truth_level": "sozlesme"},
                     "kimlik": f"{ad}@{man['version']}", "kume": kume,
                     "ozet": {"sha256": hashlib.sha256(m.read_bytes()).hexdigest(), "tur": "manifest"}})
    kimlikler[ad] = satirlar[-1]
for ad, cetiket in ESKI.items():
    etiket(cetiket); kimlikler[ad]["cikti"]["durum"] = cetiket
for ad in list(YENI) + list(ESKI):
    s = kimlikler[ad]
    calan = "durum" if "durum" in s["cikti"] else YENI[ad][4]
    sorgular[ad] = {"cikti": s["cikti"][calan], "girdiler": s["girdi"], "islev": s["islev_etiketi"],
                    "kabul": "gelistirme", "maks_derinlik": 1, "uygulama": s["kume"].split("/")[0]}
soz["_sohbet_eki"] = "22 Ara 2026: sohbet planındaki paketlerin eşleştiriciyle seçilmesi için 14 paketin etiketleri ve işlevleri, 4 kayıtlı paketin durum çıktısı (her biri tek yeni özellik, sıradaki asallar). Claude yazdı, usta onayı bekliyor."
(ES / "assets/sozluk.json").write_text(json.dumps(soz, ensure_ascii=False, indent=1) + "\n", "utf-8")
ham = [s for s in (ES / "assets/arsiv.jsonl").read_text("utf-8").splitlines() if s]
cik = []
for i, s in enumerate(satirlar):   # değişmeyen satır aynen kalır; değişen ve yeni satırlar dil kayıtlarının yazımıyla
    cik.append(ham[i] if i < len(ham) and json.loads(ham[i]) == s else json.dumps(s, ensure_ascii=False, sort_keys=True))
(ES / "assets/arsiv.jsonl").write_text("".join(x + "\n" for x in cik), "utf-8")
plan["sorgular"] = sorgular
plan["sorgu_vektoru"] = plan["yuva"]["vektor"]
(KOK / "bag/sohbet-plani.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(len(satirlar), son)
