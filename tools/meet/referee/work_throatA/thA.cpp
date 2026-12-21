// thA.cpp: referee A's own check of the survival rule and the throat lemma (src/bareleaf/WRITEUP.md, sections 2 and 3). Shares no code with src/bareleaf.
// Every graceful tree line on 2..N dots is listed (longest bracket first). Buildable, per class T, N, B, A, is decided by taking leaves off, slot 0 kept.
// usage: ./thA N      survival inserts and throat steps start from lines of up to N-1 dots, so results have up to N dots (N <= 13)
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64;
struct Ln { int m = 0; vector<array<int,2>> e; };                    // e = brackets, left end first
static u64 key(const Ln& L) { u64 k = L.m; vector<int> a(L.m); for (auto& b : L.e) a[b[1] - b[0]] = b[0]; for (int d = 1; d < L.m; d++) k = k << 4 | a[d]; return k; }
static bool graceful(const Ln& L) { vector<int> u(L.m + 1); for (auto& b : L.e) { int d = b[1] - b[0]; if (d < 1 || d >= L.m || u[d]++) return false; } return (int)L.e.size() == L.m - 1; }
static Ln del(const Ln& L, vector<int> S) { Ln R; auto f = [&](int s) { int c = 0; for (int q : S) c += q < s; return s - c; }; R.m = L.m - S.size();
  for (auto& b : L.e) { bool in = false; for (int q : S) in |= b[0] == q || b[1] == q; if (!in) R.e.push_back({f(b[0]), f(b[1])}); } return R; }
static Ln ins(const Ln& L, int g, int w) { Ln R; R.m = L.m + 1; auto f = [&](int s) { return s + (s >= g); }; for (auto& b : L.e) R.e.push_back({f(b[0]), f(b[1])}); w = f(w); R.e.push_back({min(g, w), max(g, w)}); return R; }
static vector<int> degs(const Ln& L) { vector<int> d(L.m); for (auto& b : L.e) d[b[0]]++, d[b[1]]++; return d; }
static int par(const Ln& L, int y) { for (auto& b : L.e) { if (b[0] == y) return b[1]; if (b[1] == y) return b[0]; } return -1; }
static int len(const Ln& L, int y) { return abs(par(L, y) - y); }
static vector<int> leaves(const Ln& L) { auto d = degs(L); vector<int> r; for (int s = 1; s < L.m; s++) if (d[s] == 1) r.push_back(s); return r; }   // v on slot 0 left out
// classes of a pair p, q: 0 = not a true pair; bit 3 = A, bit 2 = B, bit 1 = N
static int pairbits(const Ln& L, int p, int q) { if (L.m < 4 || par(L, p) == q) return 0; if (graceful(del(L, {p})) || graceful(del(L, {q})) || !graceful(del(L, {p, q}))) return 0; int bits = 8;
  for (int o = 0; o < 2; o++) { int first = o ? p : q, second = o ? q : p; Ln H = del(L, {second}); vector<int> c(L.m + 1); for (auto& b : H.e) c[b[1] - b[0]]++; int D = 0, M = 0, bad = 0;
    for (int l = 1; l < L.m; l++) { int want = l <= H.m - 1; if (c[l] == want) continue; if (c[l] == 2 && want && !D) D = l; else if (c[l] == 0 && !M) M = l; else bad = 1; }
    if (bad || !D || !M) continue; bits |= 4; int f = first - (first > second); if (M == D + 1 && len(H, f) == D && len(L, second) == D + 2) bits |= 2; } return bits; }
static unordered_map<u64, int> BU;                                   // key -> class bits T1 N2 B4 A8
static int bu(const Ln& L) { auto i = BU.find(key(L)); return i == BU.end() ? 0 : i->second; }
struct Peel { vector<int> one; map<int,int> single; map<pair<int,int>,int> pr; vector<int> last; };    // single: slot -> class bits of the rest, for leaves whose removal is graceful
static Peel peels(const Ln& L) { Peel P; P.last.assign(L.m, 0); auto lf = leaves(L); for (int y : lf) { Ln R = del(L, {y}); if (graceful(R)) { P.single[y] = bu(R); P.last[y] |= bu(R); } }
  for (size_t i = 0; i < lf.size(); i++) for (size_t j = i + 1; j < lf.size(); j++) { int p = lf[i], q = lf[j]; if (P.single.count(p) || P.single.count(q)) continue; int b = pairbits(L, p, q); if (!b) continue; int r = b & bu(del(L, {p, q})); P.pr[{p, q}] = b | r << 4; P.last[p] |= r; P.last[q] |= r; } return P; }
