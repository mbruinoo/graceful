// throatB.cpp: referee B on src/bareleaf/WRITEUP.md sections 2 and 3.  Shares no code with src/bareleaf.
// Lists every graceful tree line on m = 2..N dots (longest bracket first, no loops); v = slot 0.  Buildable, per class T N B A, is
// decided by peeling, from small to large.  A line is a sorted list of brackets (a,b); key = left slots, 4 bits per length.
// usage: ./throatB N
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <string>
#include <map>
#include <set>
#include <algorithm>
#include <unordered_map>
using namespace std; typedef unsigned long long K;
struct Ln { int m; int a[16]; };                       // a[d] = left slot of the bracket of length d
K key(const Ln& x) { K k = 0; for (int d = 1; d < x.m; d++) k |= (K)x.a[d] << 4 * (d - 1); return k; }
vector<unordered_map<K, int>> tab;                    // graceful lines -> class bits T1 N2 B4 A8
int N;
string pic(const Ln& x) { string s; for (int d = x.m - 1; d; d--) s += to_string(x.a[d]) + "-" + to_string(x.a[d] + d) + " "; return s; }
struct Adj { int deg[16], nb[16][16]; Adj(const Ln& x) { for (int i = 0; i < x.m; i++) deg[i] = 0; for (int d = 1; d < x.m; d++) { int p = x.a[d], q = p + d; nb[p][deg[p]++] = q; nb[q][deg[q]++] = p; } } };
// counts of each length after taking dots in mask out; true if graceful, result in y
bool take(const Ln& x, int mask, Ln& y, int* cnt = 0) { int c[16] = {0}, up[16], r = 0; for (int s = 0; s < x.m; s++) { up[s] = s - r; r += mask >> s & 1; } y.m = x.m - r;
  for (int d = 1; d < x.m; d++) { int p = x.a[d], q = p + d; if ((mask >> p | mask >> q) & 1) continue; int l = up[q] - up[p]; c[l]++; y.a[l] = up[p]; }
  bool ok = true; for (int l = 1; l < y.m; l++) ok &= c[l] == 1; if (cnt) copy(c, c + 16, cnt); return ok; }
int look(const Ln& y) { if (y.m == 1) return 0; auto& t = tab[y.m]; auto i = t.find(key(y)); if (i == t.end()) { puts("LOOKUP FAILED"); exit(1); } return i->second; }
int len(const Ln& x, int s, const Adj& A) { return abs(s - A.nb[s][0]); }
// class bits in which the true pair p,q is a legal move (0 if not a true pair), rest graceful
int pairbits(const Ln& x, int p, int q, const Adj& A, Ln& r) { Ln t; int c[16]; if (!take(x, 1 << p | 1 << q, r)) return 0; int bits = 8;
  for (int o = 0; o < 2; o++) { int out = o ? p : q, in = o ? q : p; if (take(x, 1 << out, t, c)) return 0; int D = 0, M = 0, bad = 0; for (int l = 1; l < t.m; l++) { if (c[l] == 1) continue; if (c[l] == 2 && !D) D = l; else if (!c[l] && !M) M = l; else bad = 1; }
    if (bad || !D || !M) continue; bits |= 4; int w = A.nb[in][0]; int li = len(x, in, A) - (min(in, w) < out && out < max(in, w)); if (M == D + 1 && li == D && len(x, out, A) == D + 2) bits |= 2; }
  return bits; }
struct Peel { int one = 0; int last[4] = {0}; int build = 0; map<pair<int,int>, pair<int,int>> pr; /* true pair -> (legal bits, bits of rest) */ map<int,int> sb; set<pair<int,int>> weak; };
Peel peels(const Ln& x) { Peel P; Adj A(x); Ln r; vector<int> lf; for (int s = 1; s < x.m; s++) if (A.deg[s] == 1) lf.push_back(s);
  for (int l : lf) if (take(x, 1 << l, r)) { P.one |= 1 << l; int b = r.m == 1 ? 15 : look(r); P.sb[l] = b; P.build |= b; for (int c = 0; c < 4; c++) if (b >> c & 1) P.last[c] |= 1 << l; }
  if (x.m >= 4) for (size_t i = 0; i < lf.size(); i++) for (size_t j = i + 1; j < lf.size(); j++) { int p = lf[i], q = lf[j]; if (!take(x, 1 << p | 1 << q, r)) continue; P.weak.insert({p, q}); int b = pairbits(x, p, q, A, r); if (!b) continue; int rb = look(r); P.pr[{p, q}] = {b, rb}; int g = b & rb; P.build |= g; for (int c = 0; c < 4; c++) if (g >> c & 1) P.last[c] |= 1 << p | 1 << q; }
  return P; }
