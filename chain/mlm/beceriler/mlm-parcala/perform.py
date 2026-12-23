"""mlm-parcala (x = Girdi): komutu sıralı parçalara böler, her parçayı dil kümesindeki tanımına bağlar.

Girdi : {"komut": metin, "dil": {söz: sembol}}
Sonuç : {"durum": "tamam", "parcalar": [{"sira": 1.., "soz": söz, "sembol": sembol}]}
        {"durum": "bilmiyorum", "neden": "tanimsiz-soz", "sozler": [tanımı olmayan sözler, komuttaki sırayla]}
Kural : parça sınırı boşluktur; söz dil kümesinde yazıldığı gibi aranır (harf çevirme, ek ayırma, noktalama
        ayırma yok). Tanımsız tek söz bütün komutu "bilmiyorum" yapar; söz atlanmaz, benzerine bağlanmaz.
"""


def perform(request):
    if not isinstance(request, dict) or set(request) != {"komut", "dil"}:
        raise ValueError("istek alanlari")
    komut, dil = request["komut"], request["dil"]
    if not isinstance(komut, str) or not komut.split():
        raise ValueError("komut")
    if not isinstance(dil, dict) or not all(
            isinstance(s, str) and s and not any(h.isspace() for h in s) and isinstance(v, str) and v
            for s, v in dil.items()):
        raise ValueError("dil")
    sozler = komut.split()
    tanimsiz = [s for s in sozler if s not in dil]
    if tanimsiz:
        return {"durum": "bilmiyorum", "neden": "tanimsiz-soz", "sozler": tanimsiz}
    return {"durum": "tamam",
            "parcalar": [{"sira": i, "soz": s, "sembol": dil[s]} for i, s in enumerate(sozler, 1)]}
