// sibB.cpp: referee B, items 1, 3 and 4 of src/laststep. Own code: ALL graceful lines are enumerated statically (bracket by bracket,
// union-find), and buildability is computed bottom-up by peeling, slot 0 (= v) never removed. Class bits T1 N2 B4 A8.
// usage: ./sibB N   (lines to N dots, sibling steps from lines of up to N-1 dots)
#include <bits/stdc++.h>
using namespace std; typedef uint64_t K; typedef vector<int> VI; typedef vector<VI> VV;
struct Ln { int m; int a[16]; };                      // bracket of length d on slots a[d], a[d]+d
static K key(const Ln& x) { K k = 0; for (int d = 1; d < x.m; d++) k |= K(x.a[d]) << 4 * (d - 1); return k; }
static Ln unkey(K k, int m) { Ln x; x.m = m; for (int d = 1; d < m; d++) x.a[d] = k >> 4 * (d - 1) & 15; return x; }
struct Tab { vector<K> k; vector<unsigned char> b; int bits(K q) const { auto i = lower_bound(k.begin(), k.end(), q); assert(i != k.end() && *i == q); return b[i - k.begin()]; } };
static vector<Tab> S;
static void gen(int m, int d, Ln& x, int* cls, vector<K>& o) { if (!d) { o.push_back(key(x)); return; }
  for (int s = 0; s + d < m; s++) { int p = cls[s], q = cls[s + d]; if (p == q) continue; int c[16]; for (int i = 0; i < m; i++) c[i] = cls[i] == q ? p : cls[i]; x.a[d] = s; gen(m, d - 1, x, c, o); } }
static void lens(const Ln& x, int mask, vector<array<int, 3>>& o) { o.clear(); auto f = [&](int s) { return s - __builtin_popcount(mask & ((1 << s) - 1)); }; for (int d = 1; d < x.m; d++) { int p = x.a[d], q = p + d; if (mask >> p & 1 || mask >> q & 1) continue; o.push_back({f(p), f(q), d}); } }
static bool rem(const Ln& x, int mask, Ln& y) { static thread_local vector<array<int, 3>> e; lens(x, mask, e); y.m = x.m - __builtin_popcount(mask); bool u[17] = {0}; for (auto& t : e) { int l = t[1] - t[0]; if (l >= y.m || u[l]) return false; u[l] = true; y.a[l] = t[0]; } return true; }
static bool add(const Ln& x, int g, int w, Ln& y) { y.m = x.m + 1; bool u[17] = {0}; for (int d = 1; d < x.m; d++) { int p = x.a[d], q = p + d; p += p >= g; q += q >= g; if (u[q - p]) return false; u[q - p] = true; y.a[q - p] = p; } w += w >= g; int l = abs(w - g); if (u[l]) return false; y.a[l] = min(w, g); return true; }
static void adj(const Ln& x, VV& A) { A.assign(x.m, {}); for (int d = 1; d < x.m; d++) { A[x.a[d]].push_back(x.a[d] + d); A[x.a[d] + d].push_back(x.a[d]); } }
// class bits of putting the true pair p,q into x-p-q : look at each halfway line
static int pairbits(const Ln& x, int p, int q) { int r = 8; for (int o = 0; o < 2; o++) { int f = o ? q : p, s = o ? p : q;  // f first, s second
    vector<array<int, 3>> e; lens(x, 1 << s, e); map<int, int> c; int lf = 0, ls = 0; for (int d = 1; d < x.m; d++) if (x.a[d] == s || x.a[d] + d == s) ls = d; for (auto& t : e) { c[t[1] - t[0]]++; if (x.a[t[2]] == f || x.a[t[2]] + t[2] == f) lf = t[1] - t[0]; }
    VI dup, mis; bool bad = false; for (int l = 1; l <= x.m - 2; l++) { int n = c.count(l) ? c[l] : 0; if (n == 2) dup.push_back(l); if (n == 0) mis.push_back(l); if (n > 2) bad = true; } if (c.count(x.m - 1)) bad = true;
    if (!bad && dup.size() == 1 && mis.size() == 1) { r |= 4; if (mis[0] == dup[0] + 1 && lf == dup[0] && ls == dup[0] + 2) r |= 2; } } return r; }
