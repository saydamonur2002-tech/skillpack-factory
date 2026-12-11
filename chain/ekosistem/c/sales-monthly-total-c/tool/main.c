/*
 * sales-monthly-total-c 0.1.0 — DENEYSEL, Standart v3.0.0 kapsamı dışında (F7).
 *
 * Satış satırlarını takvim ayına göre kesin ondalık aritmetikle toplar. sales-monthly-total
 * 0.1.0 (Python) paketinin C uyarlamasıdır: aynı şemalar, aynı yanıt baytları, aynı çıkış kodları.
 *
 * Bağımsız (freestanding) yazılmıştır: C kütüphanesi, libgcc, kayan nokta ve üçüncü taraf kod
 * yoktur. İkiliye yalnız bu dosya ve sinirlar.h girer. Linux x86_64 sistem çağrıları: read,
 * write, exit_group.
 *
 * Çağrı: stdin'den EOF'a kadar tek JSON nesnesi; stdout'a RFC 8785 JCS + tek LF.
 * Çıkış kodları: 0 başarı, 2 girdi hatası, 3 iç hata.
 *
 * Python başvurusunun kenar davranışları bilerek aynen izlenir (SOURCE.md, "Bilinen farklar"):
 *  - Desenler Python re.search anlamıyla okunur: '$' metnin sonunda ya da sondaki tek LF'den
 *    önce tutar. Bu yüzden "TRY\n" para birimi ve "100\n" tutarı kabul edilir.
 *  - JSON iç içelik sınırı, başvurudaki rfc8785.dumps özyinelemesinin Python yığın sınırıdır
 *    (bkz. deger_oku, ITHAL_BEDELI). Sınırı aşan girdi INVALID_JSON olur. Bu eşik başvurunun
 *    Python sürümüne bağlıdır; sözleşmenin değil, ortamın özelliğidir.
 */

typedef unsigned long uzunluk;
typedef long isaretli;
typedef unsigned long long u64;
typedef unsigned int u32;

#include "sinirlar.h"

/* ---------- sistem çağrıları ve başlangıç ---------- */

static isaretli sistem3(isaretli no, isaretli a, isaretli b, isaretli c) {
    isaretli r;
    __asm__ volatile("syscall" : "=a"(r) : "a"(no), "D"(a), "S"(b), "d"(c) : "rcx", "r11", "memory");
    return r;
}

#define SYS_READ 0
#define SYS_WRITE 1
#define EINTR 4

int kok_main(void);

__asm__(".text\n"
        ".global _start\n"
        "_start:\n"
        "    xor %rbp, %rbp\n"
        "    and $-16, %rsp\n"
        "    call kok_main\n"
        "    mov %eax, %edi\n"
        "    mov $231, %eax\n" /* exit_group */
        "    syscall\n"
        "    hlt\n");

/* Derleyicinin kendiliğinden çağırabileceği iki işlev. */
void *memcpy(void *h, const void *k, uzunluk n) {
    unsigned char *d = h;
    const unsigned char *s = k;
    while (n--) *d++ = *s++;
    return h;
}

void *memset(void *h, int c, uzunluk n) {
    unsigned char *d = h;
    while (n--) *d++ = (unsigned char)c;
    return h;
}

static int esit(const void *a, const void *b, uzunluk n) {
    const unsigned char *x = a, *y = b;
    for (uzunluk i = 0; i < n; i++)
        if (x[i] != y[i]) return 0;
    return 1;
}

static int karsilastir(const void *a, const void *b, uzunluk n) {
    const unsigned char *x = a, *y = b;
    for (uzunluk i = 0; i < n; i++)
        if (x[i] != y[i]) return x[i] < y[i] ? -1 : 1;
    return 0;
}

static uzunluk uzun(const char *s) {
    uzunluk n = 0;
    while (s[n]) n++;
    return n;
}

/* ---------- bellek: tek seferlik bölge ---------- */

#define GIRDI_SINIRI 65536
#define BOLGE_BAYT (16u << 20)

static unsigned char bolge[BOLGE_BAYT] __attribute__((aligned(16)));
static uzunluk bolge_dolu;

static uzunluk hizala(uzunluk n) { return (n + 15) & ~(uzunluk)15; }

static void *ayir(uzunluk n) {
    n = hizala(n);
    if (n > BOLGE_BAYT - bolge_dolu) return 0;
    void *p = bolge + bolge_dolu;
    bolge_dolu += n;
    memset(p, 0, n);
    return p;
}

/* ---------- hata ve çıktı ---------- */

enum { HATA_YOK = 0, INPUT_TOO_LARGE, INVALID_JSON, INVALID_INPUT, INTERNAL_ERROR };

