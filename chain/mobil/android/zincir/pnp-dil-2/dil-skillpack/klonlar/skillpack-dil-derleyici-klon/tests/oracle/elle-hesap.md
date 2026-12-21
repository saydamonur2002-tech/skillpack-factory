# Elle hesap: tipik vektör

a = [kedi, eve, geldi], b = [kedi, okula, geldi]. U[i][j] = a[i:] ile b[j:] için LCS uzunluğu.
- U[2][2] = 1 (geldi = geldi), U[2][1] = 1 (geldi; okula geldi), U[1][2] = 1 (eve geldi; geldi),
  U[3][*] = U[*][3] = 0, U[2][0]... gerekmez.
Yürüyüş:
1. i0 j0: kedi = kedi -> ayni kedi.
2. i1 j1: eve != okula; U[2][1] = 1 >= U[1][2] = 1 (eşitlik, silinen önce) -> silinen eve.
3. i2 j1: geldi != okula; U[3][1] = 0 >= U[2][2] = 1 değil -> eklenen okula.
4. i2 j2: geldi = geldi -> ayni geldi.
Sayılar: ayni 2, silinen 1, eklenen 1; durum kesin.
