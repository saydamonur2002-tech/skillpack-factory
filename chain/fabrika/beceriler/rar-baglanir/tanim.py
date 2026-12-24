"""rar-baglanir tanımı. Beklenen sonuçlar kuraldan elle yazıldı (references/expected-results.md)."""

AD = "rar-baglanir"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "sozlesme"
ACIKLAMA = ("Decide whether the wanted parts bind to a given whole by the RAR rule: every wanted part must occur in "
            "the whole in the same order, with other parts allowed in between. Use to match a topic to a sentence "
            "without similarity, weights or partial matches.")
GOVDE = (
    "İstenen parçalar sağlanan bütüne bağlanır mı, onu söyler.\n\n"
    "Girdi: `istenen` (0–256 parça) ve `saglanan` (1–8192 parça); her parça boş olmayan metin; ikisi de zorunlu, "
    "başka alan yok.\n\n"
    "Kural (RAR: her parça 1, tek bağ yan yana gelme): istenen parçaların hepsi sağlananın içinde aynı sırayla "
    "geçiyorsa bağlanır; arada başka parça olabilir. Yinelenen parça sağlananda o kadar kez ve o sırada geçmelidir. "
    "Parça yalnız tam eşitlikle tanınır (harf büyüklüğü dahil); değer, ağırlık, yakınlık ya da kısmi bağlanma yoktur. "
    "Boş `istenen` her bütüne bağlanır.\n\n"
    "Sonuç: `baglanir` (doğru / yanlış) ve `eksik`: bağlanmıyorsa sağlananda sırasıyla bulunamayan ilk istenen parça "
    "(tek öğeli liste), bağlanıyorsa boş liste.")
_PARCA = {"type": "string", "minLength": 1}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["istenen", "saglanan"],
    "description": "İstenen parçalar ve sağlanan bütünün parçaları, sırasıyla.",
    "properties": {"istenen": {"type": "array", "maxItems": 256, "items": _PARCA},
                   "saglanan": {"type": "array", "minItems": 1, "maxItems": 8192, "items": _PARCA}},
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["baglanir", "eksik"],
    "properties": {"baglanir": {"type": "boolean"}, "eksik": {"type": "array", "maxItems": 1, "items": _PARCA}},
}
BOLUMLER = ["baglanir", "baglanmaz"]
SINIRLAR = ["bos-istenen"]
UCLAR = ["sira-ters", "yinelenen-parca"]
KAPSAM = {
    "baglanir": "İstenen parçalar sağlananda aynı sırayla, arada başka parçalarla geçer.",
    "baglanmaz": "İstenen bir parça sağlananda hiç yok.",
    "bos-istenen": "Boş `istenen` her bütüne bağlanır.",
    "sira-ters": "Parçalar var ama ters sırada: bağlanmaz; eksik, sırasında bulunamayan ilk parçadır.",
    "yinelenen-parca": "İstenen iki kez geçen parça sağlananda da iki kez geçmelidir.",
}
ORNEK_GECERLI = "ornek-kant-etik"
ORNEK_GECERSIZ = "bos-saglanan"
OGRETI = ("Bağlanma bir sıra sorusudur: istenen parçalar bütünün içinde aynı sırayla geçiyor mu. Sıra anlamı "
          "belirlediği için ters sırada geçen parçalar bağlanmaz. Eşitlik aranır; benzerlik, yakınlık ya da puan yoktur.")
KAYNAK = ("Özgün kural (sözleşme). RAR ilkesinin (Göktaş, Kökses Teorisi) ustanın seçtiği bağlanma okuması ve ustanın "
          "işleyiş metnindeki \"Sembol₁ + Sembol₂ = Anlam₁ / Sembol₂ + Sembol₁ = Anlam₂\" tümcesi. Beklenen sonuçlar "
          "kuraldan elle yazıldı.")
KAPSANMAYAN = "Kapsanmayan: parçaların çıkarılması (kök bulma), eş anlam, harf büyüklüğünü yok sayma, kısmi bağlanma."

BEKLENEN_MD = '''# Önceden belirlenmiş beklenen sonuçlar

Kuraldan elle izlendi: sağlanan baştan sona bir kez okunur; her istenen parça, bir öncekinin bulunduğu yerden sonra aranır.

## baglanir
istenen `kant`, `etik`; sağlanan `kant`, `etik`, `ödev`, `dayan` → `kant` 1. yerde, `etik` 2. yerde → bağlanır, eksik yok.
Arada parça: istenen `kant`, `dayan`; sağlanan aynı → `kant` 1., `dayan` 4. → bağlanır.

## baglanmaz
istenen `kant`, `ruh`; sağlanan `kant`, `etik`, `ödev` → `ruh` yok → bağlanmaz, eksik `ruh`.

## bos-istenen
istenen boş; sağlanan `ev` → bağlanır, eksik yok.

## sira-ters
istenen `kant`, `etik`; sağlanan `etik`, `kant`, `için`, `ödev` → `kant` 2. yerde; ondan sonra `etik` yok → bağlanmaz, eksik `etik`.

## yinelenen-parca
istenen `olmaz`, `olmaz`; sağlanan `olmaz`, `ev` → ikinci `olmaz` yok → bağlanmaz, eksik `olmaz`.
sağlanan `olmaz`, `ev`, `olmaz` → bağlanır.
'''


def _v(kimlik, case, covers, istenen, saglanan, baglanir, eksik=()):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": covers[0],
            "input": {"istenen": istenen, "saglanan": saglanan}, "expected": {"baglanir": baglanir, "eksik": list(eksik)}}


def _g(kimlik, girdi):
    return {"id": kimlik, "case": "invalid", "covers": [], "oracle": "sozlesme", "input": girdi}


VEKTORLER = [
    _v("ornek-kant-etik", "typical", ["baglanir"], ["kant", "etik"], ["kant", "etik", "ödev", "dayan"], True),
    _v("arada-parca", "typical", ["baglanir"], ["kant", "dayan"], ["kant", "etik", "ödev", "dayan"], True),
    _v("parca-yok", "typical", ["baglanmaz"], ["kant", "ruh"], ["kant", "etik", "ödev"], False, ["ruh"]),
    _v("bos-istenen", "boundary", ["bos-istenen"], [], ["ev"], True),
    _v("ters-sira", "edge", ["sira-ters"], ["kant", "etik"], ["etik", "kant", "için", "ödev"], False, ["etik"]),
    _v("yinelenen-eksik", "edge", ["yinelenen-parca"], ["olmaz", "olmaz"], ["olmaz", "ev"], False, ["olmaz"]),
    _v("yinelenen-tam", "edge", ["yinelenen-parca"], ["olmaz", "olmaz"], ["olmaz", "ev", "olmaz"], True),
    _g("bos-saglanan", {"istenen": ["ev"], "saglanan": []}),
    _g("bos-parca", {"istenen": [""], "saglanan": ["ev"]}),
    _g("saglanan-yok", {"istenen": ["ev"]}),
    _g("fazla-alan", {"istenen": [], "saglanan": ["ev"], "esik": 1}),
    _g("parca-sayi", {"istenen": [1], "saglanan": ["ev"]}),
]
