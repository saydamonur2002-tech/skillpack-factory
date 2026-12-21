# ---------------------------------------------------------------- işlev
# Usta (21 Ara 2026 09:37): "Ardından: Zamansal sıralılık. Dolayısıyla: Mantıksal çıkarım. Bu yüzden: Nedensel ilişki.
#   Bir paketin diğerinden sonra gelmesi, onun çalışmasına neden olduğunu kanıtlamaz."
# Usta (21 Ara 2026 14:22): kodlama (C) dilinin sembollerinin bağlaç karşılığı var; paragraf buradan gelecek, kod (iş) metne çevrilecek.
# KOD (Claude'un, onay bekliyor): bağlaç assets/kod-bag.json tablosundan okunur (veri, koda gömülü değil).
#   İlişki yalnız kayıttan: kanit nedensel/cikarim ise tablonun "kanit" bölümü; değilse kaynaklar doluysa "veri",
#   yoksa "zamansal". Kayıtta olan yapı sıralı yürütmedir: ikisi de "kayit_sembol" ile ";" sembolüne gider.
#   Kayıtta olmayan yapının (if, while, for ...) sembolü kullanılmaz. İlk adımın bağı yok.
import json as _json
TABLO = _json.loads((KOK / "assets" / "kod-bag.json").read_text("utf-8"))


def islev_cagri(girdi):
    dil = girdi.get("dil", "tr")
    r = []
    for i, a in enumerate(girdi["adimlar"]):
        k = a.get("kanit")
        il = "nedensel" if k == "nedensel" else "cikarim" if k == "cikarim" else "veri" if a.get("kaynaklar") else "zamansal"
        sembol = TABLO["kayit_sembol"].get(il)
        bag = TABLO["kanit"][il][dil] if il in TABLO["kanit"] else TABLO["semboller"][sembol][dil]
        r.append({"sira": a["sira"], "iliski": il, "sembol": sembol, "bag": bag if i else None, "kaynaklar": a.get("kaynaklar") or []})
    return {"durum": "kesin", "baglar": r}
