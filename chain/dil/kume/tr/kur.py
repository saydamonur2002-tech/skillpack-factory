"""Türkçe kümeleri kök sözlüğünden kurar (deney, 23 Ara 2026). Kullanım: python3 kur.py  (bu klasörde)

Usta: "basit küme mimarisi". Türkçe ayrı katmandır; kökler türüne göre ayrı kümelere konur. Tür sözlüğün kendi
işaretinden gelir, tahmin yok: [P:...] işareti varsa o; işaret yoksa -mek/-mak ile biten fiil, geri kalan ad.
Her kümenin asalları 2'den başlar; kümeler birbirini okumaz; köprü etiket adıdır ("kopru": kod parçası tablosundaki
özellik adı). fiil -> eylem, sıfat -> nitelik, ad -> nesne; öteki türlerin köprüsü kendi tür adıdır (usta, 23 Ara:
"eşlestir.semboller ile dili. tanımlama arayüzün görevi.sen sadece mimariyi bagla"): hangi kod parçasına oturacaklarını
bu dosya söylemez, eşleşmeyi arayüz arar.
Ekler ayrı kümedir (usta: "ekleri ayrı bir küme olarak yap"): kume-ek.json; asalları 2'den başlar, köke karışmaz.
Gramer hafızada veridir (usta: "grameri hafızaya ekle"): gramer.json; ek sırası ve hangi ekin hangi türe geldiği.
İkisi de repodaki kök bulma betiğinin tablolarından üretilir (skillchain/dil_adim/kok_bulma.py), elle yazılmaz.
Bir küme en çok 4.096 satır tutar (Leibniz okuyucunun sınırı); aşan tür sırayla bölünür: ad-1, ad-2, ..."""
import json
import re
import sys
from pathlib import Path

BURASI = Path(__file__).resolve().parent
sys.path.insert(0, str(BURASI.parent.parent.parent))
from skillchain.dil_adim import kok_bulma as KB   # noqa: E402
SINIR = 4096
TUR = {"Adj": "sifat", "Noun": "ad", "Verb": "fiil", "Adv": "zarf", "Interj": "unlem", "Dup": "ikileme", "Conj": "baglac",
       "Punc": "noktalama", "Num": "sayi", "Postp": "edat", "Det": "belirtec", "Pron": "zamir", "Ques": "soru"}
KOPRU = {"fiil": "eylem", "sifat": "nitelik", "ad": "nesne"}

turler = {}
for satir in (BURASI / "master-dictionary.dict").read_text(encoding="utf-8").splitlines():
    satir = satir.strip()
    if not satir or satir.startswith("#"):
        continue
    m = re.match(r"^(.*?)\s*(?:\[(.*)\])?$", satir)
    soz, isaret = m.group(1).strip(), m.group(2) or ""
    p = [x.strip()[2:] for x in isaret.split(";") if x.strip().startswith("P:")]
    if p:
        tur = TUR.get(re.split(r"[ ,]", p[0].strip())[0])
        if tur is None:
            continue
    else:
        tur = "fiil" if soz.endswith(("mek", "mak")) else "ad"
    if not soz or soz != soz.lower() or " " in soz:
        continue   # özel ad (büyük harfli) ve çok kelimeli girdi kümeye girmez
    if tur == "fiil" and soz.endswith(("mek", "mak")):
        soz = soz[:-3]   # fiil kökü mastarsız gövdedir (repodaki kök bulma böyle bekler)
    turler.setdefault(tur, set()).add(soz)

for eski in list(BURASI.glob("kume-*.json")) + [BURASI / "gramer.json"]:
    if not eski.exists():
        continue
    eski.unlink()
for eski in []:
    eski.unlink()
