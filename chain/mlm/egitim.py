"""Eğitim sınaması: sentetik olguları modele verir, çıktıyı olgunun beklenen çıktısıyla karşılaştırır.

Eğitim ağırlık, parametre ya da sıklık üretmez. Öğretilen şey arşive yazılan yöntemdir (araç, kullanımı, adımlar);
bu dosya yalnız öğretilmiş arşivi olgularla sınar. Arşive yöntem eklemek ustanın işidir; burada yapılmaz.

Olgu: {"ad": ad, "komut": metin, "data": {ad: metin}, "beklenen": {"durum": "gecti" | "bilmiyorum", "metin": metin | None}}
Kullanım (chain/ içinden): python3 mlm/egitim.py mlm/ornek/arsiv.json mlm/ornek/olgular.json
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from mlm import zincir  # noqa: E402


def sina(arsiv, olgular, araclar=None):
    """Dönüş: {"olgular": [{"ad", "uydu", "cikti": {"durum", "metin"}}], "puan": {"is", "hata", "bilmiyorum"}}.
    Burada iş = sınanan olgu, hata = çıktısı beklenene uymayan olgu, bilmiyorum = beklendiği gibi bilmiyorum diyen
    olgu (iş yapılmadı)."""
    satirlar, kayitlar = [], []
    for o in olgular:
        t = zincir.tur(o["komut"], o["data"], arsiv, araclar)
        cikti = {"durum": t["durum"], "metin": t["metin"]}
        uydu = cikti == o["beklenen"]
        satirlar.append({"ad": o["ad"], "uydu": uydu, "cikti": cikti})
        kayitlar.append("kaldi" if not uydu else "bilmiyorum" if cikti["durum"] == "bilmiyorum" else "gecti")
    return {"olgular": satirlar, "puan": zincir.beceri("mlm-puanla")({"kayitlar": kayitlar})}


if __name__ == "__main__":
    arsiv, olgular = (json.loads(Path(p).read_text(encoding="utf-8")) for p in sys.argv[1:3])
    rapor = sina(arsiv, olgular)
    print(json.dumps(rapor, ensure_ascii=False, indent=1))
    sys.exit(1 if rapor["puan"]["hata"] else 0)
