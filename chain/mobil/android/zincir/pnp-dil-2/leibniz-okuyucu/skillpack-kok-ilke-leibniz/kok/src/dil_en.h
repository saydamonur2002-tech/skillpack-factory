/* DIL MIMARISI (Ingilizce): sozcuk listesi degil, DILBILGISI. Cumlenin yapisini okur, bir ifade agaci kurar,
   agacin her dugumunu kok beceriye (uret -> dogrula -> kapi) hesaplatir. Model yok; yalnizca islemci.
   Anahtar sozcuk / engel listesi YOK: cumle dilbilgisine tam uyuyorsa okunur, uymuyorsa okunmaz.

   S     := [please] ( SORU | EMIR ) [please] [? . !]
   SORU  := (what is | what's | what are | compute | calculate | find | tell me | give me) E
          | is F (prime | a prime [number])
          | how many times does F go into F
   EMIR  := ( OLUMSUZ | KOMUT ) ZINCIR*
   KOMUT := divide F by F | divide F not by F but by F | multiply F (by|and|with) F | add F (to|and) F
          | subtract F from F | (factor|factorize|factorise) F | halve F | double F
   OLUMSUZ := (do not | don't) KOMUT , [but] (multiply|add|divide) [them] [instead]
   ZINCIR := [,] (then | and then | and) ADIM
   ADIM  := multiply [it|the result|the quotient|the remainder] by F | divide [it|the result] by F
          | add F [to it|to the result] | subtract F [from it|from the result] | halve it | double it
   E     := F { (plus|minus) F }  |  F { (times|multiplied by) F }  |  F divided by F
   F     := SAYI | ( E ) | half of F | twice F | double F | the AD of F [and F | divided by F]
   AD    := sum | product | difference | quotient | remainder | gcd | greatest common divisor|factor | gcf
          | lcm | least|lowest common multiple | prime factors | prime factorization
          | largest prime factor | smallest prime factor | half | double                                  */
#ifndef DIL_EN_H
#define DIL_EN_H
#include <stdio.h>
#include <string.h>
#include "kok_beceri.h"

enum { V_INT, V_PAIR, V_LIST, V_BOOL };
enum { H_YOK = 0, H_ANLASILMADI, H_BELIRSIZ, H_KAPSAM, H_ANTINOMI };
static const char *H_AD[] = {"", "not-understood", "ambiguous", "out-of-scope", "antinomy"};
typedef struct { int tur, hata, onek; uint64_t a, b; uint32_t n, f[32]; char bicim[600]; const char *neden; } Deger;

enum { T_SOZ, T_SAYI, T_BUYUK, T_IM, T_SON };
typedef struct { int tur; char s[24]; uint64_t v; } Tok;
static Tok TK[96]; static int TN, TP;

static int tokla(const char *g) {
    TN = 0; TP = 0;
    for (const unsigned char *p = (const unsigned char *)g; *p && *p != '\n' && *p != '\r'; ) {
        if (TN >= 94) return 0;
        Tok t = {0};
        if (*p == ' ' || *p == '\t') { p++; continue; }
        if (*p >= '0' && *p <= '9') {
            t.tur = T_SAYI;
            while (*p >= '0' && *p <= '9') { uint64_t r = *p - '0'; if (t.v > (UINT64_MAX - r) / 10) t.tur = T_BUYUK; else t.v = t.v * 10 + r; p++; }
            if ((*p >= 'a' && *p <= 'z') || (*p >= 'A' && *p <= 'Z')) return 0;
            if ((*p == '.' || *p == ',') && p[1] >= '0' && p[1] <= '9') return 0;          /* 1.5 ya da 1,250: okunmaz */
        } else if ((*p >= 'a' && *p <= 'z') || (*p >= 'A' && *p <= 'Z')) {
            int n = 0; t.tur = T_SOZ;
            while ((*p >= 'a' && *p <= 'z') || (*p >= 'A' && *p <= 'Z') || *p == '\'') { if (n < 22) t.s[n++] = *p == '\'' ? '\'' : (char)(*p | 0x20); p++; }
            t.s[n] = 0;
        } else if (*p == ',' || *p == '?' || *p == '.' || *p == '!' || *p == '(' || *p == ')') { t.tur = T_IM; t.s[0] = (char)*p; p++; }
        else return 0;                                                                     /* bilinmeyen isaret (eksi dahil) */
        TK[TN++] = t;
    }
    TK[TN].tur = T_SON; return 1;
}
static int soz(const char *s) { if (TK[TP].tur == T_SOZ && !strcmp(TK[TP].s, s)) { TP++; return 1; } return 0; }
static int im(char c) { if (TK[TP].tur == T_IM && TK[TP].s[0] == c) { TP++; return 1; } return 0; }
static int sozler(const char *ifade) {                       /* cok sozcuklu ifade: hepsi tutarsa ilerler */
    int bas = TP; char k[80]; strncpy(k, ifade, 79); k[79] = 0;
    for (char *s = strtok(k, " "); s; s = strtok(0, " ")) if (!soz(s)) { TP = bas; return 0; }
    return 1;
}