static const char *const KOD[] = {"", "INPUT_TOO_LARGE", "INVALID_JSON", "INVALID_INPUT", "INTERNAL_ERROR"};
/* §5.2 sabit metinleri (UTF-8). */
static const char *const METIN[] = {
    "",
    "Girdi boyut s\xc4\xb1n\xc4\xb1r\xc4\xb1n\xc4\xb1 a\xc5\x9f" "t\xc4\xb1.",
    "Girdi ge\xc3\xa7" "erli JSON de\xc4\x9f" "il.",
    "Girdi ko\xc5\x9f" "ullar\xc4\xb1 kar\xc5\x9f\xc4\xb1lanmad\xc4\xb1.",
    "\xc4\xb0\xc5\x9f" "lev tamamlanamad\xc4\xb1.",
};

#define CIKTI_BAYT (1u << 20)
static char cikti[CIKTI_BAYT];
static uzunluk cikti_uz;

static int yaz(const char *p, uzunluk n) {
    if (n > CIKTI_BAYT - cikti_uz) return -1;
    memcpy(cikti + cikti_uz, p, n);
    cikti_uz += n;
    return 0;
}

static int yazs(const char *s) { return yaz(s, uzun(s)); }

/* RFC 8785 §3.2.2.2: yalnız " \ ve U+0000–U+001F kaçışlanır; geri kalan UTF-8 olduğu gibi. */
static int yaz_dize(const unsigned char *s, uzunluk n) {
    static const char hex[] = "0123456789abcdef";
    if (yazs("\"")) return -1;
    for (uzunluk i = 0; i < n; i++) {
        unsigned char c = s[i];
        char k[7];
        const char *e = 0;
        switch (c) {
        case '"': e = "\\\""; break;
        case '\\': e = "\\\\"; break;
        case '\b': e = "\\b"; break;
        case '\f': e = "\\f"; break;
        case '\n': e = "\\n"; break;
        case '\r': e = "\\r"; break;
        case '\t': e = "\\t"; break;
        default:
            if (c < 0x20) {
                k[0] = '\\'; k[1] = 'u'; k[2] = '0'; k[3] = '0';
                k[4] = hex[c >> 4]; k[5] = hex[c & 15]; k[6] = 0;
                e = k;
            }
        }
        if (e ? yazs(e) : yaz((const char *)&c, 1)) return -1;
    }
    return yazs("\"");
}

static int bitir(int kod) {
    if (kod != HATA_YOK) {
        cikti_uz = 0;
        if (yazs("{\"error\":{\"code\":\"") || yazs(KOD[kod]) || yazs("\",\"message\":\"") ||
            yazs(METIN[kod]) || yazs("\"},\"ok\":false}"))
            return 3;
    }
    if (yazs("\n")) return 3;
    uzunluk yazilan = 0;
    while (yazilan < cikti_uz) {
        isaretli r = sistem3(SYS_WRITE, 1, (isaretli)(cikti + yazilan), (isaretli)(cikti_uz - yazilan));
        if (r == -EINTR) continue;
        if (r <= 0) return 3;
        yazilan += (uzunluk)r;
    }
    if (kod == HATA_YOK) return 0;
    return kod == INTERNAL_ERROR ? 3 : 2;
}

/* ---------- UTF-8 (katı: Python'un utf-8 çözücüsüyle aynı reddetme kümesi) ---------- */

static int utf8_gecerli(const unsigned char *s, uzunluk n) {
    uzunluk i = 0;
    while (i < n) {
        unsigned char c = s[i];
        if (c < 0x80) { i++; continue; }
        uzunluk uz;
        unsigned char alt = 0x80, ust = 0xBF;
        if (c >= 0xC2 && c <= 0xDF) uz = 2;
        else if (c == 0xE0) { uz = 3; alt = 0xA0; }
        else if (c >= 0xE1 && c <= 0xEC) uz = 3;
        else if (c == 0xED) { uz = 3; ust = 0x9F; } /* vekil kod noktaları yok */
        else if (c >= 0xEE && c <= 0xEF) uz = 3;
        else if (c == 0xF0) { uz = 4; alt = 0x90; }
        else if (c >= 0xF1 && c <= 0xF3) uz = 4;
        else if (c == 0xF4) { uz = 4; ust = 0x8F; }
        else return 0;
        if (i + uz > n) return 0;
        if (s[i + 1] < alt || s[i + 1] > ust) return 0;
        for (uzunluk j = 2; j < uz; j++)
            if (s[i + j] < 0x80 || s[i + j] > 0xBF) return 0;
        i += uz;
    }
    return 1;
}

/* ---------- JSON ağacı ---------- */

