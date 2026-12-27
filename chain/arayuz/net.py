"""Net: data anlık netten çekilir (ustanın dosyası S4: "[AI SDK] ⇒ Data = Anlık netten çekilir."; usta, 23 Aralık
2026: "şimdi s4 nete bagla.").

    cek(baslik) -> düz yazı | None

Kaynak: Türkçe Vikipedi'nin ham sayfa adresi (https://tr.wikipedia.org/wiki/<başlık>?action=raw; içerik CC BY-SA).
Başlık olduğu gibi sorulur; arama, sıralama ya da tahmin yapılmaz. Sayfa yönlendirmeyse hedefi bir kez izlenir.
Sayfa yoksa ya da anlam ayrımı sayfasıysa None döner; nete erişilemezse NetYok fırlar (Ulak "bilmiyorum" der).
Çekilen metin saklanmaz: tur boyunca hafızada kullanılır, diske ya da arşive yazılmaz.
Yalnız standart kitaplık kullanılır. İstek başlığında kullanıcıya ait hiçbir bilgi gönderilmez; gönderilen tek şey
komuttaki konu sözüdür (sayfa başlığı olarak).
"""
import re
import time
import urllib.error
import urllib.parse
import urllib.request

ADRES = "https://tr.wikipedia.org/wiki/{}?action=raw"
SURE = 20
SINIR = 2_000_000      # bayt; daha büyük sayfa okunmaz


class NetYok(Exception):
    """Nete ya da siteye erişilemedi (bağlantı yok, site reddetti)."""


def _ham(baslik, adres=ADRES):
    """Sayfanın viki yazımı | None (sayfa yok) ; erişilemezse NetYok. 429 (çok istek) yanıtında sitenin söylediği
    süre kadar (en çok 30 sn) beklenip en çok iki kez yeniden denenir."""
    istek = urllib.request.Request(adres.format(urllib.parse.quote(baslik.replace(" ", "_"), safe="")),
                                   headers={"User-Agent": "arayuz-ulak/0.1 (generic client)"})
    for deneme in range(3):
        try:
            with urllib.request.urlopen(istek, timeout=SURE) as yanit:
                veri = yanit.read(SINIR + 1)
            return None if len(veri) > SINIR else veri.decode("utf-8", "replace")
        except urllib.error.HTTPError as hata:
            if hata.code == 404:
                return None
            if hata.code == 429 and deneme < 2:
                try:
                    bekle = min(30, int(hata.headers.get("Retry-After", "5")))
                except ValueError:
                    bekle = 5
                time.sleep(bekle + 1)
                continue
            raise NetYok(str(hata.code))
        except (urllib.error.URLError, OSError, ValueError) as hata:
            raise NetYok(type(hata).__name__)


def _kapali(metin, ac, kapa):
    """İç içe olabilen ac…kapa bloklarını atar (şablon {{…}}, tablo {|…|})."""
    cikti, derinlik, i = [], 0, 0
    while i < len(metin):
        if metin.startswith(ac, i):
            derinlik += 1
            i += len(ac)
        elif metin.startswith(kapa, i) and derinlik:
            derinlik -= 1
            i += len(kapa)
        else:
            if not derinlik:
                cikti.append(metin[i])
            i += 1
    return "".join(cikti)


def duz(viki):
    """Viki yazımı -> düz yazı. Atılanlar: yorum, kaynak notu, şablon, tablo, dosya ve kategori bağlantısı, başlık
    satırı, liste imi, biçim imi. Bağlantıda görünen yazı kalır ([[a|b]] -> b)."""
    m = re.sub(r"<!--.*?-->", "", viki, flags=re.S)
    m = re.sub(r"<ref[^>]*/>", "", m)
    m = re.sub(r"<ref[^>]*>.*?</ref>", "", m, flags=re.S)
    m = _kapali(_kapali(m, "{{", "}}"), "{|", "|}")
    m = re.sub(r"\[\[(?:Dosya|File|Resim|Image|Kategori|Category):[^\[\]]*(?:\[\[[^\[\]]*\]\][^\[\]]*)*\]\]", "", m)
    m = re.sub(r"\[\[(?:[^\[\]|]*\|)?([^\[\]]*)\]\]", r"\1", m)
    m = re.sub(r"\[https?://\S+ ([^\]]*)\]", r"\1", m)
    m = re.sub(r"\[https?://\S+\]", "", m)
    m = re.sub(r"<[^>]+>", "", m)
    m = m.replace("'''", "").replace("''", "").replace("&nbsp;", " ")
    satirlar = []
    for s in m.splitlines():
        s = s.strip()
        if not s or s.startswith("=") or s.startswith("|") or s.startswith("!"):
            continue
        satirlar.append(re.sub(r"\s+", " ", s.lstrip("*#:; ")))
    return "\n".join(s for s in satirlar if s)


def cek(baslik, adres=ADRES):
    """adres: ham sayfa adresi kalıbı (varsayılan Vikipedi; birincil kaynaklar için Vikikaynak)."""
    viki = _ham(baslik, adres)
    if viki is None:
        return None
    y = re.match(r"\s*#\s*(?:YÖNLENDİRME|YÖNLENDİR|REDIRECT)\s*:?\s*\[\[([^\]|#]+)", viki, flags=re.I)
    if y:
        viki = _ham(y.group(1).strip(), adres)
        if viki is None:
            return None
    if re.search(r"\{\{\s*(?:anlam ayrımı|anlam ayrim|disambig)", viki, flags=re.I):
        return None      # anlam ayrımı sayfası: hangi konunun istendiği belli değil, seçilmez
    return duz(viki) or None