static Deger hata(int h, const char *neden) { Deger d = {0}; d.hata = h; d.neden = neden; return d; }
static Deger tam(uint64_t v, const char *bicim) { Deger d = {0}; d.tur = V_INT; d.a = v; snprintf(d.bicim, sizeof d.bicim, "%s", bicim); return d; }
/* bir degeri tam sayiya indir: bolme sonucu yalnizca kalansizsa tam sayidir */
static int tam_al(const Deger *d, uint64_t *v, Deger *h) {
    if (d->hata) { *h = *d; return 0; }
    if (d->tur == V_INT) { *v = d->a; return 1; }
    if (d->tur == V_PAIR && d->b == 0) { *v = d->a; return 1; }
    *h = hata(H_KAPSAM, d->tur == V_PAIR ? "division is not exact; say quotient or remainder" : "not a single number"); return 0;
}

/* ---- ISLER: her biri uretir, bagimsiz dogrular, kapidan gecirir ---- */
typedef enum { I_ADD, I_SUB, I_MUL, I_DIV, I_QUOT, I_REM, I_GCD, I_LCM, I_FAC, I_LPF, I_SPF, I_HALF, I_DBL, I_PRIME } Is;
static const char *IS_AD[] = {"add", "sub", "mul", "div", "quot", "rem", "gcd", "lcm", "factors", "largest_pf", "smallest_pf", "half", "double", "is_prime"};

