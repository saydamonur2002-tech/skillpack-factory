"""dil-baglam tanımı. Kural ustanın kendi tümceleridir (24 Aralık 2026), harfi harfine. Beklenen sonuçlar elle yazıldı."""

AD = "dil-baglam"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "sozlesme"
ACIKLAMA = ('Weisgerber vector: give the grammatical context of a sentence, the class and suffix tags of every word in order, keeping all candidate analyses. Use as a directive for a matcher; it reports and does not decide.')
GOVDE = ('Weisgerber vektörü: tümcenin gramer bağlamını verir.\n\nGirdi: `sozler` (sırasıyla; her sözün `soz` yazılışı ve `adaylar`: `kok`, `tur`, `ekler`). Adayı olmayan söz atlanır.\n\nKural ustanın tümceleridir ve `kural` alanında harfi harfine durur. Uygulanan tümce: "Gramer baglamı kurar." — bağlam, her sözün grameridir: türü ve ekleri, tek boşlukla (`N acc`, `V imp 2s`). Adaylar seçilmez: her adayın grameri girdideki sırayla yazılır, aynı yazı bir kez.\n\nSonuç: `durum: kesin`, `kural`, `baglam` (`sozcuk`, `gramer`); hiçbir söz tanınmıyorsa `durum: bilmiyorum`, `neden: kavram-yok`. Beceri yönergedir: bildirir, seçmez, elemez.')
KURAL = ['Gramer baglamı kurar.sözün dikte ettigi cevabı değiştirir.', 'Nesnel bir durum bildirme en tutarlı olandır.', 'Mantık işlevseldir']
_ADAY = {"type": "object", "additionalProperties": False, "required": ["kok", "tur", "ekler"],
         "properties": {"kok": {"type": "string", "minLength": 1}, "tur": {"type": "string", "minLength": 1},
                        "ekler": {"type": "array", "maxItems": 32, "items": {"type": "string", "minLength": 1}}}}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["sozler"],
    "description": "Tümcenin sözleri, sırasıyla; her sözün dil kümesindeki aday ayrışımları (kök, tür, ekler).",
    "properties": {"sozler": {"type": "array", "maxItems": 256, "items": {
        "type": "object", "additionalProperties": False, "required": ["soz", "adaylar"],
        "properties": {"soz": {"type": "string", "minLength": 1},
                       "adaylar": {"type": "array", "maxItems": 64, "items": _ADAY}}}}},
}
_KURAL = {"type": "array", "items": {"type": "string"}}
_BILMIYORUM = {"type": "object", "additionalProperties": False, "required": ["durum", "neden", "kural"],
               "properties": {"durum": {"const": "bilmiyorum"}, "neden": {"enum": ["kavram-yok"]}, "kural": _KURAL}}

SONUC_SEMASI = {"oneOf": [_BILMIYORUM, {"type": "object", "additionalProperties": False, "required": ["durum", "kural", "baglam"],
    "properties": {"durum": {"const": "kesin"}, "kural": _KURAL, "baglam": {"type": "array", "minItems": 1, "items": {
        "type": "object", "additionalProperties": False, "required": ["sozcuk", "gramer"],
        "properties": {"sozcuk": {"type": "string"}, "gramer": {"type": "array", "minItems": 1, "items": {"type": "string"}}}}}}}]}
BOLUMLER = ['taninan-sozler']
SINIRLAR = ['soz-yok']
UCLAR = ['ayni-gramer-bir-kez', 'taninmayan-soz']
KAPSAM = {'taninan-sozler': 'Her tanınan sözün türü ve ekleri sırasıyla yazılır; adaylar seçilmez.', 'soz-yok': 'Söz listesi boş: `bilmiyorum`.', 'ayni-gramer-bir-kez': 'İki aday aynı tür ve ekleri veriyorsa gramer bir kez yazılır.', 'taninmayan-soz': 'Adayı olmayan söz atlanır.'}
ORNEK_GECERLI = 'ornek-kant'
ORNEK_GECERSIZ = "aday-eksik-alan"
OGRETI = ('Bağlamı gramer kurar: sözün türü ve ekleri onun tümcedeki yerini verir. Vektör bunu olduğu gibi bildirir; tümcenin durum bildirip bildirmediğine eşleştirici arayüz bakar.')
KAYNAK = ("Özgün kural (sözleşme). Kural tümceleri ustanındır (24 Aralık 2026) ve `kural` alanında harfi harfine durur; uygulanan tümcenin hangisi olduğu SKILL.md'de yazar, okuma Claude'undur. Tür ve ek etiketleri girdiyle gelir (bu depoda TRmorph etiketleri). Beklenen sonuçlar kuraldan elle yazıldı.")
KAPSANMAYAN = ('Kapsanmayan: tümce türünü adlandırma, "sözün dikte ettigi cevabı değiştirir", "Nesnel bir durum bildirme" ve "Mantık işlevseldir" tümceleri kuralda durur, uygulanmaz.')

