"""mlm-puanla: yapılan işi puanlar (dili değil).

Girdi : {"kayitlar": ["gecti" | "kaldi" | "bilmiyorum", ...]}
Sonuç : {"is": yapılan iş sayısı, "hata": hatalı iş sayısı, "bilmiyorum": iş yapılmayan komut sayısı}
Kural : iş = gecti + kaldi; hata = kaldi. "bilmiyorum" iş değildir (iş yapılmamıştır), hata da değildir.
        Hesaplanan şey hata / iş'tir; pay ve payda tam sayı olarak verilir, bölme ve eşik uygulanmaz.
"""


def perform(request):
    if not isinstance(request, dict) or set(request) != {"kayitlar"} or not isinstance(request["kayitlar"], list) \
            or not all(k in ("gecti", "kaldi", "bilmiyorum") for k in request["kayitlar"]):
        raise ValueError("kayitlar")
    k = request["kayitlar"]
    return {"is": k.count("gecti") + k.count("kaldi"), "hata": k.count("kaldi"), "bilmiyorum": k.count("bilmiyorum")}
