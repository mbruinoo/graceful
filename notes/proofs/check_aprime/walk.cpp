// Base of A' without listing words. For each demand (n, side of the last step, its size G, p, q) read words from the first step
// (walk A) or from the last step (walk B). At each point ask: does a cut HERE work, whatever the unread rest is? If so, stop.
// "Whatever the rest is": A' for the rest (smaller size), allowed because the rest has a bare inner step not beside a bare end;
// the rests without one, (-,0,00) 1^j (-,0,00), are taken one by one.
#include "solve.h"
static Tables T; typedef u128 M; // sets of d
static M rng(int a, int b) { if (a < 0) a = 0; if (b <= a) return 0; return ((M(1) << b) - 1) & ~((M(1) << a) - 1); } // a..b-1
static bool ENDS = false; // own lead: the first step is free, the last one is asked for ANY place q (p is ignored)
static bool zed(W w) { return !w.at(0) && w.b == (((1ull << w.L) - 1) & ~1ull); } // 0 1^k: the last step is the only two-node, odd places are excluded
struct Piece { int n, P, O; }; // P = nodes on the side of its node at the cut, O = nodes on the side of its outer end
// depths of z that are fine for x: first step on p
static M okxGen(const Piece& x) { if (ENDS) return x.n < 18 ? 0 : rng(0, x.P); return x.n < 18 ? 0 : rng(0, x.P - mu(x.n)); }
// places of u that are fine for y: last step on c
static M okyGen(const Piece& y, int c) { if (y.n < 18 || c < 0 || c >= y.O) return 0; M r = 0; if (c < 2) r |= rng(mu(y.n), y.P); if (c >= mu(y.n)) r |= rng(0, min(2, y.P)); return r; }
static M okxW(W x, int p) { int S[2]; x.sides(S); if (ENDS) { int P = S[(x.L - 1) & 1]; M r = 0; if (x.n() <= T.N) { for (int a = 0; a < S[0]; a++) for (uint32_t m = T.row(x)[a]; m; m &= m - 1) r |= M(1) << (P - 1 - __builtin_ctz(m)); return r; }
    for (int e = 0; e < P; e++) if (!(zed(x) && e % 2)) r |= M(1) << (P - 1 - e); return r; }
  if (p >= S[0]) return 0; int P = S[(x.L - 1) & 1]; M r = 0; int n = x.n();
  if (n <= T.N) { for (uint32_t m = T.row(x)[p]; m; m &= m - 1) r |= M(1) << (P - 1 - __builtin_ctz(m)); return r; }
  for (int e = mu(n); e < P; e++) if (!excluded(x, p, e)) r |= M(1) << (P - 1 - e); return r; }
static M okyR(W yr, int c) { int S[2]; yr.sides(S); if (c < 0 || c >= S[0]) return 0; int Q = S[(yr.L - 1) & 1], n = yr.n(); M r = 0; // yr = y read from its last step
  if (n <= T.N) { return T.row(yr)[c]; }
  if (c < 2) for (int d = mu(n); d < Q; d++) if (!excluded(yr, c, d)) r |= M(1) << d;
  if (c >= mu(n)) for (int d = 0; d < 2 && d < Q; d++) if (!excluded(yr, c, d)) r |= M(1) << d; return r; }
