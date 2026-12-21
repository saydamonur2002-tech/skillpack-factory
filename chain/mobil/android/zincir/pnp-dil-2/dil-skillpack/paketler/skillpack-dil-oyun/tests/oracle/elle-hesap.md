# Elle hesap (paket koşusundan önce yazıldı)

Beklenen yanıtlar veriden elle çıkarıldı: dil kümesi (hafiza/diller), MASSIVE kategori kümeleri (alanlar), leibniz-hafiza oznel.txt ve iliski.txt, oyun.json.
- dosyayi-sil: {"dil": "tr", "tumce": "Dosyayı sil."} -> {"ok": true, "result": {"durum": "kesin", "tur": "emir", "isaret": "emir-govde", "oyun": [{"sozcuk": "dosyayı", "kavram": "dosya", "islev": "buyrugun-konusu"}, {"sozcuk": "sil", "kavram": "silmek", "islev": "buyrulan-is"}]}}
- kitabi-okudun-mu: {"dil": "tr", "tumce": "Kitabı okudun mu?"} -> {"ok": true, "result": {"durum": "kesin", "tur": "soru", "isaret": "soru-isareti", "oyun": [{"sozcuk": "kitabı", "kavram": "kitap", "islev": "sorulan-konu"}, {"sozcuk": "okudun", "kavram": "okumak", "islev": "sorulan-is"}]}}
- bilinmeyen: {"dil": "tr", "tumce": "merhaba nasılsın"} -> {"ok": true, "result": {"durum": "kesin", "tur": "bildirme", "isaret": "varsayilan", "oyun": [], "bilinmeyen": ["merhaba", "nasılsın"]}}
- bos: {"dil": "tr", "tumce": ""} -> {"ok": true, "result": {"durum": "bilmiyorum", "neden": "sozcuk-yok"}}
- dil-fr: {"dil": "fr", "tumce": "Viens ici."} -> {"ok": false, "error": {"code": "INVALID_INPUT", "message": "Girdi koşulları karşılanmadı."}}
