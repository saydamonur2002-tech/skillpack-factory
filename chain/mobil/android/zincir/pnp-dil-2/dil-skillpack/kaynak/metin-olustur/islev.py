# ---------------------------------------------------------------- işlev
# Usta (20 Ara 14:43): "metin olusturucu diye bir skilpqck yapalım". 14:45: "Arayüzden alsın. aktarma görevi var."
# Usta (20 Ara, chat şablon standardı): "klasık nötr ... giriş/gelişme /sonuc. basit görev=>girdi çıktı sonuc".
# KOD (Claude'un yazdığı, ustanın kuralı değil): dil arayüzünün aktardığı parçalar değiştirilmeden tek paragrafa
#   dizilir. Giriş = aktarılan ilk satır; gelişme = kalan satırlar, sırasıyla; sonuç = başlık (arayüzün kararı).
#   Her parçanın sonunda nokta, soru ya da ünlem yoksa nokta konur; parçalar tek boşlukla birleşir.
#   Yeni sözcük, bilgi ya da yorum eklenmez. Aktarılan parça yoksa bilmiyorum.

SINIR_PARAGRAF = 16000


def _parca(s):
    s = s.strip()
    if not s:
        return ""
    return s if s[-1] in ".?!" else s + "."


def islev_cagri(girdi):
    satirlar = [p for p in (_parca(s) for s in (girdi["satirlar"] or [])) if p]
    baslik = _parca(girdi["baslik"] or "")
    if not satirlar and not baslik:
        return {"durum": "bilmiyorum", "neden": "aktarilan-parca-yok", "paragraf": ""}
    giris, gelisme = (satirlar[0], satirlar[1:]) if satirlar else ("", [])
    paragraf = " ".join(p for p in [giris, *gelisme, baslik] if p)
    if len(paragraf) > SINIR_PARAGRAF:
        return {"durum": "bilmiyorum", "neden": "paragraf-uzun", "paragraf": ""}
    return {"durum": "kesin", "paragraf": paragraf, "bolumler": {"giris": giris, "gelisme": gelisme, "sonuc": baslik}}
