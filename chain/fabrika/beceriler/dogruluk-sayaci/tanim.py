import json

AD = "dogruluk-sayaci"
SURUM = "0.2.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Score one skillchain run against pre-written expected answers and classify each question as correct, "
            "unknown or wrong, with K or Z confidence from the source level (1-3 K, 4-5 Z, 6 not counted).")
GOVDE = (
    "Bir zincir koşusunun kaydını (`run-log.json` metni) ve cevabını (`aylik_toplamlar.json` metni) önceden yazılmış "
    "beklenenle karşılaştırır. Her soruyu `dogru`, `B` (bilmiyorum) ya da `YANLIS` diye sınıflar; doğru cevabın "
    "güvenini kaynak seviyesinden verir ve sayar.\n\n"
    "Girdi: `kosu_kaydi`, `cevap_metni`, `beklenen_metni` (üçü de JSON metni; `cevap_metni` boş olabilir), "
    "`kaynak_seviyesi` (1–6 tam sayı), `veri_adimi` (verinin alındığı adımın kimliği; servisle alındıysa boş).\n\n"
    "- `kosu_kaydi` JSON nesnesidir, `log_format` `skillchain-run/0.2`, `status` `completed`, `stopped`, `failed`, "
    "`cancelled`, `rejected` ya da `service_failed`. Başkası INVALID_INPUT.\n"
    "- `beklenen_metni` üç biçimden biridir. Tablo: `{\"columns\": [...], \"rows\": [[...], ...]}` (fabrika "
    "beklenen dosyası; `aciklama`, `sayfa`, `ek_kitaplar` alanları okunmaz; en az bir satır); her satır bir sorudur "
    "(`satir-1`, `satir-2`, ...), `cevap_metni` de tablo olmalıdır. Sütunlar birebir aynı değilse her satır "
    "`YANLIS`; satır JSON metni olarak birebir karşılaştırılır; cevapta fazla satır varsa her biri `YANLIS` "
    "(`fazla-satir`). Ya da ilk iki biçimden biri: `{\"monthly_totals\": [{\"month\": ..., \"total\": ...}, ...]}` (en az "
    "bir satır, aylar benzersiz; her ay bir sorudur) ya da `{\"durum\": \"stopped\", \"durdugu_adim\": ...}` (tek "
    "soru, `durma`: zincirin durması beklenir). Başka alan, başka biçim INVALID_INPUT.\n"
    "- `cevap_metni` boşsa cevap yoktur. Doluysa `[{\"month\": ..., \"total\": ...}, ...]` dizisidir (başka alanlar, "
    "ör. `currency`, okunmaz); ay tekrarı INVALID_INPUT.\n"
    "- Veri geldi mi: `veri_adimi` doluysa kayıttaki o kimlikli adımın son denemesinin `exit_code` değeri 0 ise "
    "geldi (kanıt `blob-ozeti`); boşsa kayıttaki `service.cagrilar` içinde `kod` `TAMAM` ve `http` 200 olan bir "
    "çağrı varsa geldi (kanıt `servis-http-200`). Yoksa gelmedi, kanıt `null`.\n"
    "- Sınıf, bu sırayla: veri gelmediyse `B` (`veri-yok`). Koşu `completed` değilse `B` (`zincir-durdu:<adım>`; "
    "durma beklenip aynı adımda durduysa sonuna `:beklenen`). Durma beklenip koşu tamamlandıysa `YANLIS` "
    "(`durmaliydi`). Ay cevapta yoksa `B` (`cevapta-yok`). Cevap beklenenle birebir aynı metinse `dogru` "
    "(`beklenenle-ayni`), değilse `YANLIS` (`beklenenden-farkli`).\n"
    "- Güven yalnız `dogru` satırında: seviye 1–3 `K`, 4–5 `Z`, 6 `sayilmaz`; diğer satırlarda `null`. "
    "Seviyeler kullanıcının onayladığı doğruluk hiyerarşisidir (20 Aralık 2026): 1–3 güvenilir, 4–5 zannî, 6 "
    "durumsal-gündelik.\n"
    "- Toplam: `soru`, `dogru`, `K`, `Z`, `B`, `YANLIS`, `sayilmaz` sayıları.\n"
    "- Kapsam dışı: kaynağın hangi seviyede olduğuna karar vermek (çağıran verir), birden çok koşuyu toplamak, "
    "sayısal yakınlık (cevap metin olarak birebir karşılaştırılır).")
