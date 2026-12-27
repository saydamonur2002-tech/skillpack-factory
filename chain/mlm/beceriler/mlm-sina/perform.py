"""mlm-sina (yapılandırıcı): çıktıyı sınar.

Girdi : {"kalip": metin, "adim_yerleri": [yöntemin adımlarının doldurduğu yer adları],
         "yerler": {yer adı: {"deger": metin, "kaynak": "data" | "arac"}}, "metin": sınanan çıktı}
Sonuç : {"durum": "gecti"} | {"durum": "kaldi", "neden": "adimsiz-yer" | "kaynaksiz-yer" | "metin-uymuyor"}
Kural : çıktı geçer, ancak (1) kalıptaki her yer yöntemin bir adımınca doldurulmuşsa, (2) her değerin kaynağı
        data ya da araçsa, (3) metin kalıbın sözleri ile bu değerlerin kalıptaki sırayla dizilmesinden ibaretse.
        Çıktının dünyaya göre doğruluğunu sınamaz; yalnız çıktının seçilen yöntemden ve eldeki datadan çıktığını.
"""
import re

_YER = re.compile(r"\{([A-Za-z0-9_-]+)\}")


def perform(request):
    if not isinstance(request, dict) or set(request) != {"kalip", "adim_yerleri", "yerler", "metin"}:
        raise ValueError("istek alanlari")
    kalip, adim_yerleri, yerler, metin = (request[a] for a in ("kalip", "adim_yerleri", "yerler", "metin"))
    if not isinstance(kalip, str) or not kalip or not isinstance(metin, str) or not isinstance(adim_yerleri, list) \
            or not all(isinstance(a, str) and a for a in adim_yerleri) or not isinstance(yerler, dict):
        raise ValueError("alan turleri")
    for v in yerler.values():
        if not isinstance(v, dict) or set(v) != {"deger", "kaynak"} or not isinstance(v["deger"], str) \
                or not isinstance(v["kaynak"], str):
            raise ValueError("yer")
    konum, son = 0, 0
    for m in _YER.finditer(kalip):
        ad = m.group(1)
        if ad not in adim_yerleri or ad not in yerler:
            return {"durum": "kaldi", "neden": "adimsiz-yer"}
        if yerler[ad]["kaynak"] not in ("data", "arac"):
            return {"durum": "kaldi", "neden": "kaynaksiz-yer"}
        for beklenen in (kalip[son:m.start()], yerler[ad]["deger"]):
            if not metin.startswith(beklenen, konum):
                return {"durum": "kaldi", "neden": "metin-uymuyor"}
            konum += len(beklenen)
        son = m.end()
    if metin[konum:] != kalip[son:]:
        return {"durum": "kaldi", "neden": "metin-uymuyor"}
    return {"durum": "gecti"}
