// Tables: R(w)[p] = set of q such that a labelling with first step on p, last step on q was FOUND (joins of smaller words, then search).
// "Not found" is never used as "impossible".
#pragma once
#include "ap.h"
struct Tables { int N = 0; vector<uint32_t> id; vector<uint32_t> off; vector<uint32_t> data; vector<vector<W>> ws; // rows: 32 bits, sides up to 32
  const uint32_t* row(W w) const { return &data[off[id[(1ull << w.L) | w.b]]]; }
  bool has(W w, int p, int q) const { return row(w)[p] >> q & 1; }
  static uint32_t rv(uint32_t x, int k) { uint32_t r = 0; while (x) { int i = __builtin_ctz(x); r |= 1u << (k - 1 - i); x &= x - 1; } return r; }
  void joins(W w, uint32_t* R) const { int S[2]; w.sides(S); int L = w.L, F = S[0], Gs = (L - 1) & 1, G = S[Gs];
    for (int c = 1; c < L; c++) { W x = w.sub(0, c), y = w.sub(c, L); int A[2]; x.sides(A); int zs = (c - 1) & 1, P = A[zs], Gx = A[Gs], us = c & 1, Q = S[us] - A[us], Fx = A[0], Gy = G - Gx; auto X = row(x); auto Y = row(y);
      for (int p = 0; p < Fx; p++) { uint32_t r = 0, r2 = 0; for (uint32_t m = X[p]; m; m &= m - 1) { int d = P - 1 - __builtin_ctz(m); if (d < Q) r |= Y[d] << Gx; }
        R[p] |= r;                                                          // x outside
        R[F - 1 - p] |= rv(r, G); } }                                        // the same turned inside out
    for (int c = 1; c < L; c++) { W x = w.sub(0, c), y = w.sub(c, L); int A[2]; x.sides(A); int zs = (c - 1) & 1, P = A[zs], Gx = A[Gs], us = c & 1, Q = S[us] - A[us], Fx = A[0], Fy = F - Fx, Gy = G - Gx; auto X = row(x); auto Y = row(y); (void)Gy;
      // y outside: places of y stay, those of x grow by the number of nodes of y on the same side; z on d, u on depth d
      for (int p = 0; p < Fx; p++) { uint32_t r = 0; for (uint32_t m = X[p]; m; m &= m - 1) { int d = __builtin_ctz(m); if (d < Q) r |= Y[Q - 1 - d]; } (void)P; R[p + Fy] |= r; R[F - 1 - p - Fy] |= rv(r, G); } } }
  void build(int N_, long lim, int tries, bool say = true) { N = N_; id.assign(1ull << (2 + 3 * N / 4 + 1), ~0u); ws.resize(N + 1);
    for (int n = 1; n <= N; n++) { gen(n, ws[n]); size_t base = off.size(); 
      for (W w : ws[n]) { int S[2]; w.sides(S); id[(1ull << w.L) | w.b] = off.size(); off.push_back(data.size()); data.resize(data.size() + S[0]); }
      long miss = 0, tot = 0, ex = 0; size_t m = ws[n].size();
      #pragma omp parallel for schedule(dynamic, 8) reduction(+:miss,tot,ex)
      for (size_t i = 0; i < m; i++) { W w = ws[n][i]; int S[2]; w.sides(S); int L = w.L, F = S[0], G = S[(L - 1) & 1]; uint32_t* R = &data[off[base + i]];
        if (L == 1) { for (int p = 0; p < F; p++) R[p] = 1u << p; continue; } // one step (with or without a leaf): its only place is 0
        joins(w, R); Srch s;
        for (int p = 0; p < F; p++) for (int q = 0; q < G; q++) { tot++; if (R[p] >> q & 1 || (F == G && 0)) continue; if (excluded(w, p, q)) { ex++; continue; } if (((L - 1) & 1) == 0 && p == q) continue;
            bool f = false; for (int t = 0; t < tries && !f; t++) { int r = s.run(w, p, q, lim, t > 0, t + 1); if (r == 0) break; if (r == 1) { if (!verify(w, s.a, p, q)) { puts("BAD"); exit(1); } f = true; } }
            if (f) { R[p] |= 1u << q; R[F - 1 - p] |= 1u << (G - 1 - q); } else miss++; } }
      if (say) fprintf(stderr, "table %d words %zu pairs %ld excluded %ld not found %ld\n", n, m, tot, ex, miss); } }
  void save(const char* f) const { FILE* o = fopen(f, "wb"); size_t a[4] = {(size_t)N, id.size(), off.size(), data.size()}; fwrite(a, 8, 4, o); fwrite(id.data(), 4, a[1], o); fwrite(off.data(), 4, a[2], o); fwrite(data.data(), 4, a[3], o); fclose(o); }
  bool load(const char* f) { FILE* o = fopen(f, "rb"); if (!o) return false; size_t a[4]; if (fread(a, 8, 4, o) != 4) exit(1); N = a[0]; id.resize(a[1]); off.resize(a[2]); data.resize(a[3]);
    if (fread(id.data(), 4, a[1], o) != a[1] || fread(off.data(), 4, a[2], o) != a[2] || fread(data.data(), 4, a[3], o) != a[3]) exit(1); fclose(o); return true; } };
