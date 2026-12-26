// Exact tables: row(w)[p] = set of q for which a labelling with first step on p, last step on q was FOUND. "Not found" is never used as "impossible".
#pragma once
#include "core.h"
struct Tables { int N = 0; vector<vector<W>> ws; vector<vector<u64>> keys; vector<vector<u32>> off; vector<vector<u32>> hash; vector<u32> data; // keys hashed per size
  static u64 key(W w) { return (1ull << w.L) | (u64)w.b; }
  static u64 mix(u64 k) { k *= 0x9e3779b97f4a7c15ull; return k ^ k >> 29; }
  const u32* row(W w, int n) const { auto& H = hash[n]; u64 k = key(w), h = mix(k) & (H.size() - 1); while (keys[n][H[h]] != k) h = (h + 1) & (H.size() - 1); return &data[off[n][H[h]]]; }
  void index(int n) { size_t z = 4; while (z < 2 * keys[n].size()) z *= 2; hash[n].assign(z, ~0u); vector<char> used(z, 0); for (u32 i = 0; i < keys[n].size(); i++) { u64 h = mix(keys[n][i]) & (z - 1); while (used[h]) h = (h + 1) & (z - 1); used[h] = 1; hash[n][h] = i; } for (auto& x : hash[n]) if (x == ~0u) x = 0; }
  bool has(W w, int p, int q) const { return row(w, w.n())[p] >> q & 1; }
  void joins(W w, u32* R) const { int S[2]; w.sides(S); int L = w.L, F = S[0], gs = (L - 1) & 1, G = S[gs]; int A[2] = {0, 0};
    for (int c = 1; c < L; c++) { A[(c - 1) & 1]++; if (w.at(c - 1)) A[c & 1]++; W x = w.sub(0, c), y = w.sub(c, L); int nx = A[0] + A[1], ny = S[0] + S[1] - nx, zs = (c - 1) & 1, P = A[zs], Gx = A[gs], Q = S[!zs] - A[!zs], Fx = A[0], Fy = F - Fx; auto X = row(x, nx), Y = row(y, ny);
      for (int p = 0; p < Fx; p++) { u32 r = 0, r2 = 0; for (u32 m = X[p]; m; m &= m - 1) { int e = __builtin_ctz(m), d = P - 1 - e; if (d < Q) r |= Y[d] << Gx; if (e < Q) r2 |= Y[Q - 1 - e]; }
        R[p] |= r; R[F - 1 - p] |= (u32)rv(r, G); R[p + Fy] |= r2; R[F - 1 - p - Fy] |= (u32)rv(r2, G); } } }
  void build(int N_, long lim, int tries) { N = N_; ws.resize(N + 1); keys.resize(N + 1); off.resize(N + 1); hash.resize(N + 1);
    for (int n = 1; n <= N; n++) { gen(n, ws[n]); for (W w : ws[n]) { int S[2]; w.sides(S); keys[n].push_back(key(w)); off[n].push_back(data.size()); data.resize(data.size() + S[0]); } index(n); long miss = 0, tot = 0, ex = 0; double t0 = omp_get_wtime();
      #pragma omp parallel for schedule(dynamic, 8) reduction(+:miss,tot,ex)
      for (size_t i = 0; i < ws[n].size(); i++) { W w = ws[n][i]; int S[2]; w.sides(S); int L = w.L, F = S[0], G = S[(L - 1) & 1]; u32* R = &data[off[n][i]]; if (L == 1) { for (int p = 0; p < F; p++) R[p] = 1u << p; continue; }
        joins(w, R); Srch s; for (int p = 0; p < F; p++) for (int q = 0; q < G; q++) { tot++; if (R[p] >> q & 1) continue; if (L % 2 && p == q) continue; if (excluded(w, p, q)) { ex++; continue; }
            bool f = false; for (int t = 0; t < tries && !f; t++) { int r = s.run(w, p, q, lim, t > 0, t + 1); if (r == 0) break; if (r == 1) { if (!verify(w, s.a, p, q)) { puts("BAD"); exit(1); } f = true; } }
            if (f) { R[p] |= 1u << q; R[F - 1 - p] |= 1u << (G - 1 - q); } else miss++; } }
      fprintf(stderr, "table %d words %zu pairs %ld excluded %ld not found %ld (%.1fs)\n", n, ws[n].size(), tot, ex, miss, omp_get_wtime() - t0); } }
  void save(const char* f) const { FILE* o = fopen(f, "wb"); size_t a[2] = {(size_t)N, data.size()}; fwrite(a, 8, 2, o); fwrite(data.data(), 4, a[1], o); fclose(o); }
  bool load(const char* f) { FILE* o = fopen(f, "rb"); if (!o) return false; size_t a[2]; if (fread(a, 8, 2, o) != 2) exit(1); N = a[0]; data.resize(a[1]); if (fread(data.data(), 4, a[1], o) != a[1]) exit(1); fclose(o);
    ws.resize(N + 1); keys.resize(N + 1); off.resize(N + 1); hash.resize(N + 1); size_t z = 0; for (int n = 1; n <= N; n++) { gen(n, ws[n]); for (W w : ws[n]) { int S[2]; w.sides(S); keys[n].push_back(key(w)); off[n].push_back(z); z += S[0]; } index(n); } if (z != data.size()) { puts("size"); exit(1); } return true; } };
