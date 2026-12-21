/* ilke_sor.c — YAPISTIRICI. ilke'ye tek soru girisi. bayt.c'ye dokunulmaz; olduğu gibi içeri alınır.
 * bayt.c'nin kendi işleri kullanılır: kumeler() -> parcalari_kur() -> kayit (kume degeriyle) -> sor().
 * Kullanim: ilke_sor <kayit.txt> <girdi_bitleri> [denge 0|1]
 *   kayit.txt: ilke'nin kendi kayıt biçimi, her satır "010110 1".
 * Çıktı: "<girdi> <0|1> <yol>"  yol: bayt.c'nin kendi adları (kayittan, parcadan, tek bolmeyle,
 *        cift bolmeyle, cevap cikmadi). Eşit kalanda sonuna " esit" eklenir.
 * Eklenen tek seçim: görevdeki girdiler (D) = 2^bit girdinin hepsi (veri dosyası olmadığı için;
 *        corral, parity5, mux6'da da D bütün girdilerdir). */
#define main bayt_main
#include "../ilke/bayt.c"
#undef main

static int bitoku(const char *s) { int x = 0; for (int j = 0; s[j]; j++) if (s[j] == '1') x |= 1 << j; return x; }

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "kullanim: ilke_sor <kayit.txt> <girdi_bitleri> [denge 0|1]\n"); return 1; }
    DENGE = argc > 3 ? atoi(argv[3]) : 0;
    NB = (int)strlen(argv[2]);
    if (NB < 1 || NB > 8 || strspn(argv[2], "01") != (size_t)NB) { printf("%s kapsam-disi (0/1 ve en fazla 8 bit)\n", argv[2]); return 0; }
    int ry[256]; for (int i = 0; i < 256; i++) ry[i] = -1;
    FILE *f = fopen(argv[1], "r"); if (!f) { perror("kayit"); return 1; }
    char s[64]; int y;
    while (fscanf(f, "%63s %d", s, &y) == 2) {
        if ((int)strlen(s) != NB) { printf("%s kapsam-disi (kayitlar %d bit degil)\n", argv[2], NB); fclose(f); return 0; }
        ry[bitoku(s)] = y;
    }
    fclose(f);
    PV = malloc((size_t)MAXP * sizeof(V)); PC = malloc(MAXP); HT = malloc(HS * sizeof(int32_t));
    { int q = 0; for (int i = 0; i < 8; i++) for (int j = i + 1; j < 8; j++) { TI[q] = i; TJ[q] = j; q++; } }
    memset(&D, 0, sizeof D); for (int z = 0; z < (1 << NB); z++) vkur(&D, z);
    for (int i = 0; i < 8; i++) { memset(&ZB[i], 0, sizeof(V)); for (int z = 0; z < 256; z++) if (z >> i & 1) vkur(&ZB[i], z); }
    V M, T; memset(&M, 0, sizeof M); memset(&T, 0, sizeof T);
    for (int z = 0; z < 256; z++) if (ry[z] >= 0) { vkur(&M, z); if (ry[z]) vkur(&T, z); }
    int blok[8], nkume, cy[256], x = bitoku(argv[2]), kaynak = 0, esit = 0, cevap;
    kumeler(ry, blok, &nkume); parcalari_kur(blok);
    for (int i = 0; i < 256; i++) cy[i] = -1;
    for (int z = 0; z < 256; z++) if (ry[z] >= 0) cy[canon[z]] = ry[z];
    if (cy[canon[x]] >= 0) cevap = cy[canon[x]]; else cevap = sor(M, T, x, &kaynak, &esit);
    const char *ad[5] = {"kayittan", "parcadan", "tek bolmeyle", "cift bolmeyle", "cevap cikmadi"};
    printf("%s %d %s%s\n", argv[2], cevap, ad[kaynak], esit ? " esit" : "");
    return 0;
}
