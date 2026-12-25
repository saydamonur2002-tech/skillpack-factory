# wordgrinder-splitstring sözleşmesi

Görev: WordGrinder `SplitString` işlevini (Lua) çağırmak (https://github.com/davidgiven/wordgrinder commit ada51b4d4192fcfaf53f778f126b81e9b901ad94, 0.8, `src/lua/utils.lua` satır 116-131). Lua kaynağı değiştirilmez ve Python'a çevrilmez; lupa 2.9 içindeki Lua 5.1 ile çalışır. Girdi `str` ve `delim` (Lua deseni); sonuç parçaların dizisi. Örnek yalnız WordGrinder'ın kendi testindeki (`tests/utils.lua`) örnektir.
