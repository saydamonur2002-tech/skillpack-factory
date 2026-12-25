"""SILE: ICU lisansı kabul edildikten sonra eklenen beceri (sayı biçimleme, Roma rakamı)."""
import silefab as F
F.BAG = F.BAG / "sile"
import sile as S
U = S.U
U.update(paket="sile_lua", teker=next(F.BAG.glob("sile_lua-*.whl")))
U["kurulu_surum"] = F.kos(F.PY, "-c", "import importlib.metadata as m; print(m.version('sile-lua'))").strip()
U["lisans_adi"] = f"sile-lua-{U['kurulu_surum']}-LICENSES.txt".replace("+", "-")
B = [dict(ad="sile-format-number-roman", sembol="utilities.formatNumber",
      eslem='return SU.formatNumber(girdi["number"], lua.table_from({"system": girdi["system"]}))',
      eslem_aciklama="`number` ilk argümandır; `system` ikinci argümandaki seçenek tablosunun `system` alanıdır. Dönen metin sonuçtur.",
      girdi={"type": "object", "additionalProperties": False, "required": ["number", "system"],
             "properties": {"number": {"type": "integer", "minimum": 1, "maximum": 3999}, "system": {"enum": ["roman", "ROMAN"]}}},
      sonuc={"type": "string"}, yanlis_tur="a",
      ornekler={"kucuk-1984": {"number": 1984, "system": "roman"}, "buyuk-1984": {"number": 1984, "system": "ROMAN"}},
      testte={"kucuk-1984": "mcmlxxxiv", "buyuk-1984": "MCMLXXXIV"}, sinif={"kucuk-1984": "kucuk-harf", "buyuk-1984": "buyuk-harf"},
      kapsam={"kucuk-harf": "`roman` sistemi küçük harfli Roma rakamı verir.", "buyuk-harf": "`ROMAN` sistemi büyük harfli Roma rakamı verir."},
      aciklama="SILE SU.formatNumber işleviyle bir tamsayıyı Roma rakamı olarak yazar (roman küçük, ROMAN büyük harf). SILE belgelerindeki "
               "sayfa ve bölüm numaralarının Roma rakamlı yazımı gerektiğinde seçilir.",
      gorev="Bir tamsayı SILE dizgi motorunun `SU.formatNumber` işleviyle Roma rakamı olarak yazılır.",
      kaynak_aciklama=None,
      islev="`number` yazılacak tamsayıdır; `system` `roman` (küçük harf) ya da `ROMAN` (büyük harf) olur. Çağrı `SU.formatNumber(number, { system = system })` biçimindedir.",
      sinirlar="- Yalnız `roman` ve `ROMAN` sistemleri; öteki sistemler ve biçemler SILE motorunun tamamını ister.\n- Sayı 1 ile 3999 arasındadır.\n- Biçimleme ICU kitaplığıyla yapılır (sistemdeki ICU 74).\n",
      ogreti="Sonuç, kaynak `formatNumber` işlevinin aynı sayı ve sistemle döndürdüğü metindir.",
      test="core/utilities/numbers_spec.lua", test_yeri="`Numbering systems` bölümü")]
for b in B: print(F.beceri_yaz(U, b))
F.kur(*[b["ad"] for b in B])