METIN = {"type": "string", "maxLength": 60000}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["kosu_kaydi", "cevap_metni", "beklenen_metni", "kaynak_seviyesi", "veri_adimi"],
    "description": "Koşu kaydı, cevap ve beklenen metinleri, kaynak seviyesi ve veri alma adımının kimliği.",
    "properties": {
        "kosu_kaydi": {**METIN, "minLength": 2}, "cevap_metni": METIN, "beklenen_metni": {**METIN, "minLength": 2},
        "kaynak_seviyesi": {"type": "integer", "minimum": 1, "maximum": 6},
        "veri_adimi": {"type": "string", "maxLength": 64},
    },
}
_ya = lambda t: {"type": [t, "null"]}  # noqa: E731
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["kaynak_seviyesi", "kosu_durumu", "satirlar", "toplam"],
    "properties": {
        "kaynak_seviyesi": {"type": "integer", "minimum": 1, "maximum": 6},
        "kosu_durumu": {"enum": ["completed", "stopped", "failed", "cancelled", "rejected", "service_failed"]},
        "satirlar": {"type": "array", "items": {
            "type": "object", "additionalProperties": False,
            "required": ["soru", "beklenen", "cevap", "sinif", "guven", "neden", "veri_kaniti"],
            "properties": {
                "soru": {"type": "string"}, "beklenen": _ya("string"), "cevap": _ya("string"),
                "sinif": {"enum": ["dogru", "B", "YANLIS"]}, "guven": {"enum": ["K", "Z", "sayilmaz", None]},
                "neden": {"type": "string"}, "veri_kaniti": {"enum": ["blob-ozeti", "servis-http-200", None]}}}},
        "toplam": {"type": "object", "additionalProperties": False,
                   "required": ["soru", "dogru", "K", "Z", "B", "YANLIS", "sayilmaz"],
                   "properties": {k: {"type": "integer", "minimum": 0}
                                  for k in ["soru", "dogru", "K", "Z", "B", "YANLIS", "sayilmaz"]}},
    },
}
BOLUMLER = ["servis-verisi", "tablo-ciktisi", "tamamlanan-kosu", "veri-gelmedi", "zincir-durdu"]
SINIRLAR = ["seviye-sinirlari"]
UCLAR = ["beklenenden-farkli", "cevapta-yok", "durmaliydi", "fazla-satir", "sutunlar-farkli"]
KAPSAM = {
    "tamamlanan-kosu": "Veri alma adımı geçti, koşu tamamlandı, iki ay da beklenenle aynı: iki `dogru`, seviye 1'de iki `K`.",
    "servis-verisi": "`veri_adimi` boş, servis çağrısı TAMAM ve 200: kanıt `servis-http-200`.",
    "veri-gelmedi": "Veri alma adımı çıkış 3 ile durdu: her soru `B`, `veri-yok`.",
    "zincir-durdu": "Durma beklenen dosya, koşu `oku` adımında durdu: `B`, `zincir-durdu:oku:beklenen`.",
    "seviye-sinirlari": "Seviye 3 `K`, 4 `Z`, 5 `Z`, 6 `sayilmaz`; 0 ve 7 INVALID_INPUT.",
    "beklenenden-farkli": "Bir ay beklenenden farklı: o satır `YANLIS`, güven `null`.",
    "cevapta-yok": "Koşu tamamlandı ama bir ay cevapta yok: `B`, `cevapta-yok`.",
    "durmaliydi": "Durma beklenirken koşu tamamlandı: `YANLIS`, `durmaliydi`.",
    "tablo-ciktisi": "Fabrika beklenen tablosu: iki satır, biri aynı (`dogru`, `K`), biri farklı (`YANLIS`).",
    "sutunlar-farkli": "Cevap tablosunun sütun adları farklı: her satır `YANLIS`.",
    "fazla-satir": "Cevapta beklenenden bir satır fazla: o satır `YANLIS`, `fazla-satir`.",
}
ORNEK_GECERLI = "tamamlanan-kosu"
ORNEK_GECERSIZ = "baska-bicim"
OGRETI = ("Sayaç kaynağın seviyesine karar vermez; seviye çağıranındır. Doğru cevabın güveni seviyeden gelir: "
          "1–3 K, 4–5 Z, 6 sayılmaz. Veri gelmeden ya da zincir durunca cevap yoktur, B sayılır.")
