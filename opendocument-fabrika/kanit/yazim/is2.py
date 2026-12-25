from yaz import *
SPEC = json.loads((KAYNAK / "tests/fixtures/odt_document.json").read_text(encoding="utf-8"))
ISLER = [
 {"ad": "opendocument-create-minimal-odt", "betik": "create_minimal_odt", "tur": "odt",
  "aciklama": "Open Document Skills create_minimal_odt betiğiyle blok tarifinden (başlık, paragraf, liste, tablo) yeni bir ODT yazı belgesi üretir. Yapısı JSON olarak verilen bir belgenin ODT dosyası olarak oluşturulması gerektiğinde seçilir.",
  "gorev": "Bir blok tarifinden Open Document Skills'in `create_minimal_odt.py` betiğiyle yeni bir ODT belgesi üretilir.",
  "kaynak_aciklama": "Create a minimal ODT file from a JSON block specification.",
  "islev": "`spec`, betiğin JSON tarifidir (`title` ve `blocks`; blok türleri kaynağın örneğindeki gibidir). Sonuç üretilen belgedir (`odt_base64`).",
  "cagri": "spec.json cikti.odt", "dosyalar": '{"spec.json": json.dumps(girdi["spec"], ensure_ascii=False).encode("utf-8")}',
  "argumanlar": '[str(dizin / "spec.json"), str(dizin / "cikti.odt")]',
  "girdi": {"type": "object", "additionalProperties": False, "required": ["spec"], "properties": {"spec": {"type": "object"}}},
  "bolumler": ["baslik-paragraf-liste-tablo"],
  "kapsam": {"baslik-paragraf-liste-tablo": "Başlık, paragraf, liste ve tablo blokları içeren tarif (kaynağın odt_document.json örneği)."},
  "ornekler": [{"id": "odt-document", "case": "typical", "covers": ["baslik-paragraf-liste-tablo"], "input": {"spec": SPEC}}],
  "testler": ["tests/test_smoke.py"], "veriler": ["tests/fixtures/odt_document.json"],
  "ornek_yeri": "`test_odt_smoke`, `tests/fixtures/odt_document.json`",
  "sinirlar": "- Tarifteki yerel resim dosyaları pakette bulunmaz; örnek resimsizdir. Betiğin `--theme` seçeneği alınmadı.\n",
  "ogreti": "Sonuç, kaynak betiğin aynı tariften ürettiği belgedir."},
]
ISLER[0]["json_gerek"] = True
if __name__ == "__main__":
    for i in ISLER: print(yaz(i))
    belge = belge_spec(SPEC)
    ISLER2 = [
     {"ad": "opendocument-replace-text", "betik": "replace_text", "tur": "odt",
      "aciklama": "Open Document Skills replace_text betiğiyle bir ODT belgesindeki bir metni başka bir metinle değiştirir ve yeni belgeyi verir. Var olan bir ODT belgesinde bul-değiştir yapılması gerektiğinde seçilir.",
      "gorev": "Bir ODT belgesindeki metin Open Document Skills'in `replace_text.py` betiğiyle başka bir metinle değiştirilir.",
      "kaynak_aciklama": "Replace text in an ODT file.",
      "islev": "`odt_base64` belgenin Base64 metni, `old` aranan, `new` yerine yazılacak metindir. Sonuç değiştirilmiş belgedir (`odt_base64`).",
      "cagri": "girdi.odt <old> <new> -o cikti.odt", "dosyalar": '{"girdi.odt": base64.b64decode(girdi["odt_base64"])}',
      "argumanlar": '[str(dizin / "girdi.odt"), girdi["old"], girdi["new"], "-o", str(dizin / "cikti.odt")]',
      "girdi": {"type": "object", "additionalProperties": False, "required": ["odt_base64", "old", "new"],
                "properties": {"odt_base64": ODT, "old": {"type": "string", "minLength": 1}, "new": {"type": "string"}}},
      "bolumler": ["metin-bulunur"], "kapsam": {"metin-bulunur": "Aranan metin belgede geçer ve değiştirilir."},
      "ornekler": [{"id": "hello-odt", "case": "typical", "covers": ["metin-bulunur"], "input": {"odt_base64": belge, "old": "Hello ODT", "new": "Hello Writer"}}],
      "testler": ["tests/test_smoke.py"], "veriler": ["tests/fixtures/odt_document.json"],
      "ornek_yeri": "`test_odt_smoke`: odt_document.json tarifinden üretilen belgede \"Hello ODT\" → \"Hello Writer\"; girdi belgesi aynı tariften, saat çıkarılmış create_minimal_odt ile üretildi",
      "sinirlar": "- Betiğin `--scope` seçeneği alınmadı.\n",
      "ogreti": "Sonuç, kaynak betiğin aynı belgede aynı değişikliği yaptığı belgedir."}]
    for i in ISLER2: print(yaz(i))