string form(const Ln& x, const Adj& A, int s, int p, int l, int w) { vector<string> k; for (int i = 0; i < A.deg[s]; i++) if (A.nb[s][i] != p) k.push_back(form(x, A, A.nb[s][i], s, l, w)); sort(k.begin(), k.end()); string r = "("; if (s == l) r += "y"; if (s == w) r += "w"; for (auto& z : k) r += z; return r + ")"; }
// every orbit of non-spare leaves (symmetries fix v, and w if w >= 0) has a member in set g
bool uni(const Ln& x, int g, int w) { Adj A(x); set<string> need, have; for (int s = 1; s < x.m; s++) if (A.deg[s] == 1 && A.nb[s][0]) { string f = form(x, A, 0, -1, s, w); need.insert(f); if (g >> s & 1) have.insert(f); } return need == have; }
// every dot u != v with a leaf other than ex has one other than ex in g
bool parU(const Ln& x, int g, int ex) { Adj A(x); int need = 0, have = 0; for (int s = 1; s < x.m; s++) if (s != ex && A.deg[s] == 1 && A.nb[s][0]) { need |= 1 << A.nb[s][0]; if (g >> s & 1) have |= 1 << A.nb[s][0]; } return need == have; }
int throat(const Ln& x) { int g = x.a[1] + 1; for (int d = 1; d < x.m; d++) if (!(x.a[d] < g && g <= x.a[d] + d)) return -1; return g; }
Ln put(const Ln& x, int g, int w) { Ln y; y.m = x.m + 1; for (int d = 1; d < x.m; d++) y.a[d + 1] = x.a[d]; y.a[1] = w == g ? g : g - 1; return y; }   // w = g-1 or g, new dot on slot g
int spares(const Ln& x) { Adj A(x); int j = 0; for (int s = 1; s < x.m; s++) j += A.deg[s] == 1 && A.nb[s][0] == 0; return j; }
map<string, pair<long, string>> cnt; void hit(const string& s, const string& e = "") { auto& c = cnt[s]; if (!c.first++) c.second = e; }
void survival(const Ln& x) { Adj A(x); Ln z, t; for (int y = 0; y < x.m; y++) if (A.deg[y] == 1 && x.m >= 3 && take(x, 1 << y, z)) { int w = A.nb[y][0]; for (int l = 0; l < x.m; l++) if (l != y && A.deg[l] == 1) { int u = A.nb[l][0];
    bool before = take(z, 1 << (l - (l > y)), t), after = take(x, 1 << l, t); bool gl = min(l, u) < y && y < max(l, u), ly = min(y, w) < l && l < max(y, w);
    hit("S cases (y in, any other leaf l)"); if (before) { hit("S l peeled alone before"); if (after) hit("S ... and still does"); if (after != (gl != ly)) hit("S VIOLATION rule", pic(x)); if (gl && ly) hit("S both hold"); if (!gl && !ly) hit("S neither holds"); }
    if (!before && after) hit("S VIOLATION l gained a peel", pic(x));
    if (before && after && z.m >= 3 && y && l) { Ln p, q; take(z, 1 << (l - (l > y)), p); take(x, 1 << l, q); int bp = p.m == 1 ? 15 : look(p), bq = look(q); hit("S buildable rest compared"); if (bp & ~bq) hit("S VIOLATION rest was buildable, is not after", pic(x)); } } } }
