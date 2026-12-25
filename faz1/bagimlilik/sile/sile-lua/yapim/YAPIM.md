# sile-lua yapım kaydı

Kaynak: https://github.com/sile-typesetter/sile commit d07956942c26b56625c92cdcc46f3124efb54db8 (MIT). Hiçbir kaynak dosya değiştirilmedi; el yazımı sarmalayıcı,
taklit modül ya da yama yok. Lua dosyaları `git show d07956942c26b56625c92cdcc46f3124efb54db8:<yol>` ile alındı (özetler kaynak-dosyalari.txt içinde).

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

    anstream 1.0.0 (MIT OR Apache-2.0)
    anstyle 1.0.14 (MIT OR Apache-2.0)
    anstyle-parse 1.0.0 (MIT OR Apache-2.0)
    anstyle-query 1.1.5 (MIT OR Apache-2.0)
    anyhow 1.0.104 (MIT OR Apache-2.0)
    bitflags 2.13.1 (MIT OR Apache-2.0)
    bstr 1.13.1 (MIT OR Apache-2.0)
    cfg-if 1.0.4 (MIT OR Apache-2.0)
    clap 4.6.6 (MIT OR Apache-2.0)
    clap_builder 4.6.6 (MIT OR Apache-2.0)
    clap_lex 1.1.0 (MIT OR Apache-2.0)
    colorchoice 1.0.5 (MIT OR Apache-2.0)
    either 1.18.0 (MIT OR Apache-2.0)
    inventory 0.3.24 (MIT OR Apache-2.0)
    is_terminal_polyfill 1.70.2 (MIT OR Apache-2.0)
    libc 0.2.189 (MIT OR Apache-2.0)
    linux-raw-sys 0.12.1 (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT)
    lock_api 0.4.14 (MIT OR Apache-2.0)
    memchr 2.8.3 (Unlicense OR MIT)
    mlua 0.12.1 (MIT)
    mlua-sys 0.12.0 (MIT)
    num-traits 0.2.19 (MIT OR Apache-2.0)
    parking_lot 0.12.5 (MIT OR Apache-2.0)
    parking_lot_core 0.9.12 (MIT OR Apache-2.0)
    rustc-hash 2.1.3 (Apache-2.0 OR MIT)
    rustix 1.1.4 (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT)
    scopeguard 1.2.0 (MIT OR Apache-2.0)
    semver 1.0.28 (MIT OR Apache-2.0)
    smallvec 1.16.0 (MIT OR Apache-2.0)
    snafu 0.9.2 (MIT OR Apache-2.0)
    strsim 0.11.1 (MIT)
    terminal_size 0.4.4 (MIT OR Apache-2.0)
    utf8parse 0.2.2 (Apache-2.0 OR MIT)

Kıyas için aynı üç modül ayrıca LuaJIT 2.1 başlıklarıyla (third-party/luajit21/src; justenoughicu için compat-5.3.c eklenerek,
rusile `--features luajit` ile) derlendi; bunlar dağıtımda değildir, yalnız references/upstream-oracle.py tarafından kullanılır.

Tekerlek etiketi `py3-none-any` olsa da içerik linux x86_64 ikilisidir ve çalışma anında libicui18n.so.74 / libicuuc.so.74 ister.