enum { T_NULL, T_BOOL, T_SAYI, T_DIZE, T_DIZI, T_NESNE };

typedef struct dugum {
    int tur;
    const unsigned char *dize; /* T_DIZE: çözülmüş UTF-8 */
    uzunluk dize_uz;
    const unsigned char *anahtar; /* nesne öğesiyse anahtarı */
    uzunluk anahtar_uz;
    struct dugum *ilk, *son, *sonraki; /* T_DIZI ve T_NESNE öğeleri */
    uzunluk adet;
} dugum;

typedef struct {
    const unsigned char *s;
    uzunluk n, i;
    int hata;
} okur;

static void bosluk(okur *o) {
    while (o->i < o->n) {
        unsigned char c = o->s[o->i];
        if (c == ' ' || c == '\t' || c == '\n' || c == '\r') o->i++;
        else break;
    }
}

static int hex4(okur *o, u32 *deger) {
    if (o->i + 4 > o->n) return 0;
    u32 v = 0;
    for (int k = 0; k < 4; k++) {
        unsigned char c = o->s[o->i + k];
        v <<= 4;
        if (c >= '0' && c <= '9') v |= (u32)(c - '0');
        else if (c >= 'a' && c <= 'f') v |= (u32)(c - 'a' + 10);
        else if (c >= 'A' && c <= 'F') v |= (u32)(c - 'A' + 10);
        else return 0;
    }
    o->i += 4;
    *deger = v;
    return 1;
}

static void utf8_ekle(unsigned char *t, uzunluk *u, u32 cp) {
    if (cp < 0x80) t[(*u)++] = (unsigned char)cp;
    else if (cp < 0x800) {
        t[(*u)++] = (unsigned char)(0xC0 | (cp >> 6));
        t[(*u)++] = (unsigned char)(0x80 | (cp & 63));
    } else if (cp < 0x10000) {
        t[(*u)++] = (unsigned char)(0xE0 | (cp >> 12));
        t[(*u)++] = (unsigned char)(0x80 | ((cp >> 6) & 63));
        t[(*u)++] = (unsigned char)(0x80 | (cp & 63));
    } else {
        t[(*u)++] = (unsigned char)(0xF0 | (cp >> 18));
        t[(*u)++] = (unsigned char)(0x80 | ((cp >> 12) & 63));
        t[(*u)++] = (unsigned char)(0x80 | ((cp >> 6) & 63));
        t[(*u)++] = (unsigned char)(0x80 | (cp & 63));
    }
}

/*
 * Dize okur ve kaçışları çözer. Eşlenmemiş vekil (\ud800 tek başına) başvuruda rfc8785
 * tarafından reddedilir: INVALID_JSON. *kacisli: dizede " \ veya U+0000–U+001F var mı
 * (başvurudaki _ESCAPE düzenlisinin çağırdığı _replace bir Python çerçevesi daha açar).
 * Çözülmüş dize kaynağından uzun olamaz: bölgenin boş ucuna yazılır, sonra yalnız
 * kullanılan kadarı ayrılır.
 */
static int dize_oku(okur *o, const unsigned char **cikan, uzunluk *uz, int *kacisli) {
    o->i++; /* açılış tırnağı */
    if (o->n - o->i + 1 > BOLGE_BAYT - bolge_dolu) { o->hata = INTERNAL_ERROR; return 0; }
    unsigned char *t = bolge + bolge_dolu;
    uzunluk u = 0;
    *kacisli = 0;
    for (;;) {
        if (o->i >= o->n) goto bozuk;
        unsigned char c = o->s[o->i];
        if (c == '"') { o->i++; break; }
        if (c < 0x20) goto bozuk; /* katı kip: kaçışsız denetim karakteri yok */
        if (c != '\\') { t[u++] = c; o->i++; continue; }
        o->i++;
        if (o->i >= o->n) goto bozuk;
        c = o->s[o->i++];
        u32 cp;
        switch (c) {
        case '"': cp = '"'; break;
        case '\\': cp = '\\'; break;
        case '/': cp = '/'; break;
        case 'b': cp = 8; break;
        case 'f': cp = 12; break;
        case 'n': cp = 10; break;
        case 'r': cp = 13; break;
        case 't': cp = 9; break;
        case 'u':
            if (!hex4(o, &cp)) goto bozuk;
            if (cp >= 0xD800 && cp <= 0xDBFF) {
                if (o->i + 1 < o->n && o->s[o->i] == '\\' && o->s[o->i + 1] == 'u') {
                    u32 dusuk;
                    o->i += 2;
                    if (!hex4(o, &dusuk)) goto bozuk;
                    if (dusuk >= 0xDC00 && dusuk <= 0xDFFF) {
                        cp = 0x10000 + ((cp - 0xD800) << 10) + (dusuk - 0xDC00);
                        break;
                    }
                }
                goto bozuk; /* eşlenmemiş yüksek vekil */
            }
            if (cp >= 0xDC00 && cp <= 0xDFFF) goto bozuk; /* eşlenmemiş düşük vekil */
            break;
        default:
            goto bozuk;
        }
        utf8_ekle(t, &u, cp);
    }
    for (uzunluk k = 0; k < u; k++)
        if (t[k] < 0x20 || t[k] == '"' || t[k] == '\\') *kacisli = 1;
    bolge_dolu += hizala(u + 1);
    *cikan = t;
    *uz = u;
    return 1;
bozuk:
    o->hata = INVALID_JSON;
    return 0;
}

