# Kaynak

Doğrudan upstream uygulaması (`upstream_direct`). Çalışan sembol: islev_cagri, tool/main.py. Upstream: https://github.com/adam2go/purejq commit `0934098ccbf3d86079d4dbbdd5c15513e9c6c7d7`, giriş `src/purejq/__init__.py`, sembol `compile`. Kaynak dosyaları references/upstream/ altında özgün baytlarıyla durur; tool/main.py onları oradan içe aktarır, başka kopya ya da kurulu dağıtım kullanılmaz.

Eşleme: islev_cagri her ifadenin önüne (varsa) `tanimlar` metnini bir boşlukla ekler, kaynağı `purejq.parser.parse` ile ayrıştırıp kapsam dışı adları arar, `purejq.compile(kaynak)` ile derler, `Program.run(veri)` üretecinden yalnız ilk çıktıyı alır ve `purejq.encode` ile jq'nun kendi JSON yazımına çevirip geri okur. purejq değiştirilmedi; `cli.py` ve `py.typed` pakete alınmadı (çalışma yolunda kullanılmıyor).

Bağımsız kıyas: jq 1.7'nin C uygulaması (references/expected-results.md). Ayrıca sohbet planının bu depodaki 84 ayrı ifadesi 12 sohbet turunda kaydedilen 557 ifade-durum çiftinde jq 1.7 ile aynı sonucu verdi (22 Ara 2026, Linux x86_64). purejq kendi belgesine göre jq'nun test takımının %96,2'sini geçer; jq ile her ifadede aynı sonuç güvencesi yoktur.

Kaynak kıyası: references/upstream-oracle.py purejq'yu ayrı süreçte doğrudan çağırır (beceri kodu olmadan); tests/test_upstream.py, purejq'ya iletilebilen 17 vektörün her birinde beceri çıktısını bu çıktıyla karşılaştırır. Yeniden çalıştırma: `python -I -B references/upstream-oracle.py`. Girdi eşlemesi: `tanimlar` + boşluk + ifade purejq.compile'a, `veri` Program.run'a verilir. Çıktı eşlemesi betiğin başında yazılıdır.

Çıktı yazımı: yanıt RFC 8785 JCS'dir; kayan sayılar ECMAScript sayı yazımıyla (tool/main.py, _jas_sayi) yazılır.
