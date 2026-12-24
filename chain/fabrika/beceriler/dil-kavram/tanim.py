"""dil-kavram tanımı. Kural ustanın kendi tümceleridir (24 Aralık 2026), harfi harfine. Beklenen sonuçlar elle yazıldı."""

AD = "dil-kavram"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "sozlesme"
ACIKLAMA = ("Wittgenstein vector: list the concepts (roots) of a sentence in order, from each word's candidate analyses, without choosing between candidates. Use as a directive for a matcher; it reports and does not decide.")
GOVDE = ('Wittgenstein vektörü: tümcenin kavramlarını (kökleri) sırasıyla verir.\n\nGirdi: `sozler` (sırasıyla; her sözün `soz` yazılışı ve `adaylar`: dil kümesindeki aday ayrışımları `kok`, `tur`, `ekler`). Adayı olmayan söz dil kümesinde yoktur, atlanır.\n\nKural ustanın tümceleridir ve sonuçtaki `kural` alanında harfi harfine durur. Uygulanan tümce: "Kavram sadece istenen seyi yansıtır" — sonuç yalnız kavramlardır, başka bir şey değil. Kavram, sözün köküdür (küçük harfle; `I` → `ı`, `İ` → `i`). Adaylar farklı kök veriyorsa seçim yapılmaz: kökler alfabe sırasıyla `/` ile yazılır (`açık/açıkla`).\n\nSonuç: `durum: kesin`, `kural`, `kavramlar`; hiçbir söz tanınmıyorsa `durum: bilmiyorum`, `neden: kavram-yok`. Beceri yönergedir: bildirir, seçmez, elemez.')
KURAL = ['Basit ve güvenilir tümceler <yazılan epistemeler> dogru ise işlevlidir', 'Dil gramere uyar.gramer neden-sonuc ilişkisi ile yazılır .', 'Kavram sadece istenen seyi yansıtır']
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

SONUC_SEMASI = {"oneOf": [_BILMIYORUM, {"type": "object", "additionalProperties": False, "required": ["durum", "kural", "kavramlar"],
    "properties": {"durum": {"const": "kesin"}, "kural": _KURAL,
                   "kavramlar": {"type": "array", "minItems": 1, "items": {"type": "string", "minLength": 1}}}}]}
BOLUMLER = ['taninan-sozler']
SINIRLAR = ['soz-yok']
UCLAR = ['aday-kokleri-farkli', 'taninmayan-soz']
KAPSAM = {'taninan-sozler': 'Tanınan sözlerin kökleri sırasıyla verilir.', 'soz-yok': 'Söz listesi boş: `bilmiyorum`, `kavram-yok`.', 'aday-kokleri-farkli': 'Adaylar farklı kök veriyorsa seçilmez; hepsi `/` ile yazılır.', 'taninmayan-soz': 'Adayı olmayan söz atlanır; hiçbiri tanınmıyorsa `bilmiyorum`.'}
ORNEK_GECERLI = 'ornek-kant'
ORNEK_GECERSIZ = "aday-eksik-alan"
OGRETI = ('Kavram sözün köküdür; ekler kavramı değiştirmez. Vektör yalnız kavramları bildirir ("Kavram sadece istenen seyi yansıtır"); iş ve konu ayrımını, seçimi eşleştirici arayüz yapar.')
KAYNAK = ("Özgün kural (sözleşme). Kural tümceleri ustanındır (24 Aralık 2026) ve `kural` alanında harfi harfine durur; uygulanan tümcenin hangisi olduğu SKILL.md'de yazar, okuma Claude'undur. Tür ve ek etiketleri girdiyle gelir (bu depoda TRmorph etiketleri). Beklenen sonuçlar kuraldan elle yazıldı.")
KAPSANMAYAN = ('Kapsanmayan: kök bulma (girdiyle gelir), kavramın işlevini adlandırma, tümcenin doğruluğu ("dogru ise işlevlidir" tümcesi kuralda durur, uygulanmaz).')

BEKLENEN_MD = "# Önceden belirlenmiş beklenen sonuçlar\n\nKuraldan elle yazıldı: kavram = kök, küçük harfle; adayı olmayan söz atlanır; farklı kökler `/` ile.\n\n## taninan-sozler\n`Kant'ı` (Kant; acc | p3s), `anlat` (anlat) → `kant`, `anlat`.\n\n## soz-yok\nBoş liste → `bilmiyorum`, `kavram-yok`.\n\n## aday-kokleri-farkli\n`açıklar`: `açık` (Adj pl) ve `açıkla` (V aor) → `açık/açıkla`.\n\n## taninmayan-soz\n`xyzq` adaysız, `anlat` → `anlat`. Yalnız `xyzq` → `bilmiyorum`.\n"