BEKLENEN_MD = "# Önceden belirlenmiş beklenen sonuçlar\n\nKuraldan elle yazıldı: gramer = tür + ekler, tek boşlukla; adaylar girdideki sırayla, yinelenen yazı bir kez.\n\n## taninan-sozler\n`Kant'ı`: `N:prop acc`, `N:prop p3s`; `anlat`: `V imp 2s`.\n\n## soz-yok\nBoş liste → `bilmiyorum`, `kavram-yok`.\n\n## ayni-gramer-bir-kez\n`ev`: iki aday da `N` (eksiz) → `N` bir kez.\n\n## taninmayan-soz\n`xyzq` adaysız atlanır; `anlat` → `V imp 2s`.\n"

VEKTORLER = [{'id': 'ornek-kant', 'case': 'typical', 'covers': ['taninan-sozler'], 'oracle': 'taninan-sozler', 'input': {'sozler': [{'soz': "Kant'ı", 'adaylar': [{'kok': 'Kant', 'tur': 'N:prop', 'ekler': ['acc']}, {'kok': 'Kant', 'tur': 'N:prop', 'ekler': ['p3s']}]}, {'soz': 'anlat', 'adaylar': [{'kok': 'anlat', 'tur': 'V', 'ekler': ['imp', '2s']}]}]}, 'expected': {'durum': 'kesin', 'kural': ['Gramer baglamı kurar.sözün dikte ettigi cevabı değiştirir.', 'Nesnel bir durum bildirme en tutarlı olandır.', 'Mantık işlevseldir'], 'baglam': [{'sozcuk': "Kant'ı", 'gramer': ['N:prop acc', 'N:prop p3s']}, {'sozcuk': 'anlat', 'gramer': ['V imp 2s']}]}}, {'id': 'bos', 'case': 'boundary', 'covers': ['soz-yok'], 'oracle': 'soz-yok', 'input': {'sozler': []}, 'expected': {'durum': 'bilmiyorum', 'neden': 'kavram-yok', 'kural': ['Gramer baglamı kurar.sözün dikte ettigi cevabı değiştirir.', 'Nesnel bir durum bildirme en tutarlı olandır.', 'Mantık işlevseldir']}}, {'id': 'ayni-gramer', 'case': 'edge', 'covers': ['ayni-gramer-bir-kez'], 'oracle': 'ayni-gramer-bir-kez', 'input': {'sozler': [{'soz': 'ev', 'adaylar': [{'kok': 'ev', 'tur': 'N', 'ekler': []}, {'kok': 'Ev', 'tur': 'N', 'ekler': []}]}]}, 'expected': {'durum': 'kesin', 'kural': ['Gramer baglamı kurar.sözün dikte ettigi cevabı değiştirir.', 'Nesnel bir durum bildirme en tutarlı olandır.', 'Mantık işlevseldir'], 'baglam': [{'sozcuk': 'ev', 'gramer': ['N']}]}}, {'id': 'taninmayan', 'case': 'edge', 'covers': ['taninmayan-soz'], 'oracle': 'taninmayan-soz', 'input': {'sozler': [{'soz': 'xyzq', 'adaylar': []}, {'soz': 'anlat', 'adaylar': [{'kok': 'anlat', 'tur': 'V', 'ekler': ['imp', '2s']}]}]}, 'expected': {'durum': 'kesin', 'kural': ['Gramer baglamı kurar.sözün dikte ettigi cevabı değiştirir.', 'Nesnel bir durum bildirme en tutarlı olandır.', 'Mantık işlevseldir'], 'baglam': [{'sozcuk': 'anlat', 'gramer': ['V imp 2s']}]}}, {'id': 'aday-eksik-alan', 'case': 'invalid', 'covers': [], 'oracle': 'sozlesme', 'input': {'sozler': [{'soz': 'ev', 'adaylar': [{'kok': 'ev', 'tur': 'N'}]}]}}, {'id': 'alan-yok', 'case': 'invalid', 'covers': [], 'oracle': 'sozlesme', 'input': {}}, {'id': 'fazla-alan', 'case': 'invalid', 'covers': [], 'oracle': 'sozlesme', 'input': {'sozler': [], 'dil': 'tr'}}, {'id': 'bos-soz', 'case': 'invalid', 'covers': [], 'oracle': 'sozlesme', 'input': {'sozler': [{'soz': '', 'adaylar': []}]}}]
