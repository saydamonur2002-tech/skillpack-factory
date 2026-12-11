"""F0 (PAT-150) dış sınır vakaları: paket içinde sınır vakası olmayan üç beceri için.

Paket arşivlerine dokunulmaz (özetleri değişirdi); vakalar fabrika tarafında durur. Beklenen sonuçlar beceri
kodu çalıştırılmadan, yalnız paketin yazılı sözleşmesinden (SKILL.md ve girdi şeması) elle türetildi; her
vakanın "dayanak" alanı hangi cümleye ya da şema kuralına dayandığını söyler. Başarılı çıktılar XLSX
olduğundan karşılaştırma hücre içeriğiyle yapılır (skillchain/xlsx_check.read_sheets, yalnız standart
kütüphane); hatalı girdilerde çıkış kodu 2 ve INVALID_INPUT beklenir.

Beklenen "sayfalar": {sayfa adı: [[hücre metni, ...], ...]}; her hücre metin hücresi olmalı.
"""

SATIS_BASLIK = ["Ay", "Toplam", "Para birimi"]
UC_TOPLAM = "-" + "9" * 32 + "." + "9" * 8          # şema: ^-?[0-9]{1,32}(\.[0-9]{1,8})?$ üst sınırı


def _hata(beceri, surum, vid, girdi, dayanak):
    return {"beceri": beceri, "surum": surum, "id": vid, "girdi": girdi, "beklenen_cikis": 2,
            "beklenen_hata": "INVALID_INPUT", "dayanak": dayanak}


def _tamam(beceri, surum, vid, girdi, sayfalar, dayanak):
    return {"beceri": beceri, "surum": surum, "id": vid, "girdi": girdi, "beklenen_cikis": 0,
            "beklenen_sayfalar": sayfalar, "dayanak": dayanak}


def vakalar():
    sw, sv = "sales-xlsx-write", "0.1.1"
    ic, iv = "xlsx-import-csv", "0.1.0"
    cw, cv = "xlsx-create-workbook", "0.1.0"
    kare = [[f"r{r}c{c}" for c in range(16)] for r in range(16)]
    return [
        # --- sales-xlsx-write: şema rows için alt sınır koymuyor; tutar ve ay desenlerinin uçları
        _tamam(sw, sv, "sinir-bos-satirlar", {"rows": []},
               {"Aylık satış": [SATIS_BASLIK]},
               "Şemada rows dizisi için minItems yok; SKILL.md: Ay, Toplam ve Para birimi sütunları olan yeni XLSX."),
        _tamam(sw, sv, "sinir-uc-degerler",
               {"rows": [{"month": "2026-12", "total": UC_TOPLAM, "currency": "ZZZ"},
                         {"month": "0000-01", "total": "0", "currency": "AAA"}]},
               {"Aylık satış": [SATIS_BASLIK, ["2026-12", UC_TOPLAM, "ZZZ"], ["0000-01", "0", "AAA"]]},
               "Şema desenlerinin uçları (32 hane + 8 ondalık, ay 12 ve 01); SKILL.md: tutarlar metin hücresi."),
        _tamam(sw, sv, "sinir-sira-korunur",
               {"rows": [{"month": "2026-03", "total": "1", "currency": "TRY"},
                         {"month": "2026-01", "total": "2", "currency": "TRY"},
                         {"month": "2026-02", "total": "3", "currency": "USD"}]},
               {"Aylık satış": [SATIS_BASLIK, ["2026-03", "1", "TRY"], ["2026-01", "2", "TRY"],
                                ["2026-02", "3", "USD"]]},
               "SKILL.md sıralama yapıldığını söylemiyor; satırlar verildiği sırayla yazılmalı."),
        _hata(sw, sv, "sinir-ay-13", {"rows": [{"month": "2026-13", "total": "1", "currency": "TRY"}]},
              "Şema: month ^[0-9]{4}-(0[1-9]|1[0-2])$."),
        _hata(sw, sv, "sinir-33-hane", {"rows": [{"month": "2026-01", "total": "9" * 33, "currency": "TRY"}]},
              "Şema: total en çok 32 tam hane."),
        _hata(sw, sv, "sinir-9-ondalik", {"rows": [{"month": "2026-01", "total": "1." + "1" * 9, "currency": "TRY"}]},
              "Şema: total en çok 8 ondalık hane."),
        # --- xlsx-import-csv: 256 hücre ve 16000 karakter sınırları, tek hücre, tırnak kaçışı
        _tamam(ic, iv, "sinir-tek-hucre", {"csv": "a"}, {"Sheet1": [["a"]]},
               "minLength 1; dikdörtgen tek kayıt."),
        _tamam(ic, iv, "sinir-256-hucre-tek-satir", {"csv": ",".join(f"h{i}" for i in range(256))},
               {"Sheet1": [[f"h{i}" for i in range(256)]]},
               "SKILL.md: en çok 256 hücre kabul edilir (257 paket içi too-many vektöründe reddediliyor)."),
        _tamam(ic, iv, "sinir-256-hucre-16x16", {"csv": "\n".join(",".join(r) for r in kare)},
               {"Sheet1": kare}, "SKILL.md: en çok 256 hücre; dikdörtgen kayıtlar."),
        _tamam(ic, iv, "sinir-16000-karakter", {"csv": "x" * 16000}, {"Sheet1": [["x" * 16000]]},
               "Şema: csv maxLength 16000."),
        _hata(ic, iv, "sinir-16001-karakter", {"csv": "x" * 16001}, "Şema: csv maxLength 16000."),
        _tamam(ic, iv, "sinir-cift-tirnak", {"csv": "\"a\"\"b\",c"}, {"Sheet1": [["a\"b", "c"]]},
               "SKILL.md: virgül ayırıcı ve tırnak kaçışı; çift tırnak tek tırnağa iner."),
        # --- xlsx-create-workbook: tek geçerli girdi {}; en yakın geçersizler
        _tamam(cw, cv, "sinir-bos-nesne-bagimsiz", {}, {"Sheet1": []},
               "SKILL.md: tek girdi boş JSON nesnesi; Sheet1 adlı tek boş sayfa."),
        _hata(cw, cv, "sinir-dizi", [], "SKILL.md: tek girdi boş JSON nesnesi."),
        _hata(cw, cv, "sinir-bos-anahtar", {"": None}, "SKILL.md: beklenmeyen alanlar INVALID_INPUT."),
    ]
