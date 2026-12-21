# Elle hesap (paket koşusundan önce yazıldı)

Beklenen yanıtlar veriden elle çıkarıldı: dil kümesi (hafiza/diller), MASSIVE kategori kümeleri (alanlar), leibniz-hafiza oznel.txt ve iliski.txt, oyun.json.
- dosyayi-sil: {"dil": "tr", "tumce": "dosyayı sil"} -> {"ok": true, "result": {"durum": "kesin", "nesne": {"kavram": "dosya", "sozcuk": "dosyayı", "kaynak": "belirtme-eki"}}}
- dosyayi-silme: {"dil": "tr", "tumce": "dosyayı silme"} -> {"ok": true, "result": {"durum": "kesin", "nesne": {"kavram": "dosya", "sozcuk": "dosyayı", "kaynak": "belirtme-eki"}, "karsit": {"komut": "silme", "yansima": "sil", "kavram": "silmek"}}}
- remainder: {"dil": "en", "tumce": "What is the remainder of 7 divided by 2?"} -> {"ok": true, "result": {"durum": "kesin", "nesne": {"tur": "kalan", "ozellik": [], "ifade": "the remainder of", "kaynak": "iliski"}}}
- nesne-yok: {"dil": "tr", "tumce": "merhaba nasılsın"} -> {"ok": true, "result": {"durum": "bilmiyorum", "neden": "nesne-yok"}}
- bos: {"dil": "tr", "tumce": ""} -> {"ok": true, "result": {"durum": "bilmiyorum", "neden": "sozcuk-yok"}}
- dil-fr: {"dil": "fr", "tumce": "x"} -> {"ok": false, "error": {"code": "INVALID_INPUT", "message": "Girdi koşulları karşılanmadı."}}