/*
 * 0.<rakamlar> x 10^us biçimindeki iki pozitif sayıyı karşılaştırır (rakamların ilki sıfır değil;
 * eksik rakam sıfır sayılır).
 */
static int ondalik_karsilastir(const unsigned char *a, uzunluk an, isaretli aus,
                               const char *b, uzunluk bn, isaretli bus) {
    if (aus != bus) return aus < bus ? -1 : 1;
    uzunluk n = an > bn ? an : bn;
    for (uzunluk i = 0; i < n; i++) {
        unsigned char x = i < an ? a[i] : '0', y = i < bn ? (unsigned char)b[i] : '0';
        if (x != y) return x < y ? -1 : 1;
    }
    return 0;
}

/*
 * Sayı belirteci. JSON dilbilgisi; tamsayıda |n| <= 2^53-1 (rfc8785), kesirli/üslü sayıda
 * ikili64'e yuvarlanınca sonlu olmalı (Python float() inf verirse rfc8785 reddeder). Kayan
 * nokta hesaplanmaz: değer, sinirlar.h'deki iki eşikle ondalık basamak basamak karşılaştırılır.
 * *negatif_kayan: yuvarlanınca sıfır olmayan negatif kayan sayı mı (başvuruda bir çerçeve fazla).
 */
static int sayi_oku(okur *o, int *kayan, int *negatif_kayan) {
    uzunluk tam_bas, tam_son, kesir_bas = 0, kesir_son = 0;
    int eksi = 0;
    if (o->i < o->n && o->s[o->i] == '-') { o->i++; eksi = 1; }
    tam_bas = o->i;
    if (o->i >= o->n) goto bozuk;
    if (o->s[o->i] == '0') o->i++;
    else if (o->s[o->i] >= '1' && o->s[o->i] <= '9') {
        while (o->i < o->n && o->s[o->i] >= '0' && o->s[o->i] <= '9') o->i++;
    } else goto bozuk;
    tam_son = o->i;
    *kayan = 0;
    *negatif_kayan = 0;
    if (o->i + 1 < o->n && o->s[o->i] == '.' && o->s[o->i + 1] >= '0' && o->s[o->i + 1] <= '9') {
        kesir_bas = ++o->i;
        while (o->i < o->n && o->s[o->i] >= '0' && o->s[o->i] <= '9') o->i++;
        kesir_son = o->i;
        *kayan = 1;
    }
    isaretli us = 0;
    if (o->i < o->n && (o->s[o->i] == 'e' || o->s[o->i] == 'E')) {
        uzunluk geri = o->i, k;
        int us_eksi = 0;
        o->i++;
        if (o->i < o->n && (o->s[o->i] == '+' || o->s[o->i] == '-')) us_eksi = o->s[o->i++] == '-';
        k = o->i;
        while (o->i < o->n && o->s[o->i] >= '0' && o->s[o->i] <= '9') {
            if (us < 100000000) us = us * 10 + (o->s[o->i] - '0');
            o->i++;
        }
        if (o->i == k) o->i = geri; /* üs eksik: sayı burada biter, kalan fazladan veridir */
        else {
            *kayan = 1;
            if (us_eksi) us = -us;
        }
    }
    if (!*kayan) {
        if (tam_son - tam_bas > 16) goto bozuk;
        u64 v = 0;
        for (uzunluk k = tam_bas; k < tam_son; k++) v = v * 10 + (u64)(o->s[k] - '0');
        if (v > 9007199254740991ULL) goto bozuk;
        return 1;
    }
    /* Anlamlı rakamlar: tam + kesir, baştaki sıfırlar atılmış. Değer = 0.<rakamlar> x 10^E. */
    uzunluk tam_n = tam_son - tam_bas, kesir_n = kesir_son - kesir_bas;
    unsigned char *r = ayir(tam_n + kesir_n + 1);
    if (!r) { o->hata = INTERNAL_ERROR; return 0; }
    uzunluk rn = 0, sifir = 0;
    int basladi = 0;
    for (uzunluk k = 0; k < tam_n + kesir_n; k++) {
        unsigned char c = k < tam_n ? o->s[tam_bas + k] : o->s[kesir_bas + k - tam_n];
        if (!basladi && c == '0') { sifir++; continue; }
        basladi = 1;
        r[rn++] = c;
    }
    if (rn == 0) return 1; /* sıfır (ya da -0.0): sonlu, sıfır */
    isaretli E = (isaretli)(tam_n + kesir_n - sifir) + us - (isaretli)kesir_n;
    if (ondalik_karsilastir(r, rn, E, TASMA_RAKAM, sizeof TASMA_RAKAM - 1, TASMA_US) >= 0) goto bozuk;
    if (eksi && ondalik_karsilastir(r, rn, E, SIFIR_RAKAM, sizeof SIFIR_RAKAM - 1, SIFIR_US) > 0)
        *negatif_kayan = 1;
    return 1;
bozuk:
    o->hata = INVALID_JSON;
    return 0;
}

