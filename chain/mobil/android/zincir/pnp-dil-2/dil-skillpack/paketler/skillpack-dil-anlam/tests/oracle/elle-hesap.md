# Elle hesap (paket koşusundan önce yazıldı)

Beklenen yanıtlar veriden elle çıkarıldı: dil kümesi (hafiza/diller), MASSIVE kategori kümeleri (alanlar), leibniz-hafiza oznel.txt ve iliski.txt, oyun.json.
- dosyayi-sil: {"dil": "tr", "metin": "dosyayı sil"} -> {"ok": true, "result": {"durum": "kesin", "anlam": [{"sozcuk": "dosyayı", "kavram": "dosya", "ozellik": ["dosya"], "alanlar": ["music"]}, {"sozcuk": "sil", "kavram": "silmek", "ozellik": ["silme"], "alanlar": ["alarm", "calendar", "email", "lists", "play"]}], "yon": {"alanlar": ["alarm", "calendar", "email", "lists", "music", "play"], "sozcuk_sayisi": 1}}}
- merhaba-nasilsin: {"dil": "tr", "metin": "merhaba nasılsın"} -> {"ok": true, "result": {"durum": "kesin", "anlam": [{"sozcuk": "merhaba", "kavram": null, "ozellik": [], "alanlar": ["calendar", "datetime", "email", "general", "iot", "lists", "music", "play", "social", "weather"]}, {"sozcuk": "nasılsın", "kavram": null, "ozellik": [], "alanlar": ["email", "general"]}], "yon": {"alanlar": ["email", "general"], "sozcuk_sayisi": 2}}}
- anlam-yok: {"dil": "tr", "metin": "zxqw"} -> {"ok": true, "result": {"durum": "bilmiyorum", "neden": "anlam-yok", "bilinmeyen": ["zxqw"]}}
- bos: {"dil": "tr", "metin": ""} -> {"ok": true, "result": {"durum": "bilmiyorum", "neden": "anlam-yok", "bilinmeyen": []}}
- dil-fr: {"dil": "fr", "metin": "bonjour"} -> {"ok": false, "error": {"code": "INVALID_INPUT", "message": "Girdi koşulları karşılanmadı."}}
