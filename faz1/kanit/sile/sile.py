"""SILE (https://github.com/sile-typesetter/sile) becerileri: uygulama tanımı ve beceri tanımları. Çalıştırma: silefab dizininden."""
import subprocess, sys
import silefab as F
C = "d07956942c26b56625c92cdcc46f3124efb54db8"
K = F.CALISMA / "sile"
Y = F.YAPIM
agac = subprocess.run(["cargo", "tree", "-p", "rusile", "--features", "lua54", "-e", "normal", "--locked", "--prefix", "none", "-f", "{p} | {l}"],
                      cwd=K, capture_output=True, text=True, check=True).stdout
DERLEME_ANI = {"syn", "quote", "proc-macro2", "heck", "unicode-ident"}  # yalnız proc-macro sandıklarının bağımlılıkları; ikiliye girmez
sandiklar = sorted({(s.split()[0], s.split()[1].lstrip("v"), s.split(" | ")[1].replace(" (*)", "").strip()) for s in agac.splitlines()
                    if "(proc-macro)" not in s and s.split()[0] not in DERLEME_ANI | {"sile", "rusile"}})
YAPIM_MD = f"""# sile-lua yapım kaydı

Kaynak: https://github.com/sile-typesetter/sile commit {C} (MIT). Hiçbir kaynak dosya değiştirilmedi; el yazımı sarmalayıcı,
taklit modül ya da yama yok. Lua dosyaları `git show {C}:<yol>` ile alındı (özetler kaynak-dosyalari.txt içinde).

`core/utilities/init.lua` yüklenirken `bitshim` (depoda, Lua), `lua-utf8`, `rusile` ve (numbers.lua, sorting.lua üzerinden)
`justenoughicu` modüllerini ister. Derlenmiş üç modül lupa 2.9 içindeki Lua 5.4.9 için, lupa 2.9 kaynak dağıtımındaki
başlıklarla (third-party/lua54; sha256 885a3c95ff7fad998bced6c576c69fa69ce6e245239a209be4693e9c8110fd6f) derlendi; Lua kitaplığına
bağlanmazlar, simgeleri lupa'nın `allow_lua_module_loading()` (RTLD_GLOBAL) ile açtığı lupa.lua54 modülünden çözerler.

Ortam: linux x86_64, gcc 13.3.0, rustc/cargo 1.100.1, ICU 74 (sistem, libicu-dev).

    H=<lupa-2.9 sdist>/third-party/lua54
    # luautf8 0.1.6 (MIT), https://github.com/starwing/luautf8/archive/refs/tags/0.1.6.tar.gz
    #   sha256 b76873b4afb09abd00508a66887ae1658492078869f9414c334dea35b5769656
    gcc -O2 -fPIC -shared -I$H -o so/lua-utf8.so luautf8-0.1.6/lutf8lib.c
    # SILE'ın kendi C modülü; sistemdeki ICU 74'e dinamik bağlanır (ICU lisansı Unicode-3.0; dağıtıma konmadı)
    gcc -O2 -fPIC -shared -I$H -Isile/justenough -o so/justenoughicu.so sile/justenough/justenoughicu.c -licui18n -licuuc -licuio
    # SILE'ın kendi Rust sandığı (mlua "module" kipinde; Lua'ya bağlanmaz)
    (cd sile && cargo build --release -p rusile --features lua54 --locked --target-dir ../sile-yapim/target)
    cp target/release/librusile.so so/rusile.so

rusile.so içine statik bağlanan Rust sandıkları (cargo tree -p rusile --features lua54 -e normal; proc-macro olanlar hariç):

{chr(10).join(f"    {a} {s} ({l})" for a, s, l in sandiklar)}

Kıyas için aynı üç modül ayrıca LuaJIT 2.1 başlıklarıyla (third-party/luajit21/src; justenoughicu için compat-5.3.c eklenerek,
rusile `--features luajit` ile) derlendi; bunlar dağıtımda değildir, yalnız references/upstream-oracle.py tarafından kullanılır.

Tekerlek etiketi `py3-none-any` olsa da içerik linux x86_64 ikilisidir ve çalışma anında libicui18n.so.74 / libicuuc.so.74 ister.
"""
U = dict(kisa="sile", repo="https://github.com/sile-typesetter/sile", commit=C, kaynak=K, spdx="MIT",
         hak="Copyright © 2012-2023 Simon Cozens, Caleb Maclennan", lisans_dosyasi="LICENSE.md", surum="0.15.13+" + C[:12],
         lua=["core/utilities/init.lua", "core/utilities/ast.lua", "core/utilities/numbers.lua", "core/utilities/sorting.lua", "lua-libraries/bitshim.lua"],
         moduller={"lua-utf8.so": "luautf8 0.1.6 lutf8lib.c, MIT", "justenoughicu.so": "SILE justenough/justenoughicu.c, MIT; ICU 74'e dinamik bağlı",
                   "rusile.so": "SILE rusile sandığı, MIT; Rust sandıkları statik bağlı"},
         sandiklar=sandiklar, yapim_md=YAPIM_MD,
         ek_lisans=[("luautf8 0.1.6 (MIT; lua-utf8.so)", Y / "indir/x-luautf8-0.1.6.tar.gz/luautf8-0.1.6/LICENSE"),
                    ("lua-libraries/bitshim.lua: lua-http v0.3 http/bit.lua (MIT) — SILE deposundaki dosyanın başlığına bakınız; metin SILE lisansıyla aynı MIT metnidir", K / "LICENSE.md")])