static Deger uygula(Is is, const Deger *x, const Deger *y) {
    Deger h, s = {0}; uint64_t a = 0, b = 0; int iki = y != 0;
    if (x->hata) return *x;
    if (iki && y->hata) return *y;
    if (is == I_QUOT || is == I_REM) {
        if (!iki) {                                           /* onceki bolmenin bolumu / kalani */
            if (x->tur != V_PAIR) return hata(H_ANLASILMADI, "no division before");
            s = tam(is == I_QUOT ? x->a : x->b, ""); snprintf(s.bicim, sizeof s.bicim, "%s(%.560s)", IS_AD[is], x->bicim); return s;
        }
        Deger d = uygula(I_DIV, x, y); if (d.hata) return d;
        s = tam(is == I_QUOT ? d.a : d.b, ""); snprintf(s.bicim, sizeof s.bicim, "%s(%.560s)", IS_AD[is], d.bicim); return s;
    }
    if (!tam_al(x, &a, &h)) return h;
    if (iki && !tam_al(y, &b, &h)) return h;
    if (iki) snprintf(s.bicim, sizeof s.bicim, "%s(%.280s,%.280s)", IS_AD[is], x->bicim, y->bicim);
    else snprintf(s.bicim, sizeof s.bicim, "%s(%.560s)", IS_AD[is], x->bicim);
    s.tur = V_INT;
    switch (is) {
    case I_DBL: b = a; /* fallthrough */
    case I_ADD: s.a = a + b; if (s.a < a) return hata(H_KAPSAM, "too large");
        if (s.a - b != a) return hata(H_ANTINOMI, 0); break;
    case I_SUB: if (a < b) return hata(H_KAPSAM, "negative result"); s.a = a - b;
        if (s.a + b != a) return hata(H_ANTINOMI, 0); break;
    case I_MUL: { u128 top = 0, k = a;                         /* uret: kaydir-topla */
        for (uint64_t m = b; m; m >>= 1) { if (m & 1) top += k; k <<= 1; }
        if (top >> 64) return hata(H_KAPSAM, "too large");
        if ((u128)a * b != top) return hata(H_ANTINOMI, 0);   /* dogrula: islemcinin carpmasi */
        s.a = (uint64_t)top; break; }
    case I_DIV: if (b == 0) return hata(H_KAPSAM, "division by zero");
        bolme_uret(a, b, &s.a, &s.b); if (!bolme_dogrula(a, b, s.a, s.b)) return hata(H_ANTINOMI, 0);
        s.tur = V_PAIR; break;
    case I_HALF: if (a & 1) return hata(H_KAPSAM, "half is not an integer"); s.a = a >> 1;
        if (s.a + s.a != a) return hata(H_ANTINOMI, 0); break;
    case I_GCD: case I_LCM: { uint64_t g; int64_t p, q;
        if ((a >> 32) || (b >> 32)) return hata(H_KAPSAM, "too large");
        if (is == I_GCD ? (a == 0 && b == 0) : (a == 0 || b == 0)) return hata(H_KAPSAM, "undefined for zero");
        ebob_uret(a, b, &g, &p, &q); if (!ebob_dogrula(a, b, g, p, q)) return hata(H_ANTINOMI, 0);
        if (is == I_GCD) { s.a = g; break; }
        s.a = (a / g) * b;                                    /* dogrula: ikisinin kati ve katsayilar aralarinda asal */
        uint64_t g2; ebob_uret(s.a / a, s.a / b, &g2, &p, &q);
        if (s.a % a || s.a % b || !ebob_dogrula(s.a / a, s.a / b, g2, p, q) || g2 != 1) return hata(H_ANTINOMI, 0);
        break; }
    case I_FAC: case I_LPF: case I_SPF: {
        if (a < 2) return hata(H_KAPSAM, "no prime factors below 2");
        if (a >> 32) return hata(H_KAPSAM, "too large");
        s.n = carpan_uret((uint32_t)a, s.f); if (!carpan_dogrula((uint32_t)a, s.f, s.n)) return hata(H_ANTINOMI, 0);
        if (is == I_FAC) s.tur = V_LIST; else s.a = is == I_LPF ? s.f[s.n - 1] : s.f[0];
        break; }
    case I_PRIME: { uint32_t c[32]; if (a >> 32) return hata(H_KAPSAM, "too large");
        int uretilen = a >= 2 && carpan_uret((uint32_t)a, c) == 1;      /* uret: deneme bolmesi */
        if (uretilen != asal_mi((uint32_t)a)) return hata(H_ANTINOMI, 0); /* dogrula: Miller-Rabin */
        s.tur = V_BOOL; s.a = (uint64_t)uretilen; break; }
    default: return hata(H_ANLASILMADI, 0);
    }
    return s;
}