struct Pe { VI lf; vector<array<int, 3>> one, two; int sone = 0; vector<pair<int, int>> stwo; };   // one: {y, bits,0}; two: {p,q,bits}; s*: static (graceful) peels
static Pe peels(const Ln& x, const VV& A) { Pe r; Ln z; for (int y = 1; y < x.m; y++) if (A[y].size() == 1) { r.lf.push_back(y); if (rem(x, 1 << y, z)) { r.sone |= 1 << y; int b = S[z.m].bits(key(z)); if (b) r.one.push_back({y, b, 0}); } }
  for (int p : r.lf) for (int q : r.lf) if (p < q && !(r.sone >> p & 1) && !(r.sone >> q & 1) && rem(x, 1 << p | 1 << q, z)) { r.stwo.push_back({p, q}); int b = S[z.m].bits(key(z)) & pairbits(x, p, q); if (b) r.two.push_back({p, q, b}); } return r; }
static map<vector<int>, int> itn; static int canon(const VV& A, int c, int p, const int* lab) { VI v; for (int y : A[c]) if (y != p) v.push_back(canon(A, y, c, lab)); sort(v.begin(), v.end()); v.push_back(-1 - lab[c]); return itn.emplace(v, itn.size()).first->second; }
static string str(const VV& A, int c, int p, const int* lab) { vector<string> v; for (int y : A[c]) if (y != p) v.push_back(str(A, y, c, lab)); sort(v.rbegin(), v.rend()); string s = lab[c] ? "[" : "("; for (auto& t : v) s += t; return s + (lab[c] ? "]" : ")"); }
static string show(const Ln& x) { string s; for (int d = 1; d < x.m; d++) s += to_string(x.a[d]) + "-" + to_string(x.a[d] + d) + " "; return s; }
static int served(const Pe& P, int cl) { int g = 0; for (auto& t : P.one) if (t[1] & cl) g |= 1 << t[0]; for (auto& t : P.two) if (t[2] & cl) g |= 1 << t[0] | 1 << t[1]; return g; }
static int orb(const VV& A, int y, int w = -1) { int l[16] = {0}; if (w >= 0) l[w] = 2; l[y] = 1; return canon(A, 0, -1, l); }
static bool universal(const VV& A, const Pe& P, int g, int w = -1) { set<int> o, h; for (int y : P.lf) if (A[y][0] && A[y][0] != w) { int k = orb(A, y, w); o.insert(k); if (g >> y & 1) h.insert(k); } return o.size() == h.size(); }
static bool paruni(const VV& A, const Pe& P, int g) { map<int, bool> h; for (int y : P.lf) if (A[y][0]) h[A[y][0]] |= g >> y & 1; for (auto& t : h) if (!t.second) return false; return true; }
int main(int c, char** v) { int N = atoi(v[1]); S.resize(N + 1); VV A, A2; S[2].k = {0}; S[2].b = {15};
  for (int m = 3; m <= N; m++) { Ln x; x.m = m; int cls[16]; iota(cls, cls + 16, 0); auto& T = S[m]; gen(m, m - 1, x, cls, T.k); sort(T.k.begin(), T.k.end()); T.b.assign(T.k.size(), 0); long n[4] = {0};
    for (size_t i = 0; i < T.k.size(); i++) { Ln L = unkey(T.k[i], m); adj(L, A); Pe P = peels(L, A); int b = 0; for (auto& t : P.one) b |= t[1]; for (auto& t : P.two) b |= t[2]; T.b[i] = b; for (int j = 0; j < 4; j++) n[j] += b >> j & 1; }
    printf("m=%d graceful lines %zu buildable with slot 0 pinned T %ld N %ld B %ld A %ld\n", m, T.k.size(), n[0], n[1], n[2], n[3]); fflush(stdout); }
  // item 1: per rooted tree: line exists, universal line exists, LAST for each non-spare leaf orbit
  puts("\nITEM 1. rooted trees with j>=2 spares; missing universal line in class T N B A; (A) missing LAST for a non-spare leaf; (A) universal line on which also a spare peels last missing; par but not orb");
  for (int m = 4; m <= N; m++) { struct R { int u = 0, sp = 0, j = 0; string t; set<int> o, h; }; map<int, R> Q; long bad = 0;
    for (size_t i = 0; i < S[m].k.size(); i++) if (S[m].b[i] & 8) { Ln L = unkey(S[m].k[i], m); adj(L, A); int j = 0, sm = 0; for (int y : A[0]) if (A[y].size() == 1) j++, sm |= 1 << y; if (j < 2) continue; int l0[16] = {0}; Pe P = peels(L, A); auto& r = Q[canon(A, 0, -1, l0)]; if (r.t.empty()) r.t = str(A, 0, -1, l0), r.j = j;
        for (int b = 0; b < 4; b++) if (S[m].b[i] >> b & 1) { int g = served(P, 1 << b); bool u = universal(A, P, g); if (u) r.u |= 1 << b; if (!u && paruni(A, P, g)) bad++; if (b == 3 && u && (g & sm)) r.sp = 1; if (b == 3) for (int y : P.lf) if (A[y][0]) { int k = orb(A, y); r.o.insert(k); if (g >> y & 1) r.h.insert(k); } } }
    long mi[4] = {0}, la = 0, sp = 0; string ex, es; for (auto& q : Q) { for (int b = 0; b < 4; b++) mi[b] += !(q.second.u >> b & 1); if (q.second.o.size() != q.second.h.size()) la++; if (!(q.second.u >> 3 & 1)) ex = q.second.t; if (!q.second.sp) { sp++; if (es.empty() || q.second.t < es) es = q.second.t; } }
    printf("m=%d trees %zu missing %ld %ld %ld %ld  LAST missing %ld  spare-too missing %ld %s  par-not-orb %ld\n", m, Q.size(), mi[0], mi[1], mi[2], mi[3], la, sp, es.c_str(), bad); fflush(stdout); }
  // item 3: sibling lemma
  puts("\nITEM 3. static: all graceful lines L, all y alone. viol: L+ not graceful / y,y2 not alone / l alone iff / pair iff / true pair stays true ; buildable: viol(L+ , L+ - l, L+ - pair) per class; pair class drops N,B");
  long cx = 0; for (int m = 3; m < N; m++) { long st = 0, V[6] = {0}, bv = 0, npr = 0, prk = 0, drop[2] = {0}, newp = 0; long us = 0, ucond = 0, ucbad = 0, ukeep = 0, rcond = 0, rbad = 0, ps = 0, pk = 0, psb = 0, pkb = 0; map<int, int> tw, twb; map<int, string> nm; string ce;
    for (size_t i = 0; i < S[m].k.size(); i++) { Ln L = unkey(S[m].k[i], m), z, q, r; adj(L, A); Pe P = peels(L, A); int BL = S[m].b[i]; int l0[16] = {0}; int j = 0; for (int y : A[0]) j += A[y].size() == 1; int g = served(P, 8); bool uni = (BL & 8) && universal(A, P, g), parb = (BL & 8) && paruni(A, P, g); int sg = P.sone; for (auto& t : P.stwo) sg |= 1 << t.first | 1 << t.second; bool pars = (BL & 8) && paruni(A, P, sg);
      if (j == 2 && (BL & 8)) for (int y : P.lf) if (A[y][0]) { int lw[16] = {0}; lw[A[y][0]] = 1; int k = canon(A, 0, -1, lw); tw[k]; twb[k]; if (nm[k].empty()) nm[k] = str(A, 0, -1, lw); }
      for (int y : P.lf) if (P.sone >> y & 1) { int w = A[y][0], h = y > w ? y + 1 : y; st++; if (!add(L, h, w, z)) { V[0]++; continue; } auto up = [&](int s) { return s + (s >= h); }; adj(z, A2); int bz = S[m + 1].bits(key(z)); if (BL & ~bz) bv++;
        if (!rem(z, 1 << h, q) || key(q) != key(L) || !rem(z, 1 << up(y), q) || key(q) != key(L)) V[1]++;
        for (int l : P.lf) if (l != y) { bool a = P.sone >> l & 1, b = rem(z, 1 << up(l), q); if (a && !b) V[2]++; if (b && !a) V[3]++; if (a && b) { rem(L, 1 << l, r); if (S[m - 1].bits(key(r)) & ~S[m].bits(key(q))) bv++; } }
        bool cond = true; int okp = 0; for (auto& t : P.one) okp |= 1 << t[0]; set<pair<int, int>> sp(P.stwo.begin(), P.stwo.end());
        for (auto& t : P.stwo) { npr++; int M = 1 << t.first | 1 << t.second, M2 = 1 << up(t.first) | 1 << up(t.second); rem(L, M, r); int y1 = y - __builtin_popcount(M & ((1 << y) - 1)); Ln rr; bool al = r.m > 2 ? rem(r, 1 << y1, rr) : true, sv = rem(z, M2, q); if (al != sv) V[4]++; if (sv && (rem(z, 1 << up(t.first), rr) || rem(z, 1 << up(t.second), rr))) V[5]++;
          if (sv) { prk++; if (S[m - 2].bits(key(r)) & ~S[m - 1].bits(key(q))) bv++; int b1 = pairbits(L, t.first, t.second), b2 = pairbits(z, up(t.first), up(t.second)); if (b1 & ~b2 & 2) { if (!cx++) printf("first pair that leaves class N: L %s pair %d %d, y %d on %d\n", show(L).c_str(), t.first, t.second, y, w); drop[0]++; } if (b1 & ~b2 & 4) drop[1]++; } bool bl = S[m - 2].bits(key(r)) & 8; if (bl && !al) cond = false; if (bl && al) okp |= M; }
        Pe P2; bool have2 = false; auto get2 = [&]() -> Pe& { if (!have2) P2 = peels(z, A2), have2 = true; return P2; };
        if (!w) continue;
        if (uni && j >= 2) { us++; Pe& R = get2(); bool u2 = universal(A2, R, served(R, 8)); ukeep += u2; if (cond) { ucond++; if (!u2) { ucbad++; if (ce.empty()) { int ly[16] = {0}; ly[y] = 1; ce = str(A, 0, -1, ly) + "  L: " + show(L); } } } if (universal(A, P, okp, w)) { rcond++; if (!u2) rbad++; } }
        int lw[16] = {0}; lw[w] = 1; if (pars) { ps++; Pe& R = get2(); int s2 = R.sone; for (auto& t : R.stwo) s2 |= 1 << t.first | 1 << t.second; if (paruni(A2, R, s2)) { pk++; if (j == 2) tw[canon(A, 0, -1, lw)] = 1; } }
        if (parb) { psb++; Pe& R = get2(); if (paruni(A2, R, served(R, 8))) { pkb++; if (j == 2) twb[canon(A, 0, -1, lw)] = 1; } } } }
    long t1 = 0, t2 = 0; string miss; for (auto& q : tw) { t1 += q.second; if (!twb[q.first]) miss += " " + nm[q.first]; } for (auto& q : twb) t2 += q.second;
    printf("m=%d steps %ld viol %ld %ld %ld %ld ; pairs %ld iff-viol %ld survive %ld untrue %ld ; buildable viol %ld ; pair class drops N %ld B %ld\n", m, st, V[0], V[1], V[2], V[3], npr, V[4], prk, V[5], bv, drop[0], drop[1]);
    printf("     universal L, j>=2: steps %ld kept %ld ; pair condition holds %ld of which L+ NOT universal %ld ; repaired condition holds %ld, L+ not universal %ld   first bad: %s\n", us, ukeep, ucond, ucbad, rcond, rbad, ce.c_str());
    printf("     par steps static %ld kept %ld ; buildable %ld kept %ld ; j=2 (T,w) %zu with step static %ld buildable %ld\n", ps, pk, psb, pkb, tw.size(), t1, t2); fflush(stdout); }
}
