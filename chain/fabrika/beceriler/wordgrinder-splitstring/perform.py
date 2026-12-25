# Aşağıdaki Lua kaynağı https://github.com/davidgiven/wordgrinder commit ada51b4d4192fcfaf53f778f126b81e9b901ad94 (0.8)
# dosyasından satır satır, değiştirilmeden kopyalanmıştır. Lua olarak kalır; lupa (Lua 5.1) içinde çalışır.
# Yalnız içe aktarma ve en alttaki perform bu pakete aittir (bağlama).
import lupa.lua51

# ---- src/lua/utils.lua satır 116-131
LUA = r'''
function SplitString(str, delim)
    -- Eliminate bad cases...
    if not str:find(delim) then
    	return {str}
    end

    local result = {}
    local pat = "(.-)" .. delim .. "()"
    local lastPos
    for part, pos in str:gmatch(pat) do
		result[#result+1] = part
		lastPos = pos
    end
	result[#result+1] = str:sub(lastPos)
    return result
end
'''


def perform(girdi):
    lua = lupa.lua51.LuaRuntime(register_eval=False, register_builtins=False)
    lua.execute(LUA)
    islev = lua.globals().SplitString
    return list(islev(girdi["str"], girdi["delim"]).values())