/* ---- DILBILGISI ---- */
static Deger E(void);
static Deger F(void) {
    Deger d;
    if (TK[TP].tur == T_BUYUK) { TP++; return hata(H_KAPSAM, "number too large"); }
    if (TK[TP].tur == T_SAYI) { char b[32]; snprintf(b, sizeof b, "%llu", (unsigned long long)TK[TP].v); d = tam(TK[TP].v, b); TP++; return d; }
    if (im('(')) { d = E(); if (d.hata) return d; if (!im(')')) return hata(H_ANLASILMADI, 0); d.onek = 0; return d; }
    if (sozler("half of")) { Deger x = F(); d = uygula(I_HALF, &x, 0); d.onek = 1; return d; }
    if (soz("twice") || soz("double")) { Deger x = F(); d = uygula(I_DBL, &x, 0); d.onek = 1; return d; }
    if (soz("the")) {
        static const struct { const char *ad; Is is; int iki; } AD[] = {
            {"sum", I_ADD, 1}, {"product", I_MUL, 1}, {"difference", I_SUB, 1}, {"quotient", I_QUOT, 1}, {"remainder", I_REM, 1},
            {"greatest common divisor", I_GCD, 1}, {"greatest common factor", I_GCD, 1}, {"gcd", I_GCD, 1}, {"gcf", I_GCD, 1},
            {"least common multiple", I_LCM, 1}, {"lowest common multiple", I_LCM, 1}, {"lcm", I_LCM, 1},
            {"largest prime factor", I_LPF, 0}, {"smallest prime factor", I_SPF, 0}, {"prime factors", I_FAC, 0},
            {"prime factorization", I_FAC, 0}, {"half", I_HALF, 0}, {"double", I_DBL, 0}, {0, I_ADD, 0}};
        for (int k = 0; AD[k].ad; k++) {
            if (!sozler(AD[k].ad)) continue;
            if (!soz("of")) return hata(H_ANLASILMADI, 0);
            Deger x = F(); if (x.hata) return x;
            if (!AD[k].iki) { d = uygula(AD[k].is, &x, 0); d.onek = 1; return d; }
            int bolu = (AD[k].is == I_QUOT || AD[k].is == I_REM) && sozler("divided by");
            if (!bolu && !soz("and")) return hata(H_ANLASILMADI, 0);
            Deger y = F(); if (y.hata) return y;
            d = uygula(AD[k].is, &x, &y); d.onek = 1; return d;
        }
    }
    return hata(H_ANLASILMADI, 0);
}
static int ara_islec(void) {                                  /* siradaki sozcuk araya giren islec mi? 1:+- 2:x 3:bolu */
    int bas = TP, r = 0;
    if (soz("plus") || soz("minus")) r = 1; else if (soz("times") || sozler("multiplied by")) r = 2; else if (sozler("divided by")) r = 3;
    TP = bas; return r;
}
static Deger E(void) {
    Deger x = F(); if (x.hata) return x;
    int sinif = ara_islec(), adet = 0;
    if (!sinif) return x;
    if (x.onek) return hata(H_BELIRSIZ, "use parentheses");   /* "half of 10 plus 2": hangisi once? */
    for (;;) {
        int s = ara_islec(); if (!s) break;
        if (s != sinif || (s == 3 && adet)) return hata(H_BELIRSIZ, "mixed operators; use parentheses");
        Is is = I_ADD;
        if (soz("plus")) is = I_ADD; else if (soz("minus")) is = I_SUB; else if (soz("times") || sozler("multiplied by")) is = I_MUL; else if (sozler("divided by")) is = I_DIV;
        Deger y = F(); if (y.hata) return y;
        if (y.onek && ara_islec()) return hata(H_BELIRSIZ, "use parentheses");
        x = uygula(is, &x, &y); if (x.hata) return x;
        adet++;
    }
    x.onek = 0; return x;
}
/* KOMUT: fiil + iki oge. Olumsuz cumlede ogeler saklanir, ikinci fiil uygulanir. */
static Deger komut(Deger *a1, Deger *a2, int *ikili) {
    Deger x, y; *ikili = 1;
    if (soz("divide")) { x = F(); if (x.hata) return x;
        if (sozler("not by")) { y = F(); if (y.hata) return y; if (!sozler("but by")) return hata(H_ANLASILMADI, 0); y = F(); }
        else { if (!soz("by")) return hata(H_ANLASILMADI, 0); y = F(); }
        if (y.hata) return y; *a1 = x; *a2 = y; return uygula(I_DIV, &x, &y); }
    if (soz("multiply")) { x = F(); if (x.hata) return x; if (!(soz("by") || soz("and") || soz("with"))) return hata(H_ANLASILMADI, 0);
        y = F(); if (y.hata) return y; *a1 = x; *a2 = y; return uygula(I_MUL, &x, &y); }
    if (soz("add")) { x = F(); if (x.hata) return x; if (!(soz("to") || soz("and"))) return hata(H_ANLASILMADI, 0);
        y = F(); if (y.hata) return y; *a1 = x; *a2 = y; return uygula(I_ADD, &x, &y); }
    if (soz("subtract")) { x = F(); if (x.hata) return x; if (!soz("from")) return hata(H_ANLASILMADI, 0);
        y = F(); if (y.hata) return y; *a1 = y; *a2 = x; return uygula(I_SUB, &y, &x); }
    *ikili = 0;
    if (soz("factor") || soz("factorize") || soz("factorise")) { x = F(); return uygula(I_FAC, &x, 0); }
    if (soz("halve")) { x = F(); return uygula(I_HALF, &x, 0); }
    if (soz("double")) { x = F(); return uygula(I_DBL, &x, 0); }
    return hata(H_ANLASILMADI, 0);
}
static Deger adim(const Deger *once) {
    Deger y;
    if (soz("multiply")) {
        Deger k = *once;
        if (sozler("the remainder")) k = uygula(I_REM, once, 0); else if (sozler("the quotient")) k = uygula(I_QUOT, once, 0);
        else if (!sozler("the result")) (void)soz("it");
        if (!soz("by")) return hata(H_ANLASILMADI, 0);
        y = F(); return uygula(I_MUL, &k, &y); }
    if (soz("divide")) { if (!sozler("the result")) (void)soz("it"); if (!soz("by")) return hata(H_ANLASILMADI, 0); y = F(); return uygula(I_DIV, once, &y); }
    if (soz("add")) { y = F(); if (!sozler("to the result")) (void)sozler("to it"); return uygula(I_ADD, once, &y); }
    if (soz("subtract")) { y = F(); if (!sozler("from the result")) (void)sozler("from it"); return uygula(I_SUB, once, &y); }
    if (sozler("halve it") || sozler("halve the result")) return uygula(I_HALF, once, 0);
    if (sozler("double it") || sozler("double the result")) return uygula(I_DBL, once, 0);
    return hata(H_ANLASILMADI, 0);
}
static Deger cumle(void) {
    Deger d, a1, a2; int ikili;
    (void)soz("please");
    if (sozler("what is") || soz("what's") || sozler("what are") || soz("compute") || soz("calculate") || soz("find") || sozler("tell me") || sozler("give me")) d = E();
    else if (soz("is")) { Deger x = F(); if (x.hata) return x;
        if (!(soz("prime") || (sozler("a prime") && (soz("number") || 1)))) return hata(H_ANLASILMADI, 0);
        d = uygula(I_PRIME, &x, 0); }
    else if (sozler("how many times does")) { Deger x = F(); if (x.hata) return x; if (!sozler("go into")) return hata(H_ANLASILMADI, 0);
        Deger y = F(); d = uygula(I_QUOT, &y, &x); }
    else {
        if (sozler("do not") || soz("don't")) {
            d = komut(&a1, &a2, &ikili);
            if (d.hata == H_ANLASILMADI || !ikili) return hata(H_ANLASILMADI, 0);
            if (!im(',')) return hata(H_ANLASILMADI, 0);
            (void)soz("but");
            if (soz("multiply")) d = uygula(I_MUL, &a1, &a2); else if (soz("add")) d = uygula(I_ADD, &a1, &a2);
            else if (soz("divide")) d = uygula(I_DIV, &a1, &a2);
            else if (soz("subtract")) return hata(H_BELIRSIZ, "which from which?");
            else return hata(H_ANLASILMADI, 0);
            (void)soz("them"); (void)soz("instead");
        } else d = komut(&a1, &a2, &ikili);
        while (!d.hata) {                                     /* zincir */
            int bas = TP; (void)im(',');
            if (!(sozler("and then") || soz("then") || soz("and"))) { TP = bas; break; }
            d = adim(&d);
        }
    }
    if (d.hata) return d;
    (void)soz("please"); if (!im('?') && !im('.')) (void)im('!');
    if (TK[TP].tur != T_SON) return hata(H_ANLASILMADI, 0);   /* okunmayan sozcuk kaldi: cumle anlasilmadi */
    return d;
}
static Deger oku_en(const char *satir) { if (strlen(satir) > 300 || !tokla(satir)) return hata(H_ANLASILMADI, 0); return cumle(); }
#endif