static string canon(const vector<vector<int>>& A, int c, int p, const map<int,char>& mk) { vector<string> k; for (int y : A[c]) if (y != p) k.push_back(canon(A, y, c, mk)); sort(k.begin(), k.end()); string s = "("; auto i = mk.find(c); if (i != mk.end()) s += i->second; for (auto& x : k) s += x; return s + ")"; }
static vector<vector<int>> adj(const Ln& L) { vector<vector<int>> A(L.m); for (auto& b : L.e) A[b[0]].push_back(b[1]), A[b[1]].push_back(b[0]); return A; }
// is every orbit of non-spare leaves (symmetries fixing v, and w if w >= 0) served in class bit c?  leaf w itself is skipped when w >= 0 and skipw
static bool univ(const Ln& L, const Peel& P, int c, int w = -1, bool skipw = false) { auto A = adj(L); set<string> need, have; for (int y : leaves(L)) { if (A[y][0] == 0 || (skipw && y == w)) continue; map<int,char> mk; mk[y] = '*'; if (w >= 0) mk[w] = w == y ? '#' : 'w'; string s = canon(A, 0, -1, mk); need.insert(s); if (P.last[y] & c) have.insert(s); } return need == have; }
static bool paru(const Ln& L, const Peel& P, int c) { auto A = adj(L); map<int,bool> ok; for (int y : leaves(L)) if (A[y][0] != 0) ok[A[y][0]] |= !!(P.last[y] & c); for (auto& x : ok) if (!x.second) return false; return true; }
static string show(const Ln& L) { auto e = L.e; sort(e.begin(), e.end(), [](auto& a, auto& b) { return a[1] - a[0] > b[1] - b[0]; }); string s; for (auto& b : e) s += to_string(b[0]) + "-" + to_string(b[1]) + " "; return s; }
static int spares(const Ln& L) { int j = 0; for (int y : leaves(L)) j += par(L, y) == 0; return j; }
static void rec(Ln& L, int d, vector<int>& r, const function<void(const Ln&)>& f) { if (!d) { f(L); return; } for (int a = 0; a + d < L.m; a++) { if (r[a] == r[a + d]) continue; auto s = r; int x = r[a], y = r[a + d]; for (int& z : s) if (z == y) z = x; L.e.push_back({a, a + d}); rec(L, d - 1, s, f); L.e.pop_back(); } }
static map<string, long> C; static map<string, string> EX; static void hit(const string& k, const Ln& L, const string& note = "") { if (!C[k]++) EX[k] = to_string(L.m) + " dots: " + show(L) + note; }
int main(int c, char** v) { int N = atoi(v[1]); const char* cn[4] = {"T", "N", "B", "A"};
  { Ln one; one.m = 1; BU[key(one)] = 15; }
  vector<vector<Ln>> all(N + 1);
  for (int m = 2; m <= N; m++) { Ln L; L.m = m; vector<int> r(m); iota(r.begin(), r.end(), 0); long cnt = 0, ba = 0; rec(L, m - 1, r, [&](const Ln& X) { cnt++; int b = m == 2 ? 15 : 0; if (m > 2) for (int x : peels(X).last) b |= x; BU[key(X)] = b; ba += b >> 3 & 1; if (m < N) all[m].push_back(X); }); printf("m=%d graceful tree lines %ld buildable in A %ld\n", m, cnt, ba); fflush(stdout); }
  for (int m = 2; m < N; m++) for (auto& L : all[m]) {
    auto dg = degs(L); int thr = -1; for (int g = 1; g < m; g++) { bool a = true; for (auto& b : L.e) a &= b[0] < g && g <= b[1]; if (a) { if (thr >= 0) hit("BAD two throats", L); thr = g; } }
    vector<int> before(m); for (int l = 0; l < m; l++) if (dg[l] == 1) before[l] = graceful(del(L, {l}));      // slot 0 included here
    for (int g = 0; g <= m; g++) for (int w = 0; w < m; w++) { Ln P = ins(L, g, w); if (!graceful(P)) continue; C["inserts"]++; int W = w + (w >= g), lo = min(g, W), hi = max(g, W);
      for (int l = 0; l < m; l++) if (dg[l] == 1) { int q = l + (l >= g), z = par(L, l), lb = min(l, z), rb = max(l, z); bool under = lb < g && g <= rb, cov = lo < q && q < hi; if (l == w) { C["leaf l = w, skipped"]++; continue; }
        Ln Q = del(P, {q}); bool after = graceful(Q); if (before[l]) { C["survival cases"]++; C[after ? "  still peels" : "  spoiled"]++; if (after != (under != cov)) hit("BAD survival rule", L); } else { C["leaves that did not peel"]++; if (after) hit("BAD a leaf that did not peel now peels", L); }
        if (l && g && m >= 3) { int b0 = before[l] ? bu(del(L, {l})) : 0, b1 = after ? bu(Q) : 0; if (after && (b0 & ~b1)) hit("BAD buildable rest lost", L); if (after && (b1 & ~b0 & 8)) hit("note: rest buildable in A only after the insert", L, " g=" + to_string(g) + " w=" + to_string(w) + " l=" + to_string(l)); } } }
    if (thr < 0) continue; int g = thr; C["throat lines"]++; Peel P = peels(L); int bl = bu(L); int j = spares(L);
    for (int w : {g - 1, g}) { Ln X = ins(L, g, w); auto up = [&](int s) { return s + (s >= g); }; C["throat steps"]++; if (!graceful(X)) { hit("BAD throat insert", L); continue; } Peel R = peels(X); int bx = bu(X);
      if (!R.single.count(g)) hit("BAD y does not peel", L); if (bl & ~bx) hit("BAD X not buildable", L); if ((bl & 8) && !(bx & 8)) hit("BAD", L);
      for (int g2 : {min(g, up(w)) + 1}) for (auto& b : X.e) if (!(b[0] < g2 && g2 <= b[1])) hit("BAD no throat between w and y", L);
      for (auto& s : P.single) if (s.first != w) { auto i = R.single.find(up(s.first)); C["throat: single peels"]++; if (i == R.single.end() || (s.second & ~i->second)) hit("BAD throat single", L); }
      for (auto& s : P.pr) { int p = s.first.first, q = s.first.second; if (p == w || q == w) { hit("BAD w in a true pair", L); continue; } C["throat: true pairs"]++; auto i = R.pr.find({up(p), up(q)}); if (i == R.pr.end()) { hit("BAD throat pair", L); continue; } if ((s.second & 15) != (i->second & 15)) hit("BAD pair changes class", L); if ((s.second >> 4) & ~(i->second >> 4)) hit("BAD pair, buildable", L); }
      for (auto& s : R.single) if (s.first != g && !P.single.count(s.first - (s.first > g))) hit("BAD new single", L);
      if (R.pr.size() != P.pr.size()) hit("BAD number of pairs", L);
      if (!w) continue; bool wl = dg[w] == 1; if (wl && !P.single.count(w)) hit("BAD leaf w does not peel alone", L); if (wl && P.single.count(w) && (bl & 8) && !(P.single[w] & 8)) hit("note: w peels, rest not buildable in A", L);
      for (int k = 0; k < 4; k++) { int cb = 1 << k; if (!(bl & cb)) continue; string s = string(cn[k]) + ": "; string nt = " w=" + to_string(w);
        for (int J = 0; J < 2; J++) { if (J && j < 2) continue; string t = s + (J ? "(2+ spares) " : "");
          if (univ(L, P, cb)) { C[t + "universal steps"]++; if (!univ(X, R, cb)) { hit(t + "universal LOST", L, nt); if (k == 3) { Peel G = R; for (auto& z : R.single) G.last[z.first] = 15; for (auto& z : R.pr) G.last[z.first.first] = G.last[z.first.second] = 15; if (univ(X, G, cb)) hit(t + "  of these, kept if graceful rests are enough", L, nt); } } }
          if (paru(L, P, cb)) { C[t + "par-universal steps"]++; if (!paru(X, R, cb)) { hit(t + "par-universal LOST", L, nt); if (!wl) hit("BAD par lost though w is no leaf", L, nt); } if (!J) { bool cond = true; if (wl && par(L, w) != 0) { bool o = false, sv = false; for (int z : leaves(L)) if (z != w && par(L, z) == par(L, w)) o = true, sv |= !!(P.last[z] & cb); cond = !o || sv; } bool kept = paru(X, R, cb); if (cond) { C[s + "par steps with the repaired condition"]++; if (!kept) hit("BAD repaired par form", L, nt); } else if (kept) hit(s + "note: par kept without the condition", L, nt); } if (wl) C[t + "par-universal steps with w a leaf"]++; } }
        if (univ(L, P, cb, w, true)) { C[s + "universal relative to w, steps"]++; if (!univ(X, R, cb, up(w), true) || !univ(X, R, cb, g, true) || !univ(X, R, cb)) hit("BAD relative universality lost", L, nt);
          if (k == 3 && m <= N - 2) for (int T = 2; T <= N - m; T++) for (int wd = 0; wd < 1 << (T - 1); wd++) { Ln Y = L; int cur = w, gg = g; bool ok = true; for (int i = 0; i < T; i++) { Y = ins(Y, gg, cur); int cu = cur + (cur >= gg), nw = gg; if (abs(cu - nw) != 1) ok = false; gg = max(cu, nw); cur = (i < T - 1 && (wd >> i & 1)) ? nw : cu; }
              C["A: caterpillars hung on w"]++; if (!ok || !graceful(Y) || !(bu(Y) & 8) || !univ(Y, peels(Y), 8)) hit("BAD caterpillar", L, nt); } } } } }
  for (auto& x : C) { printf("%-48s %ld", x.first.c_str(), x.second); if (EX.count(x.first)) printf("   first: %s", EX[x.first].c_str()); puts(""); } }
