// Guaranteed places. Type of a word: n nodes, S0 nodes on the side of the first step, parity of L - 1, first letter a, last letter b.
// Gen(type)[p] = set of q such that EVERY free word of the type meets (first on p, last on q). Up to T.N nodes: intersection of the exact tables;
// above: a walk over beginnings (region.cpp), and A' itself for that size (its own exceptions are listed and labelled separately).
// Words that are not free, (-,0,00) 1^j (-,0,00): own rows NF, by joins inside the class.
#pragma once
#include "tab.h"
const int NM = 144;
struct Ty { int n, s, par, a, b; int id() const { return (((n * 96 + s) * 2 + par) * 2 + a) * 2 + b; } int F() const { return s; } int G() const { return par ? n - s : s; } Ty rev() const { return {n, G(), par, b, a}; } };
struct Know { Tables T; vector<u32> at; vector<M> d; map<W, vector<M>> nf; vector<vector<W>> forms;
  Know() : at(NM * 96 * 8, ~0u), forms(NM) {}
  static Ty ty(W w) { int S[2]; w.sides(S); return {S[0] + S[1], S[0], (w.L - 1) & 1, (int)w.at(0), (int)w.at(w.L - 1)}; }
  static bool feasible(int n, int s) { return s >= 0 && s <= n && 3 * min(s, n - s) >= n - 1; }
  M* slot(Ty t) { u32& x = at[t.id()]; if (x == ~0u) { x = d.size(); d.resize(d.size() + t.s, 0); } return &d[x]; }
  M g(const Ty& t, int p) const { if (p < 0 || p >= t.s) return 0; u32 x = at[t.id()]; return x == ~0u ? M(0) : d[x + p]; }
  // what is known for the word w itself
  M row(W w, int p) const { int S[2]; w.sides(S); if (p < 0 || p >= S[0]) return 0; int n = S[0] + S[1]; if (n <= T.N) return T.row(w, n)[p]; if (isFree(w)) return g(ty(w), p); auto i = nf.find(w); return i == nf.end() ? M(0) : i->second[p]; }
  // is there one cut for the whole word whose two pieces are known (both ways of joining)?
  bool onecut(W w, int p, int q, int* where = nullptr) const { int S[2]; w.sides(S); int L = w.L, gs = (L - 1) & 1, F = S[0]; int A[2] = {0, 0}; W yr = w.rev();
    for (int c = 1; c < L; c++) { A[(c - 1) & 1]++; if (w.at(c - 1)) A[c & 1]++; W x = w.sub(0, c), y = yr.sub(0, L - c); int P = A[(c - 1) & 1], Q = S[c & 1] - A[c & 1], Fy = F - A[0], Gx = A[gs], Gy = S[gs] - Gx;
      if (p < A[0] && q >= Gx) if (M m = rv(row(x, p), P) & row(y, q - Gx) & low(Q)) { if (where) *where = c, where[1] = 1, where[2] = ctz(m); return true; }
      if (p >= Fy && q < Gy) if (M m = row(x, p - Fy) & rv(row(y, q), Q) & low(P)) { if (where) *where = c, where[1] = 0, where[2] = ctz(m); return true; } }
    return false; }
  void small() { for (int n = 1; n <= T.N; n++) { for (int s = 0; s <= n; s++) if (feasible(n, s)) for (int k = 0; k < 8; k++) { Ty t{n, s, k & 1, k >> 1 & 1, k >> 2}; M* m = slot(t); for (int p = 0; p < s; p++) m[p] = low(t.G()); }
      for (W w : T.ws[n]) if (isFree(w)) { Ty t = ty(w); M* m = slot(t); const u32* r = T.row(w, n); for (int p = 0; p < t.s; p++) m[p] &= r[p]; } } }
  void nonfree(int N) { vector<W> all; for (int j = 0; j <= N / 2 + 1; j++) for (int a = 0; a < 3; a++) for (int b = 0; b < 3; b++) { if (!j && b) continue; W w{a + j + b, low(j) << a}; if (w.L < 1 || w.n() > N) continue; if (isFree(w)) { puts("form is free?"); exit(1); } forms[w.n()].push_back(w); }
    for (int n = T.N + 1; n <= N; n++) for (W w : forms[n]) { int S[2]; w.sides(S); int L = w.L, F = S[0], gs = (L - 1) & 1, G = S[gs]; vector<M> R(F, 0); int A[2] = {0, 0};
        for (int c = 1; c < L; c++) { A[(c - 1) & 1]++; if (w.at(c - 1)) A[c & 1]++; W x = w.sub(0, c), y = w.sub(c, L); int P = A[(c - 1) & 1], Q = S[c & 1] - A[c & 1], Fy = F - A[0], Gx = A[gs];
          for (int p = 0; p < A[0]; p++) { M o = 0, i = 0; for (M m = row(x, p); m; m &= m - 1) { int e = ctz(m); if (P - 1 - e < Q) o |= row(y, P - 1 - e) << Gx; if (e < Q) i |= row(y, Q - 1 - e); } R[p] |= o; R[p + Fy] |= i; } }
        nf[w] = R; } }
  void save(const char* f) const { FILE* o = fopen(f, "wb"); size_t a[2] = {at.size(), d.size()}; fwrite(a, 8, 2, o); fwrite(at.data(), 4, a[0], o); fwrite(d.data(), 16, a[1], o); fclose(o); }
  bool load(const char* f) { FILE* o = fopen(f, "rb"); if (!o) return false; size_t a[2]; if (fread(a, 8, 2, o) != 2) return false; at.resize(a[0]); d.resize(a[1]); bool r = fread(at.data(), 4, a[0], o) == a[0] && fread(d.data(), 16, a[1], o) == a[1]; fclose(o); return r; } };