// throat step x -> x+ ; returns new line
void step(const Ln& x, const Peel& P, int g, int w) { Ln y = put(x, g, w), t; auto up = [&](int s) { return s + (s >= g); }; Adj A(x); int W = up(w); string e = pic(x) + "| throat before slot " + to_string(g) + ", w on " + to_string(w); hit("T steps, all graceful lines, w = v allowed");
  if (!tab[y.m].count(key(y))) { hit("T VIOLATION not graceful", e); return; } int g2 = throat(y); if (g2 < 0 || !((g2 - 1 == min(W, g)) && g2 == max(W, g))) hit("T VIOLATION throat not between w and y", e);
  if (w && A.deg[w] == 1 && !(P.one >> w & 1)) hit("T VIOLATION leaf w does not peel alone", e);
  Peel Q = peels(y); if (!(Q.one >> g & 1)) hit("T VIOLATION y does not peel", e); int bx = look(x), by = look(y); if (bx != by) hit("T buildable classes of L and L+ differ", e); if (bx & ~by) hit("T VIOLATION buildable lost", e);
  for (int s = 1; s < x.m; s++) if (s != w && A.deg[s] == 1) { bool o = P.one >> s & 1, n = Q.one >> up(s) & 1; hit("T single leaves compared"); if (o != n) hit("T VIOLATION single changed", e); if (o && (P.sb.at(s) & ~Q.sb.at(up(s)))) hit("T VIOLATION single: rest no longer buildable", e); }
  for (auto& p : P.weak) if (p.first != w && p.second != w && !Q.weak.count({up(p.first), up(p.second)})) hit("T VIOLATION weak pair lost", e);
  for (auto& p : P.pr) { int a = p.first.first, b = p.first.second; if (a == w || b == w) { hit("T VIOLATION w in a true pair", e); continue; } hit("T true pairs compared"); auto i = Q.pr.find({up(a), up(b)}); if (i == Q.pr.end()) { hit("T VIOLATION true pair lost", e); continue; } if (i->second.first != p.second.first) hit("T VIOLATION class of the pair move changed", e); if (p.second.second & ~i->second.second) hit("T VIOLATION pair: rest no longer buildable", e); }
  for (auto& p : Q.pr) { int a = p.first.first, b = p.first.second; if (a == g || b == g) { hit("T VIOLATION y in a true pair", e); continue; } if (!P.pr.count({a - (a > g), b - (b > g)})) hit("T VIOLATION new true pair", e); }
  if (!w || x.m < 3) return; const char* cn[4] = {"T", "N", "B", "A"}; for (int c = 0; c < 4; c++) if (bx >> c & 1) { string s = string("U class ") + cn[c] + ": "; int G = P.last[c], H = Q.last[c]; bool u = uni(x, G, -1), ur = uni(x, G, w), pu = parU(x, G, -1), pr = parU(x, G, w), un = uni(y, H, -1), pn = parU(y, H, -1); int j = spares(x);
      if (u && c == 3) { int G2 = Q.one; for (auto& p : Q.pr) G2 |= 1 << p.first.first | 1 << p.first.second; bool wk = uni(y, G2, -1); hit(string("U class A, L+ judged by graceful rests only (as throat.cpp does): ") + (wk ? "stays" : "lost")); if (wk && !un) hit("U class A, L+ universal by graceful rests, not by buildable ones", e); }
      if (u) { hit(s + "steps from universal"); hit(s + (un ? "  stays universal" : "  universal lost"), e); if (!un && j >= 2) hit(s + "  universal lost, j >= 2", e); if (!un && ur) hit("U VIOLATION universal relative to w, lost", e); if (un && !ur) hit(s + "  not universal relative to w, yet kept", e); }
      if (ur) { hit(s + "steps from universal relative to w"); if (!uni(y, H, up(w)) || !uni(y, H, g)) hit("U VIOLATION relative form lost", e); }
      if (pu) { hit(s + "steps from par-universal"); hit(s + (pn ? "  stays par-universal" : "  par-universal lost"), e); if (!pn && j >= 2) hit(s + "  par-universal lost, j >= 2", e); if (pn != pr) hit("U par: kept differs from 'every dot with a leaf other than w has one that peels last'", e); if (!pn && !(P.last[c] >> w & 1)) hit("U VIOLATION par lost though w is not a peeling leaf", e); } } }
// corollary, end to end: from L universal relative to w, all words up to N dots; the dot to hang on is kept explicitly
void cat(const Ln& x, int w, int S0) { if (x.m == N) return; int g = throat(x); if (g < 0 || (w != g && w != g - 1)) { hit("C VIOLATION throat not beside the spine dot"); return; } Ln y = put(x, g, w); Peel Q = peels(y); hit("C lines reached by hanging a caterpillar"); if (!(look(y) & 8) || !uni(y, Q.last[3], -1)) hit("C VIOLATION not universal in class A", pic(y));
  cat(y, w + (w >= g), S0); cat(y, g, S0); }   // stay on w (y is a leaf), or move to y (y is the successor)
template <class F> void lines(int m, F f) { Ln x; x.m = m; struct R { int c[16]; } r0; for (int i = 0; i < 16; i++) r0.c[i] = i; auto go = [&](auto&& self, int d, const R& r) -> void { if (!d) { f(x); return; } for (int a = 0; a + d < m; a++) { int p = r.c[a], q = r.c[a + d]; if (p == q) continue; R s = r; for (int i = 0; i < m; i++) if (s.c[i] == q) s.c[i] = p; x.a[d] = a; self(self, d - 1, s); } }; go(go, m - 1, r0); }
int main(int c, char** v) { N = atoi(v[1]); tab.resize(N + 1); Ln e; e.m = 2; e.a[1] = 0; tab[2][key(e)] = 15;
  for (int m = 3; m <= N; m++) { long b[4] = {0}; lines(m, [&](const Ln& x) { int B = peels(x).build; for (int i = 0; i < 4; i++) b[i] += B >> i & 1; tab[m][key(x)] = B; survival(x); }); printf("m=%d graceful lines %zu buildable T %ld N %ld B %ld A %ld\n", m, tab[m].size(), b[0], b[1], b[2], b[3]); fflush(stdout); }
  for (int m = 2; m < N; m++) { long th = 0; lines(m, [&](const Ln& x) { int g = throat(x); if (g < 0) return; th++; Peel P = peels(x); for (int w : {g - 1, g}) { step(x, P, g, w); if (w && m <= N - 1 && (look(x) & 8) && uni(x, P.last[3], w)) cat(x, w, m); } }); printf("m=%d lines with a throat %ld\n", m, th); }
  int bad = 0; for (auto& p : cnt) { printf("%-70s %ld", p.first.c_str(), p.second.first); if (p.second.second.size()) printf("   first: %s", p.second.second.c_str()); puts(""); bad += p.first.find("VIOL") != string::npos; } printf("kinds of violation: %d\n", bad); }
