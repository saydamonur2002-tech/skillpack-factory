# WordGrinder: bırakıldı (25 Aralık 2026)

Kullanıcı kararıyla WordGrinder işi durduruldu; yerine Open Document Skills paketlenecek. Yapılanlar silinmedi.

Nerede kaldı:

- Kaynak: https://github.com/davidgiven/wordgrinder etiket `0.8`, commit `ada51b4d4192fcfaf53f778f126b81e9b901ad94` (MIT, düz Lua).
  Yeni sürüm (Luau) fabrikada çalıştırılamadığı için 0.8 ve `lupa 2.9` (MIT, içinde Lua 5.1) kullanıldı.
- Tek işlev tamamlandı: `wordgrinder-splitstring` 1.0.0 (`chain/catalog/`, 56 KB). Lua kaynağı değişmeden `tool/main.py`
  içinde metin olarak durur ve Lua 5.1'de çalışır. Hakem PASS 4/4, Runner iki koşu 5/5 ve aynı (`kanit/pilot-runner-*.txt`).
  Bu pilotta tanım ve bağlama aynı oturumda yazıldı (rol ayrımı yok).
- Bağımlılık klasörü: `bagimlilik/` (lupa 2.9 tekerleği, 4,4 MB, özet kilitli; ağsız kurulum denendi). `chain/requirements-lua.txt`.
- Yarım kalan: `Intersperse`, `Dirname`, `Leafname`, `LargestCommonPrefix`, `ParseStringIntoWords` için sözleşmeler yazıldı,
  test ve bağlama ajanları iş bitmeden durduruldu; bu beş paket üretilmedi.
- Paketlenmeyecekler: `Format` (C tarafı `wg.readu8`), `GetWordSimpleText` ve `UnSmartquotify` (belge durumu `DocumentSet`),
  `ParseArguments` (girdi olarak işlev ister), `xpattern` (gömülü üçüncü taraf kitaplık), öteki testler (C tarafı ve belge durumu).
- Not: lupa tekerleği LuaJIT modülleri de taşır; tekerleğin lisans dosyasında LuaJIT bölümü yoktur. Paket yalnız `lupa.lua51` kullanır.

İmza ve usta onayı yok; ana dala dokunulmadı.