static int sabit(okur *o, const char *k) {
    uzunluk n = uzun(k);
    if (o->i + n > o->n || !esit(o->s + o->i, k, n)) return 0;
    o->i += n;
    return 1;
}

static void ekle(dugum *d, dugum *c) {
    if (d->son) d->son->sonraki = c;
    else d->ilk = c;
    d->son = c;
    d->adet++;
}

/*
 * Başvurudaki rfc8785.dumps'ın Python yığınında ulaştığı en derin göreli çerçeve 997'yi
 * aşarsa RecursionError -> INVALID_JSON. Değerin bedeli (d = derinlik, kök 1):
 *   null/bool/tamsayı: d; dize: d+1 (+1 kaçışlıysa); kayan: d+1 (+1 sıfır olmayan negatifse);
 *   boş dizi/nesne: d; dolu dizi: öğelerin en büyüğü;
 *   dolu nesne: her anahtar için d+1 (+1 kaçışlıysa) ve değerlerin en büyüğü.
 * Model tests/test_f7.py'de başvuru paketiyle karşılaştırılır.
 */
#define BEDEL_SINIRI 997

/*
 * Başvuru ilk dolu nesnede anahtarları "utf-16be" ile kodlar; bu kodek o an içe aktarılır ve
 * içe aktarma bulunduğu derinliğin 12 çerçeve altına iner. Kök dolu bir nesneyse bu derinlik 1'dir
 * ve etkisizdir; kök bir diziyse ilk dolu nesnenin derinliği önemlidir. Belge sırası ile
 * başvurunun yazım sırası bu ilk nesne için aynıdır. (Python 3.12.3'te ölçüldü; ortam bağımlıdır.)
 */
#define ITHAL_BEDELI 12
static int ilk_nesne; /* ilk dolu nesnenin derinliği; yoksa 0 */