static bool isFree(W x) { for (int i = 1; i < x.L - 1; i++) if (!x.at(i)) { if (i == 1 && !x.at(0)) continue; if (i == x.L - 2 && !x.at(x.L - 1)) continue; return true; } return false; }
static bool fullcut(W w, int p, int q) { for (int c = 1; c < w.L; c++) { W x = w.sub(0, c), y = w.sub(c, w.L); int A[2]; x.sides(A); if (okxW(x, p) & okyR(y.rev(), q - A[(w.L - 1) & 1])) return true; } return false; }
static vector<vector<W>> forms; // rests without a free bare step, by number of nodes
struct Dem { int n, g, G, p, q; }; // g = side of the last step (0 = side of the first)
struct Walk { Dem D; bool B; int S[2]; vector<uint32_t> seen; uint32_t stamp = 0; set<array<u64,4>>* left; vector<array<u64,4>> mine; long steps;
  // letters are read from the outer end of the known piece. Known piece A: x, sides as in w. B: y read backwards, its side 0 is the side g of w.
  int sideOf(int i) { return B ? D.g ^ (i & 1) : i & 1; }
  M known(const Piece& k, int Gk) { return B ? okyGen(k, D.q - (D.G - Gk)) : okxGen(k); }
  M rest(const Piece& r, int Gx) { return B ? okxGen(r) : okyGen(r, D.q - Gx); }
  // one explicit rest r (read from the cut on), known piece either explicit (w) or merged free (cnt)
  bool explicitRest(const W* k, const int cnt[2], int len, int tail, W r) { // sides
    int a[2]; r.sides(a); int s0 = sideOf(len); if (s0) swap(a[0], a[1]); if (a[0] != S[0] - cnt[0] || a[1] != S[1] - cnt[1]) return true; // not a completion
    int endside = sideOf(len + r.L - 1); if (endside != (B ? 0 : D.g)) return true;
    W t{2, (u64)tail}; if (len >= 1) { W j{min(len, 2) + r.L, (len >= 2 ? t.b : t.b >> 1) | r.b << min(len, 2)}; if (!ok000(j)) return true; }
    if (k) { W w{k->L + r.L, k->b | r.b << k->L}; if (B) w = w.rev(); if ((ENDS ? zed(w) && D.q % 2 : excluded(w, D.p, D.q)) || fullcut(w, D.p, D.q)) return true; mine.push_back({(u64)w.L, w.b, (u64)D.p, (u64)D.q}); return true; }
    int c[2] = {cnt[0], cnt[1]}; for (int m = 0; m < r.L; m++) { // cut after m more steps
      if (m) { int s = sideOf(len + m - 1); c[s]++; if (r.at(m - 1)) c[!s]++; }
      int zs = sideOf(len + m - 1); Piece K{c[0] + c[1], c[zs], B ? c[D.g] : c[0]}; W rr = r.sub(m, r.L); int Gk = c[D.g];
      M a1 = known(K, Gk), b1 = B ? okxW(rr.rev(), D.p) : okyR(rr.rev(), D.q - Gk); if (a1 & b1) return true; }
    return false; }
  // k: explicit known piece or null; tail = last two letters (older letter is bit 0)
  bool go(const W* k, int c0, int c1, int len, int tail) { steps++; int cnt[2] = {c0, c1}; int n = c0 + c1, m = D.n - n; if (m <= 0) return false; int R0 = S[0] - c0, R1 = S[1] - c1;
    if (3 * min(R0, R1) < m - 1) return true; // no word has such sides
    if (m < 18 && !(B && 0)) return false;
    if (!k) { size_t h = (((size_t)n * 128 + c0) * 4 + tail) * 2 + (len & 1); if (seen[h] == stamp) return true; seen[h] = stamp; }
    int zs = sideOf(len - 1); Piece R{m, S[!zs] - cnt[!zs], B ? S[0] - c0 : D.G - cnt[D.g]}; M a;
    if (k) a = B ? okyR(*k, D.q - (D.G - cnt[D.g])) : okxW(*k, D.p); else a = known({n, cnt[zs], B ? cnt[D.g] : c0}, cnt[D.g]);
    if (a & rest(R, cnt[D.g])) { for (W r : forms[m]) if (!explicitRest(k, cnt, len, tail, r)) return false; return true; }
    for (int l = 0; l < 2; l++) { if (!l && len >= 2 && tail == 0) continue; int s = sideOf(len); int d[2] = {c0, c1}; d[s]++; if (l) d[!s]++; int t2 = (tail >> 1) | l << 1; if (len == 0) t2 = l << 1;
      if (k) { W w{k->L + 1, k->b | (u64)l << k->L}; bool ex = w.n() <= T.N || !isFree(w); if (!go(ex ? &w : nullptr, d[0], d[1], len + 1, t2)) return false; }
      else if (!go(nullptr, d[0], d[1], len + 1, t2)) return false; }
    return true; }
  bool run(const Dem& d, bool b) { D = d; B = b; S[D.g] = D.G; S[!D.g] = D.n - D.G; if (seen.empty()) seen.assign(128 * 1024 * 8, 0); stamp++; mine.clear(); steps = 0;
    for (int l = 0; l < 2; l++) { W w{1, (u64)l}; int s = sideOf(0); int c[2] = {0, 0}; c[s]++; if (l) c[!s]++; if (!go(&w, c[0], c[1], 1, l << 1)) return false; } return true; } };
int main(int c, char** v) { if (!T.load(v[1])) return 1; int n0 = atoi(v[2]), n1 = atoi(v[3]); forms.resize(400); ENDS = c > 4;
  for (int j = 0; j < 62; j++) for (int a = 0; a < 3; a++) for (int b = 0; b < 3; b++) { W w{a + j + b, ((1ull << j) - 1) << a}; if (w.L < 1 || w.L > 62 || !ok000(w) || (!j && b)) continue; if (w.n() < 400) forms[w.n()].push_back(w); }
  for (int n = n0; n <= n1; n++) { vector<Dem> ds; for (int g = 0; g < 2; g++) for (int G = (n + 1) / 3; 3 * G <= 2 * n + 1; G++) { if (3 * G < n - 1 || G < 1) continue; for (int p = 0; p < (ENDS ? 1 : 2); p++) for (int q = ENDS ? (G - 1) / 2 : mu(n); q < G; q++) ds.push_back({n, g, G, p, q}); }
    set<array<u64,4>> left; long nA = 0, nB = 0, open = 0; double t0 = omp_get_wtime();
    #pragma omp parallel reduction(+:nA,nB,open)
    { Walk w; 
      #pragma omp for schedule(dynamic, 8)
      for (size_t i = 0; i < ds.size(); i++) { bool a = w.run(ds[i], false); if (a) nA++; else { a = w.run(ds[i], true); if (a) nB++; else if (ENDS) { Dem d = ds[i]; d.q = d.G - 1 - d.q; a = w.run(d, false) || w.run(d, true); if (a) nB++; } }
        if (!a) { open++; if (ENDS || open < 3)
          #pragma omp critical
          printf("NOT CLOSED n %d side %d G %d p %d q %d\n", n, ds[i].g, ds[i].G, ds[i].p, ds[i].q); }
        else if (!w.mine.empty()) {
          #pragma omp critical
          left.insert(w.mine.begin(), w.mine.end()); } } }
    int F = 0; vector<array<u64,4>> other; for (auto& z : left) { W w{(int)z[0], z[1]}; u64 zr = ~w.b & ((1ull << w.L) - 1); bool f = __builtin_popcountll(zr) == 1 && !(zr & 1) && z[2] == 1 && z[3] == __builtin_ctzll(zr) + 1; if (f) F++; else other.push_back(z); }
    for (auto& z : left) printf("LEFT %s %d %d\n", W{(int)z[0], z[1]}.str().c_str(), (int)z[2], (int)z[3]);
    printf("n %d demands %zu closed from the first step %ld, from the last %ld, not closed %ld; words left %zu, of these in F %d (%.1fs)\n", n, ds.size(), nA, nB, open, left.size(), F, omp_get_wtime() - t0); fflush(stdout); } return 0; }