T = "core/utilities/init_spec.lua"
B = [
 dict(ad="sile-utf8-to-utf16be-hexencoded", sembol="utilities.utf8_to_utf16be_hexencoded",
      eslem='return SU.utf8_to_utf16be_hexencoded(girdi["str"])',
      eslem_aciklama="`str` alanı tek argümandır, dönen metin sonuçtur.",
      girdi={"type": "object", "additionalProperties": False, "required": ["str"], "properties": {"str": {"type": "string"}}},
      sonuc={"type": "string"}, yanlis_tur=1,
      ornekler={"foo": {"str": "foo"}}, testte={"foo": "feff0066006f006f"}, sinif={"foo": "ascii-metin"},
      kapsam={"ascii-metin": "ASCII harflerden oluşan metin BOM ile başlayan UTF-16BE baytlarının onaltılık yazımına çevrilir."},
      aciklama="SILE SU.utf8_to_utf16be_hexencoded işleviyle bir UTF-8 metni, başında BOM (feff) olan büyük uçlu UTF-16'ya çevirip onaltılık "
               "(hex) metin olarak verir. PDF metin dizgileri gibi UTF-16BE onaltılık gösterim gerektiğinde seçilir.",
      gorev="Bir metin SILE dizgi motorunun `SU.utf8_to_utf16be_hexencoded` işleviyle BOM'lu UTF-16BE baytlarının onaltılık yazımına çevrilir.",
      kaynak_aciklama="Convert a UTF-8 string to big-endian UTF-16, then encode in hex.",
      islev="`str` çevrilecek metindir. Çağrı `SU.utf8_to_utf16be_hexencoded(str)` biçimindedir; sonuç küçük harfli onaltılık metindir ve `feff` ile başlar.",
      ogreti="Sonuç, kaynak `utf8_to_utf16be_hexencoded` işlevinin aynı metinle döndürdüğü onaltılık metindir.",
      test=T, test_yeri="`utf8_to_utf16be_hexencoded` bölümü"),
 dict(ad="sile-sortedpairs", sembol="utilities.sortedpairs",
      eslem='''tablo = lua.table()
for anahtar, deger in girdi["pairs"]:
    tablo[anahtar] = deger
sirali, yineleyici = [], SU.sortedpairs(tablo)
while (cift := yineleyici()) is not None:
    sirali.append(list(cift))
return sirali''',
      eslem_aciklama="`pairs` içindeki [anahtar, değer] çiftleri sırayla bir Lua tablosuna konur (işlevin tek argümanı); dönen yineleyici "
                     "bitene kadar çağrılır ve verdiği (anahtar, değer) çiftleri sırayla listeye yazılır.",
      girdi={"type": "object", "additionalProperties": False, "required": ["pairs"], "properties": {"pairs": {"type": "array", "items": {
          "type": "array", "minItems": 2, "maxItems": 2,
          "prefixItems": [{"type": ["string", "integer"], "minimum": -9007199254740991, "maximum": 9007199254740991}, {"type": "string"}]}}}},
      sonuc={"type": "array", "items": {"type": "array", "minItems": 2, "maxItems": 2}}, yanlis_tur="a",
      ornekler={"metin-anahtarlar": {"pairs": [["c", "third"], ["a", "first"], ["b", "second"]]},
                "karisik-anahtarlar": {"pairs": [[2, "two"], ["1", "one string"], [1, "one number"], ["b", "bee"], ["a", "ay"]]},
                "bos-tablo": {"pairs": []}},
      testte={"metin-anahtarlar": [["a", "first"], ["b", "second"], ["c", "third"]],
              "karisik-anahtarlar": [[1, "one number"], [2, "two"], ["1", "one string"], ["a", "ay"], ["b", "bee"]], "bos-tablo": []},
      sinif={"metin-anahtarlar": "metin-anahtar", "karisik-anahtarlar": "karisik-anahtar", "bos-tablo": "bos-tablo"}, uclar=["bos-tablo"],
      kapsam={"metin-anahtar": "Anahtarların hepsi metindir; çiftler anahtar sırasıyla döner.",
              "karisik-anahtar": "Sayı ve metin anahtarlar karışıktır; önce sayılar, sonra metinler sıralanır.",
              "bos-tablo": "Boş tablo hiç çift vermez."},
      aciklama="SILE SU.sortedpairs işleviyle anahtar-değer çiftlerini anahtar sırasına dizer: önce sayı anahtarlar küçükten büyüğe, sonra metin "
               "anahtarlar. Bir tablonun çiftlerinin SILE'ın belirlenimli sırasıyla gezilmesi gerektiğinde seçilir.",
      gorev="Anahtar-değer çiftleri SILE dizgi motorunun `SU.sortedpairs` işleviyle sıralanmış anahtar sırasına dizilir.",
      kaynak_aciklama="Iterate over key/value pairs in sequence of the sorted keys.",
      islev="`pairs`, [anahtar, değer] çiftlerinin dizisidir; anahtar metin ya da tamsayı, değer metindir. Çiftler bir Lua tablosuna konur ve "
            "`SU.sortedpairs(tablo)` yineleyicisinin verdiği sırayla [anahtar, değer] dizisi olarak döner.",
      sinirlar="- Aynı anahtar birden çok kez verilirse tabloda son verilen değer kalır.\n- Metin anahtarlar Lua'nın bayt sıralamasıyla (`<`) karşılaştırılır.\n",
      ogreti="Sonuç, kaynak `sortedpairs` yineleyicisinin aynı tabloyla verdiği çiftlerdir: sayı anahtarlar metin anahtarlardan önce gelir, aynı türdeki anahtarlar `<` ile sıralanır.",
      test=T, test_yeri="`sortedpairs` bölümü"),
]
if __name__ == "__main__":
    if "kur" in sys.argv: F.uygulama_kur(U); print(U["teker"].name, F.sha(U["teker"]), U["kurulu_surum"])
    else:
        U.update(paket="sile_lua", teker=next(F.BAG.glob("sile_lua-*.whl")), lisans_adi=None)
        U["kurulu_surum"] = F.kos(F.PY, "-c", "import importlib.metadata as m; print(m.version('sile-lua'))").strip()
        U["lisans_adi"] = f"sile-lua-{U['kurulu_surum']}-LICENSES.txt".replace("+", "-")
    for b in B:
        print(F.beceri_yaz(U, b))
    F.kur(*[b["ad"] for b in B])