static dugum *deger_oku(okur *o, int d, int *bedel) {
    if (d > BEDEL_SINIRI) { o->hata = INVALID_JSON; return 0; }
    bosluk(o);
    if (o->i >= o->n) { o->hata = INVALID_JSON; return 0; }
    dugum *v = ayir(sizeof *v);
    if (!v) { o->hata = INTERNAL_ERROR; return 0; }
    unsigned char c = o->s[o->i];
    *bedel = d;
    if (c == '"') {
        int kacisli;
        v->tur = T_DIZE;
        if (!dize_oku(o, &v->dize, &v->dize_uz, &kacisli)) return 0;
        *bedel = d + 1 + kacisli;
    } else if (c == '{') {
        v->tur = T_NESNE;
        o->i++;
        bosluk(o);
        if (o->i < o->n && o->s[o->i] == '}') { o->i++; return v; }
        for (;;) {
            bosluk(o);
            if (o->i >= o->n || o->s[o->i] != '"') { o->hata = INVALID_JSON; return 0; }
            const unsigned char *k;
            uzunluk ku;
            int kacisli, cb;
            if (!dize_oku(o, &k, &ku, &kacisli)) return 0;
            if (!ilk_nesne) ilk_nesne = d;
            if (d + 1 + kacisli > *bedel) *bedel = d + 1 + kacisli;
            bosluk(o);
            if (o->i >= o->n || o->s[o->i] != ':') { o->hata = INVALID_JSON; return 0; }
            o->i++;
            dugum *x = deger_oku(o, d + 1, &cb);
            if (!x) return 0;
            if (cb > *bedel) *bedel = cb;
            x->anahtar = k;
            x->anahtar_uz = ku;
            ekle(v, x);
            bosluk(o);
            if (o->i < o->n && o->s[o->i] == ',') { o->i++; continue; }
            if (o->i < o->n && o->s[o->i] == '}') { o->i++; break; }
            o->hata = INVALID_JSON;
            return 0;
        }
        /* Yinelenen anahtar (çözülmüş biçimiyle): başvuruda ValueError -> INVALID_JSON. */
        for (dugum *a = v->ilk; a; a = a->sonraki)
            for (dugum *b = a->sonraki; b; b = b->sonraki)
                if (a->anahtar_uz == b->anahtar_uz && esit(a->anahtar, b->anahtar, a->anahtar_uz)) {
                    o->hata = INVALID_JSON;
                    return 0;
                }
    } else if (c == '[') {
        v->tur = T_DIZI;
        o->i++;
        bosluk(o);
        if (o->i < o->n && o->s[o->i] == ']') { o->i++; return v; }
        for (;;) {
            int cb;
            dugum *x = deger_oku(o, d + 1, &cb);
            if (!x) return 0;
            if (cb > *bedel) *bedel = cb;
            ekle(v, x);
            bosluk(o);
            if (o->i < o->n && o->s[o->i] == ',') { o->i++; continue; }
            if (o->i < o->n && o->s[o->i] == ']') { o->i++; break; }
            o->hata = INVALID_JSON;
            return 0;
        }
    } else if (c == '-' || (c >= '0' && c <= '9')) {
        int kayan, negatif;
        v->tur = T_SAYI;
        if (!sayi_oku(o, &kayan, &negatif)) return 0;
        if (kayan) *bedel = d + 1 + negatif;
    } else if (sabit(o, "true") || sabit(o, "false")) {
        v->tur = T_BOOL;
    } else if (sabit(o, "null")) {
        v->tur = T_NULL;
    } else {
        o->hata = INVALID_JSON; /* NaN, Infinity ve diğer her şey */
        return 0;
    }
    return v;
}

/* ---------- şema (input.schema.json, Python re.search anlamıyla) ---------- */

/* '$' metnin sonunda ya da sondaki tek LF'den önce tutar: desenin bakacağı gövde uzunluğu. */
static uzunluk govde(const dugum *d) {
    if (d->dize_uz > 0 && d->dize[d->dize_uz - 1] == '\n') return d->dize_uz - 1;
    return d->dize_uz;
}

static int rakam(unsigned char c) { return c >= '0' && c <= '9'; }

static int desen_para(const dugum *d) { /* ^[A-Z]{3}$ */
    if (d->tur != T_DIZE || govde(d) != 3) return 0;
    for (int k = 0; k < 3; k++)
        if (d->dize[k] < 'A' || d->dize[k] > 'Z') return 0;
    return 1;
}

static int desen_tarih(const dugum *d) { /* ^[0-9]{4}-[0-9]{2}-[0-9]{2}$ */
    if (d->tur != T_DIZE || govde(d) != 10) return 0;
    for (int k = 0; k < 10; k++) {
        if (k == 4 || k == 7) {
            if (d->dize[k] != '-') return 0;
        } else if (!rakam(d->dize[k])) return 0;
    }
    return 1;
}

static int desen_tutar(const dugum *d) { /* ^-?[0-9]{1,24}(\.[0-9]{1,8})?$ */
    if (d->tur != T_DIZE) return 0;
    uzunluk n = govde(d), i = 0, b, k;
    const unsigned char *s = d->dize;
    if (i < n && s[i] == '-') i++;
    b = i;
    while (i < n && rakam(s[i])) i++;
    if (i - b < 1 || i - b > 24) return 0;
    if (i < n) {
        if (s[i] != '.') return 0;
        k = ++i;
        while (i < n && rakam(s[i])) i++;
        if (i - k < 1 || i - k > 8) return 0;
    }
    return i == n;
}

static const dugum *alan(const dugum *d, const char *ad) {
    uzunluk n = uzun(ad);
    for (const dugum *x = d->ilk; x; x = x->sonraki)
        if (x->anahtar_uz == n && esit(x->anahtar, ad, n)) return x;
    return 0;
}

static int yalniz(const dugum *d, const char *a, const char *b) {
    uzunluk an = uzun(a), bn = uzun(b);
    for (const dugum *x = d->ilk; x; x = x->sonraki)
        if (!((x->anahtar_uz == an && esit(x->anahtar, a, an)) || (x->anahtar_uz == bn && esit(x->anahtar, b, bn))))
            return 0;
    return 1;
}

