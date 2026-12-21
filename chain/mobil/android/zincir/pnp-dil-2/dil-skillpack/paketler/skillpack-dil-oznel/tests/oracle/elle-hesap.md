# Elle hesap (paket koşusundan önce yazıldı)

Beklenen yanıtlar veriden elle çıkarıldı: dil kümesi (hafiza/diller), MASSIVE kategori kümeleri (alanlar), leibniz-hafiza oznel.txt ve iliski.txt, oyun.json.
- yorgunum: {"dil": "tr", "metin": "Bugün çok yorgunum."} -> {"ok": true, "result": {"durum": "kesin", "ifade": "yorgunum", "yon": "olumsuz", "nedensellik_disi": true, "oneri": "Dinlenmeye zaman ayırmak ve güvendiğin biriyle konuşmak iyi gelebilir. Bu durum sürerse bir sağlık uzmanına danışmak yararlı olur.", "oneri_turu": "saglik-onerisi"}}
- mutluyum: {"dil": "tr", "metin": "mutluyum"} -> {"ok": true, "result": {"durum": "kesin", "ifade": "mutluyum", "yon": "olumlu", "nedensellik_disi": true, "oneri": "Bu iyi duyguyu bir kez de şüpheyle sına: neye dayandığını ve kalıcı olup olmadığını kendine sorabilirsin.", "oneri_turu": "suphe"}}
- oznel-yok: {"dil": "tr", "metin": "dosyayı sil"} -> {"ok": true, "result": {"durum": "bilmiyorum", "neden": "oznel-ifade-yok"}}
- bos: {"dil": "tr", "metin": ""} -> {"ok": true, "result": {"durum": "bilmiyorum", "neden": "oznel-ifade-yok"}}
- dil-fr: {"dil": "fr", "metin": "x"} -> {"ok": false, "error": {"code": "INVALID_INPUT", "message": "Girdi koşulları karşılanmadı."}}
