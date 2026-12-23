"""Kümenin ilkesi: her kümenin kendi başına tuttuğu kayıt yeri.

Usta, 17 Aralık 2026 (Notion, Ana sohbet 07:15–08:22):
  07:28 "Kural=>tekrar yok =>basit küme ile iş konulara bölünür ve yaptırılır ... =>zincir de kayıt tutulmaz.
         =>girdi çıktı aktarımı kullanılır."
  07:56 "İlkelere =>görev ayrısması verecez. Basit ve tekrarlı işleri paylastırarak çözücez. gereksiz olanlar
         tekrsr ettirmeyiz."
  08:22 "Evet seçimleri kaldor. Kuralım tek olsun."
Usta, 23 Aralık 2026: arayüzün yeni tanımı budur ("Evet bu, ona göre kur ve test et").

Tek kural: ilke aynı işi ikinci kez yaptırmaz. Her kümenin ilkesi kendi dosyasıdır; küme yalnız kendine gelen işi
hatırlar; merkez yoktur; kümeler birbirinin ilkesini okumaz. Zincir kayıt tutmaz: bu modül dışında arayüz hafızaya
yazmaz, tur girdiyi çıktıya aktarır."""
import json
from pathlib import Path


def _dosya(hafiza, kume):
    return Path(hafiza) / "ilke" / (kume.replace("/", "_") + ".json")


def yap(hafiza, kume, is_adi, hesap):
    """Kümeye bir iş verir. Dönüş: (sonuç, tekrar). İş kümenin ilkesinde varsa yeniden yapılmaz, ilk sonucu döner
    (tekrar=True). Yoksa yapılır (hesap()) ve yalnız o kümenin ilkesine yazılır. hafiza None ise ilke yoktur."""
    if hafiza is None:
        return hesap(), False
    p = _dosya(hafiza, kume)
    ilke = json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {}
    if is_adi in ilke:
        return ilke[is_adi], True
    sonuc = hesap()
    ilke[is_adi] = sonuc
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(ilke, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    return sonuc, False


def bilir(hafiza, kume, is_adi):
    """İş kümenin ilkesinde var mı (yazmadan bakar)."""
    p = _dosya(hafiza, kume)
    return p.is_file() and is_adi in json.loads(p.read_text(encoding="utf-8"))