static int sema_gecerli(const dugum *kok) {
    if (kok->tur != T_NESNE || !yalniz(kok, "sales_rows", "currency")) return 0;
    const dugum *satirlar = alan(kok, "sales_rows"), *para = alan(kok, "currency");
    if (!satirlar || !para || satirlar->tur != T_DIZI || !desen_para(para)) return 0;
    for (const dugum *s = satirlar->ilk; s; s = s->sonraki) {
        if (s->tur != T_NESNE || !yalniz(s, "date", "amount")) return 0;
        const dugum *tarih = alan(s, "date"), *tutar = alan(s, "amount");
        if (!tarih || !tutar || !desen_tarih(tarih) || !desen_tutar(tutar)) return 0;
    }
    return 1;
}

/* ---------- işlev ---------- */

/* date.fromisoformat(gün).isoformat() == gün: tam 10 karakter, yıl 1–9999, geçerli ay ve gün. */
static int gun_gecerli(const dugum *d) {
    if (d->dize_uz != 10) return 0;
    const unsigned char *s = d->dize;
    int y = (s[0] - '0') * 1000 + (s[1] - '0') * 100 + (s[2] - '0') * 10 + (s[3] - '0');
    int a = (s[5] - '0') * 10 + (s[6] - '0');
    int g = (s[8] - '0') * 10 + (s[9] - '0');
    static const int ay_gun[] = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
    if (y < 1 || a < 1 || a > 12 || g < 1) return 0;
    int son = ay_gun[a - 1];
    if (a == 2 && ((y % 4 == 0 && y % 100 != 0) || y % 400 == 0)) son = 29;
    return g <= son;
}

/*
 * Kesin ondalık: 10^-8 birimde büyüklük, 10^9 tabanlı 6 hane (54 basamak). Yalnız toplama,
 * çıkarma ve karşılaştırma. Artı ve eksi tutarlar ayrı biriktirilir. Bir tutar en çok 32
 * basamaktır; 65536 baytlık girdideki satır sayısıyla toplam 54 basamağı aşamaz.
 */
#define HANE 6
#define TABAN 1000000000u

typedef struct { u32 h[HANE]; } buyukluk; /* h[0] en düşük hane */

static void bb_topla(buyukluk *a, const buyukluk *b) {
    u32 elde = 0;
    for (int k = 0; k < HANE; k++) {
        u32 t = a->h[k] + b->h[k] + elde;
        elde = t >= TABAN;
        a->h[k] = elde ? t - TABAN : t;
    }
}

static int bb_karsilastir(const buyukluk *a, const buyukluk *b) {
    for (int k = HANE - 1; k >= 0; k--)
        if (a->h[k] != b->h[k]) return a->h[k] < b->h[k] ? -1 : 1;
    return 0;
}

static void bb_cikar(buyukluk *a, const buyukluk *b) { /* a >= b */
    u32 odunc = 0;
    for (int k = 0; k < HANE; k++) {
        u32 c = b->h[k] + odunc;
        odunc = a->h[k] < c;
        a->h[k] = odunc ? a->h[k] + TABAN - c : a->h[k] - c;
    }
}

/* Basamak dizisinden (en anlamlı önce, 10^-8 birim) büyüklük. */
static void bb_rakamlardan(buyukluk *a, const unsigned char *r, uzunluk n) {
    memset(a, 0, sizeof *a);
    uzunluk k = 0;
    for (int h = 0; h < HANE && k < n; h++) {
        u32 v = 0, kat = 1;
        for (int j = 0; j < 9 && k < n; j++, k++) {
            v += (u32)(r[n - 1 - k] - '0') * kat;
            kat *= 10;
        }
        a->h[h] = v;
    }
}

typedef struct {
    unsigned char ay[7];
    buyukluk arti, eksi;
    int basamak; /* en çok kesir basamağı */
} ay_toplami;

/* Tutarı 10^-8 birime çevirip biriktirir; Decimal(tutar) ile aynı değer ve üs. Sondaki LF yok sayılır. */
static void tutar_ekle(ay_toplami *t, const dugum *d) {
    uzunluk n = govde(d), i = 0;
    const unsigned char *s = d->dize;
    int eksi = 0, k = 0;
    unsigned char r[24 + 8];
    uzunluk rn = 0;
    if (s[0] == '-') { eksi = 1; i = 1; }
    while (i < n && s[i] != '.') r[rn++] = s[i++];
    if (i < n) {
        i++;
        while (i < n) { r[rn++] = s[i++]; k++; }
    }
    for (int z = k; z < 8; z++) r[rn++] = '0';
    buyukluk b;
    bb_rakamlardan(&b, r, rn);
    bb_topla(eksi ? &t->eksi : &t->arti, &b);
    if (k > t->basamak) t->basamak = k;
}