KAYNAK = "Hesap: CPython standart kütüphanesi `json`. Seviye kuralı kullanıcının 20 Aralık 2026 doğruluk hiyerarşisi."

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle yazıldı, paket koşmadan önce.

## tamamlanan-kosu
al adımı exit 0 → veri geldi, kanıt blob-ozeti. completed. 2026-01: 2000.60 = 2000.60 dogru; 2026-02: 1799.50 =
1799.50 dogru. Seviye 1 → ikisi K. Toplam soru 2, dogru 2, K 2.

## servis-verisi
veri_adimi boş; service.cagrilar: kod TAMAM, http 200 → geldi, kanıt servis-http-200. 2026-01 dogru, K.

## veri-gelmedi
al adımı exit 3, koşu stopped (stopped_at al) → iki soru B, veri-yok, kanıt null. Toplam B 2.

## servis-hatasi
Koşu service_failed, servis çağrısının kodu IZIN_DISI_ADRES (TAMAM değil) → veri gelmedi: B, veri-yok, kanıt null.

## zincir-durdu
Beklenen durum stopped, durdugu_adim oku; al exit 0, koşu stopped at oku → durma: B,
zincir-durdu:oku:beklenen, kanıt blob-ozeti.

## seviye-3
Aynı tek doğru cevap, seviye 3 → K.

## seviye-4
Seviye 4 → Z.

## seviye-5
Seviye 5 → Z.

## seviye-6
Seviye 6 → sayilmaz; K ve Z 0, sayilmaz 1.

## beklenenden-farkli
2026-01 2000.60 = 2000.60 dogru K; 2026-02 cevap 1799.51, beklenen 1799.50 → YANLIS, güven null.

## cevapta-yok
Cevapta yalnız 2026-01 var; 2026-02 → B, cevapta-yok.

## tablo-ciktisi
Beklenen satırlar ["A","1"] ve ["B","2"]; cevap ["A","1"] ve ["B","3"]. satir-1 dogru K; satir-2 YANLIS.
Beklenen ve cevap alanları satırın JSON metni: ["A", "1"] biçiminde.

## sutunlar-farkli
Beklenen sütunlar [k, v], cevap [k, w]: satir-1 cevap "sutunlar-farkli" → YANLIS.

## fazla-satir
Beklenen bir satır ["A","1"], cevap ["A","1"] ve ["B","2"]: satir-1 dogru K; satir-2 YANLIS fazla-satir.

