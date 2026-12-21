/* sor [hafiza.txt]: stdin'den satir satir Turkce sual okur.
   Sira:  sual-ara -> KAYIT (onayli bilgi) -> KURAL (uret, dogrula, kapi) -> BENZERLIK (zanni) -> bilmiyorum
   Cikti: "K kayit|kural <is> <sonuc>"  kesin      "Z <is> <sonuc>"  zanni (sual benzerlikle anlasildi)
          "B <neden>"  bilmiyorum */
#include <stdio.h>
#include <stdlib.h>
#include <inttypes.h>
#include "sual.h"

static uint64_t hafiza_yukle(const char *yol) {
    FILE *f = fopen(yol, "r"); if (!f) { fprintf(stderr, "hafiza acilamadi: %s\n", yol); exit(2); }
    char satir[1024], ham[64], is_ad[16]; uint64_t ozet = 0;
    const char *ad[3] = {"bolme", "ebob", "carpan"};
    while (fgets(satir, sizeof satir, f)) {
        for (char *p = satir; *p; p++) ozet = karistir(ozet ^ (unsigned char)*p);
        if (sscanf(satir, "soz %15s %63s", is_ad, ham) == 2) {
            for (int k = 0; k < 3; k++) if (!strcmp(is_ad, ad[k]) && H_SOZ_N[k] < HAFIZA_AZAMI) duzle(ham, H_SOZ[k][H_SOZ_N[k]++], 48);
        } else if (!strncmp(satir, "anahtar ", 8) && H_ANAHTAR_N < HAFIZA_AZAMI) {
            char tur[16]; int n = 0;
            if (sscanf(satir + 8, "%15s %15s %n", is_ad, tur, &n) != 2 || !satir[8 + n]) continue;
            int is = -1; for (int k = 0; k < 3; k++) if (!strcmp(is_ad, ad[k])) is = k;
            if (is < 0) continue;
            char ifade[200]; size_t u = strcspn(satir + 8 + n, "\r\n"); if (u >= sizeof ifade) continue;
            memcpy(ifade, satir + 8 + n, u); ifade[u] = 0;
            duzle(ifade, H_ANAHTAR[H_ANAHTAR_N], 96);
            H_ANAHTAR_IS[H_ANAHTAR_N] = is; H_ANAHTAR_SIRALI[H_ANAHTAR_N] = !strcmp(tur, "sirali"); H_ANAHTAR_N++;
        } else if (sscanf(satir, "engel %63s", ham) == 1) {
            if (H_ENGEL_N < HAFIZA_AZAMI) duzle(ham, H_ENGEL[H_ENGEL_N++], 48);
        } else if (!strncmp(satir, "kayit ", 6) && H_KAYIT_N < HAFIZA_AZAMI) {
            Kayit k = {0}; int yer = 0, n;
            if (sscanf(satir + 6, "%15s%n", is_ad, &n) != 1) continue;
            yer = 6 + n; k.is = -1;
            for (int j = 0; j < 3; j++) if (!strcmp(is_ad, ad[j])) k.is = j;
            uint64_t d[40]; int dn = 0;
            while (dn < 40 && sscanf(satir + yer, "%" SCNu64 "%n", &d[dn], &n) == 1) { yer += n; dn++; }
            int giris = k.is == IS_CARPAN ? 1 : 2;
            if (k.is < 0 || dn <= giris) continue;
            k.a = d[0]; k.b = giris == 2 ? d[1] : 0;
            for (int j = giris; j < dn && k.adet < 32; j++) k.v[k.adet++] = d[j];
            H_KAYIT[H_KAYIT_N++] = k;
        }
    }
    fclose(f); return ozet;
}

/* kaydi, mumkunse, dogrulayicidan gecir: nakil de denetlenir */
static int kayit_gecerli(const Kayit *k) {
    if (k->is == IS_BOLME) return k->adet == 2 && bolme_dogrula(k->a, k->b, k->v[0], k->v[1]);
    if (k->is == IS_EBOB) return k->adet == 1 && k->v[0] && k->a % k->v[0] == 0 && k->b % k->v[0] == 0;
    u128 carpim = 1;
    for (uint32_t i = 0; i < k->adet; i++) {
        if (k->v[i] > 0xFFFFFFFFull || !asal_mi((uint32_t)k->v[i]) || (i && k->v[i] < k->v[i - 1])) return 0;
        carpim *= k->v[i]; if (carpim > (u128)UINT64_MAX) return 0;
    }
    return carpim == k->a;
}

int main(int argc, char **argv) {
    char satir[4096]; const char *ad[3] = {"bolme", "ebob", "carpan"};
    uint64_t ozet = argc >= 2 ? hafiza_yukle(argv[1]) : 0;
    if (argc >= 3) { printf("hafiza ozeti %016" PRIx64 ", soz %d+%d+%d, engel %d, kayit %d, anahtar %d\n", ozet, H_SOZ_N[0], H_SOZ_N[1], H_SOZ_N[2], H_ENGEL_N, H_KAYIT_N, H_ANAHTAR_N); return 0; }
    while (fgets(satir, sizeof satir, stdin)) {
        Sual q = sual_ara(satir);
        if (q.durum != S_TAMAM) { printf("B %s\n", S_AD[q.durum]); continue; }
        const Kayit *k = 0;
        for (int i = 0; i < H_KAYIT_N; i++) if (H_KAYIT[i].is == q.is && H_KAYIT[i].a == q.a && H_KAYIT[i].b == q.b) { k = &H_KAYIT[i]; break; }
        Sonuc s = kok_beceri(q.is, q.a, q.b, 0);
        uint64_t v[32]; uint32_t n = 0; const char *yol = "kural";
        if (s.durum == ANTINOMI) { printf("B antinomi\n"); continue; }
        if (s.durum == TURETILDI) {
            if (q.is == IS_BOLME) { v[0] = s.c[0]; v[1] = s.c[1]; n = 2; }
            else if (q.is == IS_EBOB) { v[0] = s.c[0]; n = 1; }
            else for (; n < s.adet; n++) v[n] = s.carpan[n];
        }
        if (k) {                                   /* kayit var: once o. Dogrulanamiyorsa ya da kuralla celisiyorsa antinomi */
            int ayni = s.durum != TURETILDI || (k->adet == n && !memcmp(k->v, v, n * sizeof v[0]));
            if (!kayit_gecerli(k) || !ayni) { printf("B antinomi\n"); continue; }
            for (n = 0; n < k->adet; n++) v[n] = k->v[n];
            yol = "kayit";
        } else if (s.durum != TURETILDI) { printf("B kapsam-disi\n"); continue; }
        if (q.zanni) printf("Z %s", ad[q.is]); else printf("K %s %s", yol, ad[q.is]);
        for (uint32_t i = 0; i < n; i++) printf(" %" PRIu64, v[i]);
        printf("\n");
    }
    return 0;
}
