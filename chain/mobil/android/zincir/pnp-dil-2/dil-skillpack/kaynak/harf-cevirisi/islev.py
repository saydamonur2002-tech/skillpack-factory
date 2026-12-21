# ---------------------------------------------------------------- işlev
# Kullanıcı (19 Ara, onaylı liste 3): "Harf çevirisi: Kiril, Yunan ve Arap harflerini Latin harflerine çevirir."
# KURAL: harf harf tablo çevirisi.
#   Kiril: ISO 9:1995 (Rus, Ukrayna, Belarus, Sırp ve Makedon harfleri; büyük harf karşılığıyla).
#   Yunan: ELOT 743'ün basit harf-harf biçimi (θ->th, χ->ch, ψ->ps, η->i, ω->o, υ->y, β->v;
#          vurgulu ünlüler vurgusuz karşılığa). Çift harf kuralları (αυ, μπ, γγ...) uygulanmaz.
#   Arap: DIN 31635 ünsüz değerleri. Harekeler yazılmadığından çıktı ünsüz iskeletidir.
# SEÇİM (benim): girdi önce NFC biçimine getirilir. Tabloda olmayan harf (Unicode L sınıfı)
#   aynen kalır ve "cevrilmeyen" listesine (ilk görülme sırasıyla, tekrarsız) girer; harf
#   olmayan karakter (boşluk, rakam, noktalama) aynen kalır, listeye girmez. Arap metinde
#   harekeler (U+064B..U+065F, U+0670) ve uzatma çizgisi (U+0640) atılır. Yunan büyük Θ, Χ, Ψ
#   "Th", "Ch", "Ps" olur (tümü büyük sözcükte de). Seçilen yazının hiçbir harfi yoksa
#   bilmiyorum.
import unicodedata

KIRIL = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "ë", "ж": "ž",
    "з": "z", "и": "i", "й": "j", "к": "k", "л": "l", "м": "m", "н": "n", "о": "o",
    "п": "p", "р": "r", "с": "s", "т": "t", "у": "u", "ф": "f", "х": "h", "ц": "c",
    "ч": "č", "ш": "š", "щ": "ŝ", "ъ": "ʺ", "ы": "y", "ь": "ʹ", "э": "è", "ю": "û",
    "я": "â",
    # Ukrayna
    "і": "ì", "ї": "ï", "є": "ê", "ґ": "g\u0300",
    # Belarus
    "ў": "ŭ",
    # Sırp
    "ђ": "đ", "ј": "ǰ", "љ": "l\u0302", "њ": "n\u0302", "ћ": "ć", "џ": "d\u0302",
    # Makedon
    "ѓ": "ǵ", "ќ": "ḱ", "ѕ": "ẑ",
}
KIRIL_BUYUK = {
    "А": "A", "Б": "B", "В": "V", "Г": "G", "Д": "D", "Е": "E", "Ё": "Ë", "Ж": "Ž",
    "З": "Z", "И": "I", "Й": "J", "К": "K", "Л": "L", "М": "M", "Н": "N", "О": "O",
    "П": "P", "Р": "R", "С": "S", "Т": "T", "У": "U", "Ф": "F", "Х": "H", "Ц": "C",
    "Ч": "Č", "Ш": "Š", "Щ": "Ŝ", "Ъ": "ʺ", "Ы": "Y", "Ь": "ʹ", "Э": "È", "Ю": "Û",
    "Я": "Â",
    "І": "Ì", "Ї": "Ï", "Є": "Ê", "Ґ": "G\u0300",
    "Ў": "Ŭ",
    "Ђ": "Đ", "Ј": "J\u030c", "Љ": "L\u0302", "Њ": "N\u0302", "Ћ": "Ć", "Џ": "D\u0302",
    "Ѓ": "Ǵ", "Ќ": "Ḱ", "Ѕ": "Ẑ",
}
KIRIL.update(KIRIL_BUYUK)

YUNAN = {
    "α": "a", "β": "v", "γ": "g", "δ": "d", "ε": "e", "ζ": "z", "η": "i", "θ": "th",
    "ι": "i", "κ": "k", "λ": "l", "μ": "m", "ν": "n", "ξ": "x", "ο": "o", "π": "p",
    "ρ": "r", "σ": "s", "ς": "s", "τ": "t", "υ": "y", "φ": "f", "χ": "ch", "ψ": "ps",
    "ω": "o",
    "ά": "a", "έ": "e", "ή": "i", "ί": "i", "ό": "o", "ύ": "y", "ώ": "o",
    "ϊ": "i", "ϋ": "y", "ΐ": "i", "ΰ": "y",
    "Α": "A", "Β": "V", "Γ": "G", "Δ": "D", "Ε": "E", "Ζ": "Z", "Η": "I", "Θ": "Th",
    "Ι": "I", "Κ": "K", "Λ": "L", "Μ": "M", "Ν": "N", "Ξ": "X", "Ο": "O", "Π": "P",
    "Ρ": "R", "Σ": "S", "Τ": "T", "Υ": "Y", "Φ": "F", "Χ": "Ch", "Ψ": "Ps", "Ω": "O",
    "Ά": "A", "Έ": "E", "Ή": "I", "Ί": "I", "Ό": "O", "Ύ": "Y", "Ώ": "O",
    "Ϊ": "I", "Ϋ": "Y",
}

ARAP = {
    "ء": "ʾ", "أ": "ʾ", "إ": "ʾ", "ؤ": "ʾ", "ئ": "ʾ", "آ": "ʾā",
    "ا": "ā", "ى": "ā", "ب": "b", "ت": "t", "ث": "ṯ", "ج": "ǧ", "ح": "ḥ", "خ": "ḫ",
    "د": "d", "ذ": "ḏ", "ر": "r", "ز": "z", "س": "s", "ش": "š", "ص": "ṣ", "ض": "ḍ",
    "ط": "ṭ", "ظ": "ẓ", "ع": "ʿ", "غ": "ġ", "ف": "f", "ق": "q", "ك": "k", "ل": "l",
    "م": "m", "ن": "n", "ه": "h", "ة": "h", "و": "w", "ي": "y",
}
ARAP_ATILAN = set(chr(k) for k in range(0x064B, 0x0660)) | {"\u0670", "\u0640"}

TABLOLAR = {"kiril": KIRIL, "yunan": YUNAN, "arap": ARAP}


def islev_cagri(girdi):
    tablo = TABLOLAR[girdi["yazi"]]
    metin = unicodedata.normalize("NFC", girdi["metin"])
    cikti, cevrilmeyen, cevrilen_sayi = [], [], 0
    for c in metin:
        if girdi["yazi"] == "arap" and c in ARAP_ATILAN:
            continue
        if c in tablo:
            cikti.append(tablo[c])
            cevrilen_sayi += 1
            continue
        cikti.append(c)
        if unicodedata.category(c).startswith("L") and c not in cevrilmeyen:
            cevrilmeyen.append(c)
    if cevrilen_sayi == 0:
        return {"durum": "bilmiyorum", "neden": "yazi-harfi-yok"}
    return {"durum": "kesin", "metin": "".join(cikti), "cevrilmeyen": cevrilmeyen}