static int toplam_yaz(ay_toplami *t) {
    int isaret = bb_karsilastir(&t->arti, &t->eksi);
    buyukluk m = isaret >= 0 ? t->arti : t->eksi;
    bb_cikar(&m, isaret >= 0 ? &t->eksi : &t->arti);
    /* En anlamlı önce 54 basamak. */
    unsigned char r[HANE * 9];
    for (int h = 0; h < HANE; h++) {
        u32 v = m.h[h];
        for (int j = 0; j < 9; j++) {
            r[HANE * 9 - 1 - (h * 9 + j)] = (unsigned char)('0' + v % 10u);
            v /= 10u;
        }
    }
    /* Son (8 - basamak) basamak sıfırdır: hiçbir satır daha ince değil. */
    int bitis = HANE * 9 - (8 - t->basamak), nokta = HANE * 9 - 8;
    int bas = 0;
    while (bas < nokta - 1 && r[bas] == '0') bas++;
    char cikan[HANE * 9 + 2];
    int u = 0;
    if (isaret < 0) cikan[u++] = '-'; /* sıfır toplam eksi değildir; Decimal da "-0" vermez */
    for (int k = bas; k < bitis; k++) {
        if (k == nokta) cikan[u++] = '.';
        cikan[u++] = (char)r[k];
    }
    return yaz_dize((const unsigned char *)cikan, (uzunluk)u);
}

static int islev(const dugum *kok) {
    const dugum *satirlar = alan(kok, "sales_rows"), *para = alan(kok, "currency");
    ay_toplami *aylar = ayir((satirlar->adet ? satirlar->adet : 1) * sizeof *aylar);
    if (!aylar) return INTERNAL_ERROR;
    uzunluk ay_adet = 0;
    for (const dugum *s = satirlar->ilk; s; s = s->sonraki) {
        const dugum *tarih = alan(s, "date"), *tutar = alan(s, "amount");
        if (!gun_gecerli(tarih)) return INVALID_INPUT;
        uzunluk a = 0;
        while (a < ay_adet && !esit(aylar[a].ay, tarih->dize, 7)) a++;
        if (a == ay_adet) {
            memcpy(aylar[a].ay, tarih->dize, 7);
            ay_adet++;
        }
        tutar_ekle(&aylar[a], tutar);
    }
    /* Ay sırası (sorted(totals)): eklemeli sıralama, belirlenimli. */
    for (uzunluk i = 1; i < ay_adet; i++) {
        ay_toplami x = aylar[i];
        uzunluk j = i;
        while (j > 0 && karsilastir(aylar[j - 1].ay, x.ay, 7) > 0) {
            aylar[j] = aylar[j - 1];
            j--;
        }
        aylar[j] = x;
    }
    if (yazs("{\"ok\":true,\"result\":{\"monthly_totals\":[")) return INTERNAL_ERROR;
    for (uzunluk a = 0; a < ay_adet; a++) {
        if ((a && yazs(",")) || yazs("{\"currency\":") || yaz_dize(para->dize, para->dize_uz) ||
            yazs(",\"month\":") || yaz_dize(aylar[a].ay, 7) || yazs(",\"total\":") ||
            toplam_yaz(&aylar[a]) || yazs("}"))
            return INTERNAL_ERROR;
    }
    if (yazs("]}}")) return INTERNAL_ERROR;
    return HATA_YOK;
}

static unsigned char girdi[GIRDI_SINIRI + 1];

int kok_main(void) {
    uzunluk n = 0;
    while (n < sizeof girdi) {
        isaretli r = sistem3(SYS_READ, 0, (isaretli)(girdi + n), (isaretli)(sizeof girdi - n));
        if (r == -EINTR) continue;
        if (r < 0) return bitir(INTERNAL_ERROR);
        if (r == 0) break;
        n += (uzunluk)r;
    }
    if (n > GIRDI_SINIRI) return bitir(INPUT_TOO_LARGE);
    if (!utf8_gecerli(girdi, n)) return bitir(INVALID_JSON);
    if (n >= 3 && girdi[0] == 0xEF && girdi[1] == 0xBB && girdi[2] == 0xBF) return bitir(INVALID_JSON);
    okur o = {girdi, n, 0, HATA_YOK};
    int bedel;
    dugum *kok = deger_oku(&o, 1, &bedel);
    if (!kok) return bitir(o.hata ? o.hata : INVALID_JSON);
    bosluk(&o);
    if (o.i != o.n) return bitir(INVALID_JSON);
    if (ilk_nesne && ilk_nesne + ITHAL_BEDELI > bedel) bedel = ilk_nesne + ITHAL_BEDELI;
    if (bedel > BEDEL_SINIRI) return bitir(INVALID_JSON);
    if (!sema_gecerli(kok)) return bitir(INVALID_INPUT);
    return bitir(islev(kok));
}