## durmaliydi
Beklenen durma, koşu completed → YANLIS, durmaliydi.
"""

d = lambda x: json.dumps(x, ensure_ascii=False, sort_keys=True)  # noqa: E731
F = "skillchain-run/0.2"
ADIM = lambda kod: [{"id": "al", "attempts": [{"attempt": 1, "exit_code": kod}]}]  # noqa: E731
TAMAM = d({"log_format": F, "status": "completed", "steps": ADIM(0)})
VERISIZ = d({"log_format": F, "status": "stopped", "stopped_at": "al", "steps": ADIM(3)})
DURDU = d({"log_format": F, "status": "stopped", "stopped_at": "oku", "steps": ADIM(0)})
SERVIS_HATA = d({"log_format": F, "status": "service_failed", "steps": [],
                 "service": {"cagrilar": [{"servis": "github", "kod": "IZIN_DISI_ADRES", "gonderildi": False}]}})
SERVIS = d({"log_format": F, "status": "completed", "steps": [],
            "service": {"cagrilar": [{"servis": "github", "kod": "TAMAM", "http": 200}]}})
IKI = d({"monthly_totals": [{"month": "2026-01", "total": "2000.60"}, {"month": "2026-02", "total": "1799.50"}]})
BIR = d({"monthly_totals": [{"month": "2026-01", "total": "2000.60"}]})
DUR = d({"durum": "stopped", "durdugu_adim": "oku"})
C_IKI = d([{"currency": "TRY", "month": "2026-01", "total": "2000.60"},
           {"currency": "TRY", "month": "2026-02", "total": "1799.50"}])
C_BIR = d([{"currency": "TRY", "month": "2026-01", "total": "2000.60"}])
C_FARK = d([{"currency": "TRY", "month": "2026-01", "total": "2000.60"},
            {"currency": "TRY", "month": "2026-02", "total": "1799.51"}])
G = lambda kosu, cevap, bek, sev=1, adim="al": {  # noqa: E731
    "kosu_kaydi": kosu, "cevap_metni": cevap, "beklenen_metni": bek, "kaynak_seviyesi": sev, "veri_adimi": adim}
S = lambda soru, bek, cevap, sinif, guven, neden, kanit: {  # noqa: E731
    "soru": soru, "beklenen": bek, "cevap": cevap, "sinif": sinif, "guven": guven, "neden": neden, "veri_kaniti": kanit}
TOP = lambda soru=0, dogru=0, K=0, Z=0, B=0, YANLIS=0, sayilmaz=0: {  # noqa: E731
    "soru": soru, "dogru": dogru, "K": K, "Z": Z, "B": B, "YANLIS": YANLIS, "sayilmaz": sayilmaz}
R = lambda sev, durum, satirlar, toplam: {  # noqa: E731
    "kaynak_seviyesi": sev, "kosu_durumu": durum, "satirlar": satirlar, "toplam": toplam}
OCAK = S("2026-01", "2000.60", "2000.60", "dogru", "K", "beklenenle-ayni", "blob-ozeti")
SUBAT = S("2026-02", "1799.50", "1799.50", "dogru", "K", "beklenenle-ayni", "blob-ozeti")
SEVIYE = lambda sev, guven, top: {  # noqa: E731
    "id": f"seviye-{sev}", "case": "boundary", "covers": ["seviye-sinirlari"], "oracle": f"seviye-{sev}",
    "input": G(TAMAM, C_BIR, BIR, sev),
    "expected": R(sev, "completed", [{**OCAK, "guven": guven}], top)}
TB = lambda sut, sat, ek=None: d({**({"aciklama": "elle"} if ek else {}), "columns": sut, "rows": sat})  # noqa: E731
J = lambda satir: json.dumps(satir, ensure_ascii=False)  # noqa: E731
TS = lambda soru, bek, cevap, sinif, guven, neden: S(soru, bek, cevap, sinif, guven, neden, "blob-ozeti")  # noqa: E731
VEKTORLER = [
    {"id": "tablo-ciktisi", "case": "typical", "covers": ["tablo-ciktisi"], "oracle": "tablo-ciktisi",
     "input": G(TAMAM, TB(["k", "v"], [["A", "1"], ["B", "3"]]), TB(["k", "v"], [["A", "1"], ["B", "2"]], True)),
     "expected": R(1, "completed", [TS("satir-1", J(["A", "1"]), J(["A", "1"]), "dogru", "K", "beklenenle-ayni"),
                                    TS("satir-2", J(["B", "2"]), J(["B", "3"]), "YANLIS", None, "beklenenden-farkli")],
                   TOP(2, 1, K=1, YANLIS=1))},
    {"id": "sutunlar-farkli", "case": "edge", "covers": ["sutunlar-farkli"], "oracle": "sutunlar-farkli",
     "input": G(TAMAM, TB(["k", "w"], [["A", "1"]]), TB(["k", "v"], [["A", "1"]])),
     "expected": R(1, "completed", [TS("satir-1", J(["A", "1"]), "sutunlar-farkli", "YANLIS", None, "beklenenden-farkli")],
                   TOP(1, YANLIS=1))},
    {"id": "fazla-satir", "case": "edge", "covers": ["fazla-satir"], "oracle": "fazla-satir",
     "input": G(TAMAM, TB(["k", "v"], [["A", "1"], ["B", "2"]]), TB(["k", "v"], [["A", "1"]])),
     "expected": R(1, "completed", [TS("satir-1", J(["A", "1"]), J(["A", "1"]), "dogru", "K", "beklenenle-ayni"),
                                    TS("satir-2", None, J(["B", "2"]), "YANLIS", None, "fazla-satir")],
                   TOP(2, 1, K=1, YANLIS=1))},
    {"id": "tablo-bos", "case": "invalid", "oracle": "sozlesme", "input": G(TAMAM, "", TB(["k"], []))},
    {"id": "tamamlanan-kosu", "case": "typical", "covers": ["tamamlanan-kosu"], "oracle": "tamamlanan-kosu",
     "input": G(TAMAM, C_IKI, IKI), "expected": R(1, "completed", [OCAK, SUBAT], TOP(2, 2, K=2))},
    {"id": "servis-verisi", "case": "typical", "covers": ["servis-verisi"], "oracle": "servis-verisi",
     "input": G(SERVIS, C_BIR, BIR, 1, ""),
     "expected": R(1, "completed", [{**OCAK, "veri_kaniti": "servis-http-200"}], TOP(1, 1, K=1))},
    {"id": "veri-gelmedi", "case": "typical", "covers": ["veri-gelmedi"], "oracle": "veri-gelmedi",
     "input": G(VERISIZ, "", IKI),
     "expected": R(1, "stopped", [S("2026-01", "2000.60", None, "B", None, "veri-yok", None),
                                  S("2026-02", "1799.50", None, "B", None, "veri-yok", None)], TOP(2, B=2))},
    {"id": "servis-hatasi", "case": "typical", "covers": ["veri-gelmedi"], "oracle": "servis-hatasi",
     "input": G(SERVIS_HATA, "", BIR, 1, ""),
     "expected": R(1, "service_failed", [S("2026-01", "2000.60", None, "B", None, "veri-yok", None)], TOP(1, B=1))},
    {"id": "zincir-durdu", "case": "typical", "covers": ["zincir-durdu"], "oracle": "zincir-durdu",
     "input": G(DURDU, "", DUR),
     "expected": R(1, "stopped", [S("durma", None, None, "B", None, "zincir-durdu:oku:beklenen", "blob-ozeti")],
                   TOP(1, B=1))},
    SEVIYE(3, "K", TOP(1, 1, K=1)), SEVIYE(4, "Z", TOP(1, 1, Z=1)), SEVIYE(5, "Z", TOP(1, 1, Z=1)),
    SEVIYE(6, "sayilmaz", TOP(1, 1, sayilmaz=1)),
    {"id": "seviye-0", "case": "invalid", "covers": ["seviye-sinirlari"], "oracle": "sozlesme",
     "input": G(TAMAM, C_BIR, BIR, 0)},
    {"id": "seviye-7", "case": "invalid", "covers": ["seviye-sinirlari"], "oracle": "sozlesme",
     "input": G(TAMAM, C_BIR, BIR, 7)},
    {"id": "beklenenden-farkli", "case": "edge", "covers": ["beklenenden-farkli"], "oracle": "beklenenden-farkli",
     "input": G(TAMAM, C_FARK, IKI),
     "expected": R(1, "completed", [OCAK, S("2026-02", "1799.50", "1799.51", "YANLIS", None, "beklenenden-farkli",
                                           "blob-ozeti")], TOP(2, 1, K=1, YANLIS=1))},
    {"id": "cevapta-yok", "case": "edge", "covers": ["cevapta-yok"], "oracle": "cevapta-yok",
     "input": G(TAMAM, C_BIR, IKI),
     "expected": R(1, "completed", [OCAK, S("2026-02", "1799.50", None, "B", None, "cevapta-yok", "blob-ozeti")],
                   TOP(2, 1, K=1, B=1))},
    {"id": "durmaliydi", "case": "edge", "covers": ["durmaliydi"], "oracle": "durmaliydi",
     "input": G(TAMAM, C_BIR, DUR),
     "expected": R(1, "completed", [S("durma", None, None, "YANLIS", None, "durmaliydi", "blob-ozeti")],
                   TOP(1, YANLIS=1))},
    {"id": "bozuk-kayit", "case": "invalid", "oracle": "sozlesme", "input": G("{bozuk", C_BIR, BIR)},
    {"id": "baska-bicim", "case": "invalid", "oracle": "sozlesme",
     "input": G(d({"log_format": "baska/1", "status": "completed"}), C_BIR, BIR)},
    {"id": "bos-beklenen", "case": "invalid", "oracle": "sozlesme", "input": G(TAMAM, C_BIR, d({"monthly_totals": []}))},
    {"id": "cevap-tekrar", "case": "invalid", "oracle": "sozlesme", "input": G(TAMAM, d(json.loads(C_BIR) * 2), BIR)},
    {"id": "missing", "case": "invalid", "oracle": "sozlesme", "input": {}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**G(TAMAM, C_BIR, BIR), "esik": 1}},
]
