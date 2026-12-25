# Bağlama: https://github.com/sile-typesetter/sile commit d07956942c26b56625c92cdcc46f3124efb54db8 kaynağı ayrı kurulu bağımlılıktan (sile-lua)
# Lua olarak, değişmeden yüklenir ve lupa içindeki Lua 5.4 ile çalışır. Bu dosyada kaynak kodu yoktur.
from pathlib import Path

import lupa
import sile_lua

with lupa.allow_lua_module_loading():  # Lua'nın derlenmiş modülleri (lua-utf8, justenoughicu, rusile) yükleyebilmesi için
    from lupa import lua54


def perform(girdi):
    kok = Path(list(sile_lua.__path__)[0]) / "kaynak"
    modul = Path(list(sile_lua.__path__)[0]) / "modul"
    lua = lua54.LuaRuntime(register_eval=False, register_builtins=False)
    try:
        paket = lua.globals().package
        paket.path = f"{kok}/?.lua;{kok}/?/init.lua;{kok}/lua-libraries/?.lua"
        paket.cpath = f"{modul}/?.so"
        SU = lua.require("core.utilities")
        SU = SU[0] if isinstance(SU, tuple) else SU  # Lua 5.4'te require iki değer döndürür
        tablo = lua.table()
        for anahtar, deger in girdi["pairs"]:
            tablo[anahtar] = deger
        sirali, yineleyici = [], SU.sortedpairs(tablo)
        while (cift := yineleyici()) is not None:
            sirali.append(list(cift))
        return sirali
    except lua54.LuaError as hata:  # kaynak işlevin hatası INVALID_INPUT olur
        raise ValueError(str(hata)) from None