ozet = []
for tur in sorted(turler):
    kokler = sorted(turler[tur])
    parcalar = [kokler[i:i + SINIR] for i in range(0, len(kokler), SINIR)]
    for n, parca in enumerate(parcalar, 1):
        ad = tur + ("-" + str(n) if len(parcalar) > 1 else "")
        kopru = KOPRU.get(tur, tur)
        k = {"kume": "tr/" + ad, "tur": tur, "ozellikler": {kopru: 2}, "kopru": kopru, "satir_siniri": SINIR, "kokler": parca}
        (BURASI / ("kume-" + ad + ".json")).write_text(json.dumps(k, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
        ozet.append((ad, len(parca), kopru))

# ---- ek kümesi: repodaki ek tablosundan (EK_TABLOSU, KISI_I, KISI_II). Her ek bir özellik, asallar 2'den.
def asallar():
    n = 2
    while True:
        if all(n % d for d in range(2, int(n ** 0.5) + 1)):
            yield n
        n += 1


ekler = dict(KB.EK_TABLOSU)
for kisi in KB.KISILER:
    ekler[kisi] = "I. tip: " + (KB.KISI_I[kisi] or "(eksiz)") + "; II. tip: " + (KB.KISI_II[kisi] or "(eksiz)")
ek_kume = {"kume": "tr/ek", "tur": "ek", "kopru": "ek adı", "satir_siniri": SINIR,
           "kaynak": "skillchain/dil_adim/kok_bulma.py: EK_TABLOSU, KISI_I, KISI_II (repodaki kök bulma betiği)",
           "ozellikler": dict(zip(ekler, asallar())), "ekler": ekler,
           "kapsanmayan": {"_aciklama": "Repodaki ek tablosunda OLMAYAN ekler; bu kümede yoktur, ayrılamaz. Liste sınavda görülenlerden ve ustanın notundan; tam değildir.",
                           "ekler": ["-DIr / -t (ettirgen: çalış-tır, başla-t)", "-sA (koşul: var-sa, önemli-yse)", "-ki (ilgi: bugün-kü, sıra-da-ki)",
                                     "-(y)AbIl (yeterlik: ver-ebil-se)", "-Il / -In (edilgen: göster-il-iyor)", "-DIk / -(y)An (ortaç: paylaş-tığ-ım, beğen-en)",
                                     "-sIz / -lI (yapım: gluten-siz)", "-mAdAn, -(y)IncA, -(y)Ip (ulaç)"]}}
(BURASI / "kume-ek.json").write_text(json.dumps(ek_kume, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

# ---- gramer: ek sırası ve hangi ekin hangi türe geldiği; kök bulma betiğinin zincir kurallarının veri hâli.
gramer = {"kume": "tr/gramer", "kaynak": "skillchain/dil_adim/kok_bulma.py: ad_zincirleri, fiil_zincirleri, IYELIKLER, HALLER, ZAMANLAR, KISILER",
          "_okuma": "kalıp: ek adları sırayla; sonu ? olan yer boş kalabilir; adı bir grup olan yere grubun her üyesi gelir.",
          "gruplar": {"iyelik": KB.IYELIKLER, "hal": KB.HALLER, "zaman": KB.ZAMANLAR, "kisi": KB.KISILER},
          "kaliplar": {"ad": [["cogul?", "iyelik?", "hal?"]],
                       "fiil": [[], ["mastar"], ["olumsuz", "mastar"], ["olumsuz"], ["emir_2c"], ["emir_2c_kibar"], ["olumsuz?", "zaman", "kisi"]]}}
(BURASI / "gramer.json").write_text(json.dumps(gramer, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def zincirler(g, tur):
    cikti = []
    for kalip in g["kaliplar"][tur]:
        dizi = [[]]
        for yer in kalip:
            bos = yer.endswith("?")
            ad = yer.rstrip("?")
            secenek = ([None] if bos else []) + list(g["gruplar"].get(ad, [ad]))
            dizi = [d + ([s] if s else []) for d in dizi for s in secenek]
        cikti += dizi
    return cikti


assert zincirler(gramer, "ad") == KB.ad_zincirleri(), "gramer verisi kök bulmanın ad zincirleriyle aynı değil"
assert zincirler(gramer, "fiil") == KB.fiil_zincirleri(KB.ZAMANLAR, emir=True), "gramer verisi fiil zincirleriyle aynı değil"
print("ek kümesi:", len(ekler), "ek; gramer: ad", len(zincirler(gramer, "ad")), "zincir, fiil", len(zincirler(gramer, "fiil")), "zincir (kök bulma betiğiyle aynı)")
for ad, n, kopru in ozet:
    print(ad, n, kopru or "-")
print("küme:", len(ozet), "kök:", sum(n for _, n, _ in ozet))