VEKTORLER = [{'id': 'ornek-kant', 'case': 'typical', 'covers': ['taninan-sozler'], 'oracle': 'taninan-sozler', 'input': {'sozler': [{'soz': "Kant'ı", 'adaylar': [{'kok': 'Kant', 'tur': 'N:prop', 'ekler': ['acc']}, {'kok': 'Kant', 'tur': 'N:prop', 'ekler': ['p3s']}]}, {'soz': 'anlat', 'adaylar': [{'kok': 'anlat', 'tur': 'V', 'ekler': ['imp', '2s']}]}]}, 'expected': {'durum': 'kesin', 'kural': ['Basit ve güvenilir tümceler <yazılan epistemeler> dogru ise işlevlidir', 'Dil gramere uyar.gramer neden-sonuc ilişkisi ile yazılır .', 'Kavram sadece istenen seyi yansıtır'], 'kavramlar': ['kant', 'anlat']}}, {'id': 'bos', 'case': 'boundary', 'covers': ['soz-yok'], 'oracle': 'soz-yok', 'input': {'sozler': []}, 'expected': {'durum': 'bilmiyorum', 'neden': 'kavram-yok', 'kural': ['Basit ve güvenilir tümceler <yazılan epistemeler> dogru ise işlevlidir', 'Dil gramere uyar.gramer neden-sonuc ilişkisi ile yazılır .', 'Kavram sadece istenen seyi yansıtır']}}, {'id': 'farkli-kok', 'case': 'edge', 'covers': ['aday-kokleri-farkli'], 'oracle': 'aday-kokleri-farkli', 'input': {'sozler': [{'soz': 'açıklar', 'adaylar': [{'kok': 'açık', 'tur': 'Adj', 'ekler': ['pl']}, {'kok': 'açıkla', 'tur': 'V', 'ekler': ['aor']}]}]}, 'expected': {'durum': 'kesin', 'kural': ['Basit ve güvenilir tümceler <yazılan epistemeler> dogru ise işlevlidir', 'Dil gramere uyar.gramer neden-sonuc ilişkisi ile yazılır .', 'Kavram sadece istenen seyi yansıtır'], 'kavramlar': ['açık/açıkla']}}, {'id': 'taninmayan-atlanir', 'case': 'edge', 'covers': ['taninmayan-soz'], 'oracle': 'taninmayan-soz', 'input': {'sozler': [{'soz': 'xyzq', 'adaylar': []}, {'soz': 'anlat', 'adaylar': [{'kok': 'anlat', 'tur': 'V', 'ekler': ['imp', '2s']}]}]}, 'expected': {'durum': 'kesin', 'kural': ['Basit ve güvenilir tümceler <yazılan epistemeler> dogru ise işlevlidir', 'Dil gramere uyar.gramer neden-sonuc ilişkisi ile yazılır .', 'Kavram sadece istenen seyi yansıtır'], 'kavramlar': ['anlat']}}, {'id': 'hepsi-taninmayan', 'case': 'edge', 'covers': ['taninmayan-soz'], 'oracle': 'taninmayan-soz', 'input': {'sozler': [{'soz': 'xyzq', 'adaylar': []}]}, 'expected': {'durum': 'bilmiyorum', 'neden': 'kavram-yok', 'kural': ['Basit ve güvenilir tümceler <yazılan epistemeler> dogru ise işlevlidir', 'Dil gramere uyar.gramer neden-sonuc ilişkisi ile yazılır .', 'Kavram sadece istenen seyi yansıtır']}}, {'id': 'aday-eksik-alan', 'case': 'invalid', 'covers': [], 'oracle': 'sozlesme', 'input': {'sozler': [{'soz': 'ev', 'adaylar': [{'kok': 'ev', 'tur': 'N'}]}]}}, {'id': 'alan-yok', 'case': 'invalid', 'covers': [], 'oracle': 'sozlesme', 'input': {}}, {'id': 'fazla-alan', 'case': 'invalid', 'covers': [], 'oracle': 'sozlesme', 'input': {'sozler': [], 'dil': 'tr'}}, {'id': 'bos-soz', 'case': 'invalid', 'covers': [], 'oracle': 'sozlesme', 'input': {'sozler': [{'soz': '', 'adaylar': []}]}}]