// The walk for one demand (type t, p, q): read the word from the first step; before each letter ask whether a cut here works whatever the rest is.
struct Walk { const Know& K; Ty t; int p, q, S[2], g; vector<u32> seen; u32 stamp = 0; long steps, cap; int XN; /* free beginnings of more than XN nodes are merged; right for every XN <= T.N, larger is stronger */ Walk(const Know& k) : K(k), XN(k.T.N), seen(NM * 128 * 32, 0) {}
  bool fits(int r0, int r1) const { return r0 >= 0 && r1 >= 0 && 3 * min(r0, r1) >= r0 + r1 - 1; }
  // cut before letter l; x given by its known rows xo (p itself) and xi (p - Fy); rest: type of the free rests
  bool cutOK(M xo, M xi, int c0, int c1, int len, int l) const { int m = t.n - c0 - c1, r[2] = {S[0] - c0, S[1] - c1}, zs = (len - 1) & 1; int c[2] = {c0, c1}; int P = c[zs], Q = r[!zs]; // the rest starts on side !zs
    Ty y{m, r[!zs], (g ^ (len & 1)) & 1, l, t.b}, yr = y.rev(); int Gx = c[g], Gy = r[g]; M a = 0;
    if (q >= Gx) a = rv(xo, P) & K.g(yr, q - Gx) & low(Q); if (a) return true; if (q < Gy) a = xi & rv(K.g(yr, q), Q) & low(P); return a != 0; }
  bool restsOK(const W* k, int c0, int c1, int len, int tail, int a, int l) { int m = t.n - c0 - c1; for (W r : K.forms[m]) { if (r.at(0) != l || r.at(r.L - 1) != t.b || ((len + r.L - 1) & 1) != g) continue; int z[2]; r.sides(z); if (len & 1) swap(z[0], z[1]); if (z[0] != S[0] - c0) continue;
      W tl = len >= 2 ? W{2, (M)tail} : W{1, (M)(tail >> 1)}; if (!ok000(tl.cat(r))) continue;
      if (k) { W w = k->cat(r); if (!isFree(w)) continue; if (!K.onecut(w, p, q)) return false; continue; }
      int c[2] = {c0, c1}; bool f = false; for (int j = 0; j < r.L && !f; j++) { if (j) { int s = (len + j - 1) & 1; c[s]++; if (r.at(j - 1)) c[!s]++; } int le = len + j, zs = (le - 1) & 1, last = j ? r.at(j - 1) : tail >> 1; Ty x{c[0] + c[1], c[0], zs, a, last}; W yr = r.sub(j, r.L).rev(); int P = c[zs], Q = S[!zs] - c[!zs], Gx = c[g];
        if (q >= Gx && (rv(K.g(x, p), P) & K.row(yr, q - Gx) & low(Q))) f = true; else if (q < S[g] - Gx && (K.g(x, p - (S[0] - c[0])) & rv(K.row(yr, q), Q) & low(P))) f = true; }
      if (!f) return false; }
    return true; }
  // k = explicit beginning, or null for a free one of more than XN nodes, known only by sizes, last two letters (tail, older = bit 0) and first letter a
  bool go(const W* k, int c0, int c1, int len, int tail, int a) { if (++steps > cap) return false; int m = t.n - c0 - c1; if (m == 0) return ((len - 1) & 1) != g || c0 != S[0] || (tail >> 1) != t.b || (k && !isFree(*k)); if (!fits(S[0] - c0, S[1] - c1)) return true;
    if (!k) { size_t h = ((((size_t)(c0 + c1) * 128 + c0) * 4 + tail) * 2 + (len & 1)) * 2 + a; if (seen[h] == stamp) return true; seen[h] = stamp; }
    int Fy = S[0] - c0; M xo, xi; if (k) xo = K.row(*k, p), xi = K.row(*k, p - Fy); else { Ty x{c0 + c1, c0, (len - 1) & 1, a, tail >> 1}; xo = K.g(x, p); xi = K.g(x, p - Fy); }
    for (int l = 0; l < 2; l++) { if (!l && len >= 2 && tail == 0) continue; if ((xo || xi) && cutOK(xo, xi, c0, c1, len, l) && restsOK(k, c0, c1, len, tail, a, l)) continue; int d[2] = {c0, c1}; d[len & 1]++; if (l) d[!(len & 1)]++; int t2 = (tail >> 1) | l << 1;
      if (k) { W w = k->add(l); bool ex = d[0] + d[1] <= XN || !isFree(w); if (!go(ex ? &w : nullptr, d[0], d[1], len + 1, t2, a)) return false; } else if (!go(nullptr, d[0], d[1], len + 1, t2, a)) return false; }
    return true; }
  void set(Ty t_, int p_, int q_, long cap_) { t = t_; p = p_; q = q_; cap = cap_; steps = 0; S[0] = t.s; S[1] = t.n - t.s; g = t.par; stamp++; }
  bool run(Ty t_, int p_, int q_, long cap_) { set(t_, p_, q_, cap_); W w{1, (M)t.a}; return go(&w, 1, t.a, 1, t.a << 1, t.a); } };
