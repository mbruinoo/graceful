// basemerge N1 N2 S M : the walk of basewin.cpp with beginnings merged, so that no cap is needed.  Tables as in basewin.cpp.  THR=28:7,48:11,... thresholds; MU=8/25/3 with ADAPT=1: thr(n) = max(that, smallest provable), nothing assumed beyond 27 nodes.  ADAPT=1 A0=m smallest provable thresholds from m on.
//   Is every demand (p in {0,1}, q >= thr(n)) of every word of n nodes without 000 met, given A for 18..n-1 nodes and the tables up to S nodes?
//   Beginnings of at most M nodes are kept as they are (exact reachable places).  Longer ones only through: size, side counts, side and last two letters, "has a bare inner node that is never forced".  If they have none, the word itself is kept.
//   A cut settles every ending with a free bare node at once.  The at most 9 other endings (0|00|-) 1^j (0|00|-) are followed separately, letter by letter.
//   A class (n, p, q, sizes) is closed if the walk from one of the two ends has nothing left.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef unsigned U; static int S, LO = -1; static vector<int> TH; static int thr(int m) { if (m < (int)TH.size() && TH[m]) return TH[m]; return m < 48 ? 4 : m < 72 ? 11 : 18; }
static int nn(const string& s) { return s.size() + count(s.begin(), s.end(), '1'); }
struct Sz { int c[2]; }; static Sz sizes(const string& s) { Sz z{{0, 0}}; for (size_t i = 0; i < s.size(); i++) { z.c[i & 1]++; if (s[i] == '1') z.c[!(i & 1)]++; } return z; }
struct Dfs { string w; int L, A[2]; U us[2]; unsigned long long sm; int f; vector<U>* R; bool sat;
  void go(int i, int pl) { int s = i & 1; auto nx = [&]() { if (i == L - 1) { (*R)[f] |= 1u << pl; return; } for (U m = ~us[!s] & ((1u << A[!s]) - 1); m; m &= m - 1) { int b = __builtin_ctz(m); if (sm >> (pl + b) & 1) continue; us[!s] |= 1u << b; sm |= 1ull << (pl + b); go(i + 1, b); us[!s] &= ~(1u << b); sm &= ~(1ull << (pl + b)); } };
    if (w[i] == '1') { for (U m = ~us[!s] & ((1u << A[!s]) - 1); m; m &= m - 1) { int b = __builtin_ctz(m); if (sm >> (pl + b) & 1) continue; us[!s] |= 1u << b; sm |= 1ull << (pl + b); nx(); us[!s] &= ~(1u << b); sm &= ~(1ull << (pl + b)); } } else nx(); }
  void run(const string& x, vector<U>& r) { w = x; L = w.size(); Sz z = sizes(w); A[0] = z.c[0]; A[1] = z.c[1]; r.assign(A[0], 0); R = &r; for (f = 0; f < A[0]; f++) { us[0] = 1u << f; us[1] = 0; sm = 0; go(0, f); } } };
static unordered_map<string, vector<U>> T;
static void words(int n, vector<string>& W) { string s; function<void(int)> g = [&](int r) { if (!r) { W.push_back(s); return; } int k = s.size(); if (!(k > 1 && s[k - 1] == '0' && s[k - 2] == '0')) { s += '0'; g(r - 1); s.pop_back(); } if (r > 1) { s += '1'; g(r - 2); s.pop_back(); } }; g(n); }
// parity rule: excluded if every two-node is known and D is odd
static bool excl(const string& s, int a, int F, int b, int G) { int L = s.size(); if (L == 1) return false; Sz z = sizes(s); int in = 0; for (int i = 1; i + 1 < L; i++) in += s[i] == '0'; int k = 0, D = (z.c[0] - 1) * (z.c[1] - 1) + (s[0] == '1') * a + (s[L - 1] == '1') * b; bool l1 = L > 2 && s[0] == '0' && s[1] == '0' && (a == 0 || a == F - 1), l2 = L > 2 && s[L - 1] == '0' && s[L - 2] == '0' && (b == 0 || b == G - 1);
  if (l1 && l2 && L == 3) return false; if (l1) k++, D += a ? z.c[1] - 1 : 0; if (l2) k++, D += b ? z.c[(L - 2) & 1] - 1 : 0; return in == k && (D & 1); }
static inline bool form(int m, int a, int F, int b, int G) { int t = thr(m); return (a <= 1 && b >= t) || (b <= 1 && a >= t) || (F - 1 - a <= 1 && G - 1 - b >= t) || (G - 1 - b <= 1 && F - 1 - a >= t); }
static bool piece(const string& s, int m, int a, int F, int b, int G) { if (a < 0 || b < 0 || a >= F || b >= G) return false; if (m <= S) return T.at(s)[a] >> b & 1; if (m < 18 || !form(m, a, F, b, G)) return false; if ((s.size() & 1) && a == b) return false; return !excl(s, a, F, b, G); }
// one cut of a whole word, x outside, or (complement) y outside
static bool whole1(const string& w, int n, int a, int F, int b, int G) { int L = w.size(), c[2] = {0, 0}, ls = (L - 1) & 1, tot[2]; tot[0] = F; tot[ls] = G; tot[1] = ls ? G : n - F; if (!ls) tot[1] = n - F; for (int k = 0; k + 1 < L; k++) { c[k & 1]++; if (w[k] == '1') c[!(k & 1)]++; int m = c[0] + c[1], P = c[k & 1], us = !(k & 1), Q = tot[us] - c[us]; if (a >= c[0] || b < c[ls]) continue; string x = w.substr(0, k + 1), y = w.substr(k + 1);
    for (int d = 0; d < min(P, Q); d++) if (piece(x, m, a, c[0], P - 1 - d, P) && piece(y, n - m, d, Q, b - c[ls], tot[ls] - c[ls])) return true; } return false; }
static bool whole(const string& w, int n, int a, int F, int b, int G) { return whole1(w, n, a, F, b, G) || whole1(w, n, F - 1 - a, F, G - 1 - b, G); }
static bool whole1r(const string& w, int n, int a, int F, int b, int G);
// places of the last node of a KNOWN beginning x (first node on a), reachable by cuts of x into table pieces, plus what A gives
typedef unsigned __int128 UL; struct St { int m, c0, c1; UL R; };
static UL reach(const string& x, int m, int a, int c0, int c1, const vector<St>& V) { // V[j] = state after j+1 steps, j+1 < x.size()
  if (a >= c0) return 0; int k = x.size() - 1; int G = (k & 1) ? c1 : c0; if (m <= S) return T.at(x)[a]; UL R = 0; if (m >= 18) for (int b = 0; b < G; b++) if (piece(x, m, a, c0, b, G)) R |= (UL)1 << b;
  for (int j = k - 1; j >= 0; j--) { const St& v = V[j]; if (m - v.m > S) break; if (!v.R) continue; const auto& t = T.at(x.substr(j + 1)); int P = (j & 1) ? v.c1 : v.c0, sh = (k & 1) ? v.c1 : v.c0; for (int d = 0; d < min(P, (int)t.size()); d++) if (v.R >> (P - 1 - d) & 1) R |= (UL)t[d] << sh; }
  return R; }
static bool whole1r(const string& w, int n, int a, int F, int b, int G) { int L = w.size(); vector<St> V; St s{0, 0, 0, 0}; for (int k = 0; k < L; k++) { (k & 1 ? s.c1 : s.c0)++; if (w[k] == '1') (k & 1 ? s.c0 : s.c1)++; s.m = s.c0 + s.c1; if (k == L - 1) { s.R = 0; for (int j = 0; j < k; j++) { const St& v = V[j]; int P = (j & 1) ? v.c1 : v.c0, us = !(j & 1), Q = (us ? s.c1 : s.c0) - (us ? v.c1 : v.c0), sh = (k & 1) ? v.c1 : v.c0; if (!v.R || b < sh) continue; string y = w.substr(j + 1); for (int d = 0; d < min(P, Q); d++) if (v.R >> (P - 1 - d) & 1) if (piece(y, n - v.m, d, Q, b - sh, G - sh)) return true; } return false; } s.R = reach(w.substr(0, k + 1), s.m, a, s.c0, s.c1, V); V.push_back(s); } return false; }

static int M2; struct Cache { map<int, unordered_map<string, UL>> R; };
static UL rowof(Cache& C, const string& x, int a) { auto& m = C.R[a]; auto it = m.find(x); if (it != m.end()) return it->second; vector<St> V; St s{0, 0, 0, 0}; UL r = 0; int L = x.size(); for (int k = 0; k < L; k++) { (k & 1 ? s.c1 : s.c0)++; if (x[k] == '1') (k & 1 ? s.c0 : s.c1)++; s.m = s.c0 + s.c1; if (k + 1 < L) { auto jt = m.find(x.substr(0, k + 1)); s.R = jt != m.end() ? jt->second : reach(x.substr(0, k + 1), s.m, a, s.c0, s.c1, V); V.push_back(s); } else r = reach(x, s.m, a, s.c0, s.c1, V); } return m[x] = r; }
static bool freebare(const string& x) { int k = x.size(); for (int i = 1; i + 2 < k; i++) if (x[i] == '0' && (i > 1 || x[0] == '1')) return true; return false; } // bare inner node, not beside either bare end
static long nF = 0; // the family F of SUM_PARITY.md, 1^(q-1) 0 1^b with ends on 1 and q (four forms): set aside, checked by onebare.cpp
static bool famF(const string& w, int a, int F, int b, int G) { size_t i = w.find('0'); int L = w.size(); if (i == string::npos || i == 0 || (int)i == L - 1 || w.find('0', i + 1) != string::npos) return false; int s = i + 1, t = L - i; return (a == 1 && b == s) || (b == 1 && a == t) || (a == F - 2 && b == G - 1 - s) || (b == G - 2 && a == F - 1 - t); }
struct Merge { int n, a, F, b, G, ls, tot[2]; Cache& C; long states = 0; vector<string> left; Merge(int n_, int a_, int F_, int b_, int G_, int ls_, Cache& c) : n(n_), a(a_), F(F_), b(b_), G(G_), ls(ls_), C(c) { tot[0] = F; tot[1] = n - F; }
  bool fits(int r, int h) { return h >= 0 && 3 * h >= r - 1 && 3 * h <= 2 * r + 1; }
  UL row(const string& x, int m, int c0, int P) { if (a >= c0) return 0; if (m <= M2) return rowof(C, x, a); UL R = 0; for (int e = 0; e < P; e++) if (piece(x, m, a, c0, e, P)) R |= (UL)1 << e; return R; }
  void run() { struct X { string x, t; int c0, c1; }; vector<map<string, X>> Lv(n + 1); // t: "" = any ending; else the ending still to come
    auto key = [&](const X& s, int m) { string k; if (m <= M2 || !freebare(s.x)) k = "s" + s.x; else k = "m" + to_string(s.c0) + (s.x.size() & 1 ? "o" : "e") + s.x.substr(s.x.size() - 2); return k + "|" + s.t; };
    auto put = [&](const X& s) { int m = s.c0 + s.c1; if (m <= n && fits(n - m, tot[0] - s.c0) && fits(n - m, tot[1] - s.c1)) Lv[m].emplace(key(s, m), s); };
    put({"0", "", 1, 0}); put({"1", "", 1, 1});
    for (int m = 1; m <= n; m++) for (auto& kv : Lv[m]) { const X& s = kv.second; states++; int k = s.x.size() - 1, r = n - m, c[2] = {s.c0, s.c1};
        if (!r) { if ((k & 1) != ls || s.c0 != F || s.c1 != n - F) continue; if (!(k & 1) && a == b) continue; if (excl(s.x, a, F, b, G)) continue; if (famF(s.x, a, F, b, G)) { 
#pragma omp atomic
 nF++; continue; } if (left.size() < 200) left.push_back(s.x); else return; continue; }
        int zs = k & 1, us = !zs, P = c[zs], Q = tot[us] - c[us], cb = b - c[ls], GY = tot[ls] - c[ls]; if (P > 127) { puts("side too large for 128 bits"); exit(1); } UL R = cb >= 0 ? row(s.x, m, s.c0, P) : 0;
        if (!s.t.empty()) { bool ok = false; if (R) for (int d = 0; d < min(P, Q) && !ok; d++) if (R >> (P - 1 - d) & 1) ok = piece(s.t, r, d, Q, cb, GY); if (ok) continue; X y{s.x + s.t[0], s.t.substr(1), s.c0, s.c1}; (us ? y.c1 : y.c0)++; if (s.t[0] == '1') (us ? y.c0 : y.c1)++; put(y); continue; }
        if (R && r >= 18) { bool ok = false; for (int d = 0; d < min(P, Q) && !ok; d++) ok = (R >> (P - 1 - d) & 1) && form(r, d, Q, cb, GY) && !(us == ls && d == cb);
          if (ok) { for (const char* e1 : {"", "0", "00"}) for (const char* e2 : {"", "0", "00"}) { int j = r - strlen(e1) - strlen(e2); if (j < 0 || j & 1) continue; string t = e1 + string(j / 2, '1') + e2; if ((s.x.substr(max(0, k - 1)) + t.substr(0, 2)).find("000") != string::npos) continue; int g[2] = {0, 0}; for (size_t i = 0; i < t.size(); i++) { int sd = (k + 1 + i) & 1; g[sd]++; if (t[i] == '1') g[!sd]++; } if (((k + (int)t.size()) & 1) != ls || g[0] != tot[0] - s.c0 || g[1] != tot[1] - s.c1) continue; 
              if (excl(s.x + t, a, F, b, G)) { if (!freebare(s.x)) continue; }
              bool g2 = false; for (int d = 0; d < min(P, Q) && !g2; d++) if (R >> (P - 1 - d) & 1) g2 = piece(t, r, d, Q, cb, GY); if (g2) continue; X y{s.x + t[0], t.substr(1), s.c0, s.c1}; (us ? y.c1 : y.c0)++; if (t[0] == '1') (us ? y.c0 : y.c1)++; put(y); } continue; } }
        if (!(k > 0 && s.x[k] == '0' && s.x[k - 1] == '0')) { X y{s.x + '0', "", s.c0, s.c1}; (us ? y.c1 : y.c0)++; put(y); } X y{s.x + '1', "", s.c0 + 1, s.c1 + 1}; put(y); } } };

// Case 2 of the lemma, for all splits of the sizes at once: the last node has e <= 22 places above it, the first is on p.  Read from the last node.  The far piece x (r nodes, any word with a free bare node) is asked for
// "first on p, z on depth d"; its side has at least ceil((r-1)/3) nodes, and at least ceil(n/2) minus what is already used if it is the larger side of the whole word (hv, both cases are run); so every d <= that - 1 - thr(r) is allowed.  Nearly all-leafed far pieces are followed letter by letter with their true sizes.
struct Top { int n, e, p, hv; Cache& C; long states = 0; vector<string> left; 
  UL row(const string& x, int m, int c0, int P) { if (e >= c0) return 0; if (m <= M2) return rowof(C, x, e); UL R = 0; for (int i = 0; i < P; i++) if (piece(x, m, e, c0, i, P)) R |= (UL)1 << i; return R; }
  void run() { struct X { string x, t; int c0, c1; }; vector<map<string, X>> Lv(n + 1); auto put = [&](const X& s) { int m = s.c0 + s.c1; if (m > n) return; string k; if (m <= M2 || !freebare(s.x)) k = "s" + s.x; else k = "m" + to_string(s.c0) + (s.x.size() & 1 ? "o" : "e") + s.x.substr(s.x.size() - 2); Lv[m].emplace(k + "|" + s.t, s); };
    auto step = [&](const X& s, char ch, const string& t) { int k = s.x.size(); X y{s.x + ch, t, s.c0, s.c1}; (k & 1 ? y.c1 : y.c0)++; if (ch == '1') (k & 1 ? y.c0 : y.c1)++; put(y); }; put({"0", "", 1, 0}); put({"1", "", 1, 1});
    for (int m = 1; m <= n; m++) for (auto& kv : Lv[m]) { const X& s = kv.second; states++; int k = s.x.size() - 1, r = n - m, P = k & 1 ? s.c1 : s.c0;
        if (m >= 30 && (k & 1) && (s.c0 - 1 - e == 0 || s.c0 - 1 - e == 1)) continue; // Case 1 of the lemma: this end piece has at least 24 nodes (30, so that a parity repair may move the cut) and the last node is asked for on 0 or 1
        if (P > 127) { puts("side too large"); exit(1); }
        if (!s.t.empty() || !r) { string w = s.x + s.t; Sz z = sizes(w); int L = w.size(), ls = (L - 1) & 1, F = z.c[0], G = z.c[ls], b = G - 1 - p; if (2 * z.c[hv] < n || e >= F || (!ls && e == b)) continue; if (excl(w, e, F, b, G)) continue; if (!r) { if (famF(w, e, F, b, G)) { 
#pragma omp atomic
              nF++; continue; } left.push_back(w); continue; }
          int c[2] = {s.c0, s.c1}, us = !(k & 1), Q = z.c[us] - c[us], cb = b - c[ls]; bool ok = false; UL R = cb >= 0 ? row(s.x, m, s.c0, P) : 0; if (R) for (int d = 0; d < min(P, Q) && !ok; d++) if (R >> (P - 1 - d) & 1) ok = piece(s.t, r, d, Q, cb, z.c[ls] - c[ls]); if (!ok) step(s, s.t[0], s.t.substr(1)); continue; }
        UL R = row(s.x, m, s.c0, P); int us0 = !(k & 1), Px = (r + 1) / 3; if (us0 == hv) Px = max(Px, (n + 1) / 2 - (us0 ? s.c1 : s.c0)); int dm = min(P - 1, Px - 1 - thr(r)); bool ok = false; if (r >= 28) for (int d = 0; d <= dm && !ok; d++) ok = R >> (P - 1 - d) & 1;
        if (ok) { for (const char* e1 : {"", "0", "00"}) for (const char* e2 : {"", "0", "00"}) { int j = r - strlen(e1) - strlen(e2); if (j < 0 || j & 1) continue; string t = e1 + string(j / 2, '1') + e2; if ((s.x.substr(max(0, k - 1)) + t.substr(0, 2)).find("000") != string::npos) continue; X y{s.x, t, s.c0, s.c1}; states++;
            // test this cut for the known ending, then go on
            string w = s.x + t; Sz z = sizes(w); int L = w.size(), ls = (L - 1) & 1, F = z.c[0], G = z.c[ls], b = G - 1 - p, c[2] = {s.c0, s.c1}, us = !(k & 1), Q = z.c[us] - c[us], cb = b - c[ls]; if (2 * z.c[hv] < n || e >= F || (!ls && e == b) || (!freebare(s.x) && excl(w, e, F, b, G))) continue; bool g = false; if (cb >= 0) for (int d = 0; d < min(P, Q) && !g; d++) if (R >> (P - 1 - d) & 1) g = piece(t, r, d, Q, cb, z.c[ls] - c[ls]); if (!g) step(s, t[0], t.substr(1)); } continue; }
        if (!(k > 0 && s.x[k] == '0' && s.x[k - 1] == '0')) step(s, '0', ""); step(s, '1', ""); } } };
int main(int c, char** v) { int N1 = atoi(v[1]), N2 = atoi(v[2]); S = atoi(v[3]); M2 = max(S, atoi(v[4]));
{ ifstream f("out/ends.tab"); string l; while (getline(f, l)) { istringstream i(l); string w; i >> w; vector<U> t; U u; while (i >> u) t.push_back(u); T[w] = t; }
    for (int m = 17; m <= S; m++) { ifstream g("out/bad" + to_string(m)); string h, w, pl, si; bool end = false; vector<array<int, 2>> none; vector<string> W; words(m, W); for (auto& x : W) { Sz z = sizes(x); int G = z.c[(x.size() - 1) & 1]; vector<U> t(z.c[0], (1u << G) - 1); if (x.size() & 1) for (int a = 0; a < G; a++) t[a] &= ~(1u << a); T[x] = t; }   // 17..S nodes: every pair of places except those listed by exact.cpp as impossible or open
      while (getline(g, l)) { if (l.compare(0, 4, "BAD ")) { if (!l.compare(0, 4, "all:")) end = true; continue; } istringstream i(l); int a, b, p, q; i >> h >> w >> a >> b >> p >> q; T.at(w)[p] &= ~(1u << q); reverse(w.begin(), w.end()); T.at(w)[q] &= ~(1u << p); } if (!end) { printf("table %d incomplete\n", m); return 1; } } }
  if (const char* e = getenv("THR")) { TH.assign(400, 4); int m, t; char ch; istringstream i(e); while (i >> m >> ch >> t) { for (int k = m; k < 400; k++) TH[k] = t; i >> ch; } } // THR=28:7,48:11 : thr = 4 below 28, 7 from 28, 11 from 48
  if (const char* e = getenv("MU")) { int A, B, C; char ch; istringstream i(e); i >> A >> ch >> B >> ch >> C; TH.assign(1000, 4); for (int m = 28; m < 1000; m++) TH[m] = max(4, A * m / B - C); } // MU=8/25-3 as "8/25/3": thr(m) = floor(8m/25) - 3 from 28 nodes, 4 below
  if (const char* e = getenv("FIX")) { int m, t; char ch; istringstream i(e); while (i >> m >> ch >> t) { TH[m] = t; i >> ch; } } // FIX=28:7,29:7 single sizes
  bool AD = getenv("ADAPT"); if (AD) { if (!getenv("MU")) TH.assign(400, 0); int A0 = getenv("A0") ? atoi(getenv("A0")) : 28; for (int m = 0; m < A0; m++) TH[m] = 4; } // A0=m: 4 taken for granted below m nodes
  if (getenv("CASE2")) { vector<Cache> CC(omp_get_max_threads()); for (int n = N1; n <= N2; n++) { long st = 0; vector<string> bad; int big = 0;
#pragma omp parallel for schedule(dynamic, 1) reduction(+ : st)
      for (int i = 0; i < 92; i++) { Top t{n, i / 4, i % 2, i / 2 % 2, CC[omp_get_thread_num()]}; t.run(); st += t.states;
#pragma omp critical
        for (auto& x : t.left) bad.push_back(x + " e=" + to_string(i / 4) + " p=" + to_string(i % 2)); } printf("case 2, n=%d: %ld states, left %zu, F %ld %s\n", n, st, bad.size(), nF, bad.empty() ? "" : bad[0].c_str()); nF = 0; fflush(stdout); (void)big; } return 0; }
  int TE = getenv("TOP") ? atoi(getenv("TOP")) : -1; // TOP=22: only demands with at most 22 places above q, walk from the last node only (Case 2 of the lemma)
  vector<Cache> CC(omp_get_max_threads()); long LC = getenv("LIST") ? atol(getenv("LIST")) : 0;
  for (int n = N1; n <= N2; n++) { if (AD) { int g = getenv("MU") ? thr(n) : max(4, TH[n - 1] - 4); TH[n] = 999; LO = g; } struct Q { int p, q, F, G, ls; }; vector<Q> J; int lo = AD ? LO : thr(n); for (int ls = 0; ls < 2; ls++) for (int G = (n + 1) / 3; 3 * G <= 2 * n + 1; G++) for (int p = 0; p < 2; p++) for (int q = TE >= 0 ? max(lo, G - 1 - TE) : lo; q < G; q++) J.push_back({p, q, ls ? n - G : G, G, ls});
    vector<vector<string>> L(J.size()); long st = 0;
#pragma omp parallel for schedule(dynamic, 1) reduction(+ : st)
    for (size_t i = 0; i < J.size(); i++) { auto j = J[i]; Cache& C = CC[omp_get_thread_num()]; Merge A(n, j.p, j.F, j.q, j.G, j.ls, C); if (TE < 0) { A.run(); st += A.states; if (A.left.empty()) continue; } Merge B(n, j.G - 1 - j.q, j.G, j.F - 1 - j.p, j.F, j.ls, C); B.run(); st += B.states; if (B.left.empty()) continue; if (TE < 0 && A.left.size() <= B.left.size()) L[i] = A.left; else { for (auto& x : B.left) reverse(x.begin(), x.end()); L[i] = B.left; } }
    map<int, array<long, 2>> o; int t = lo, open = 0; for (size_t i = 0; i < J.size(); i++) if (L[i].size()) { open++; t = max(t, J[i].q + 1); o[J[i].q][0]++; o[J[i].q][1] += L[i].size(); } printf("n=%d thr %d: %zu classes, %ld states, not closed %d, F set aside %ld", n, lo, J.size(), st, open, nF); nF = 0; for (auto& [q, k] : o) printf(" q%d:%ld(%ld)", q, k[0], k[1]); if (AD) { TH[n] = t; printf(" => thr(%d) = %d (lambda %d)", n, t, 7 * (n / 24) - 3); } puts(""); if (LC) for (size_t i = 0; i < J.size(); i++) for (size_t h = 0; h < L[i].size() && (long)h < LC; h++) printf("LEFT %s %d %d\n", L[i][h].c_str(), J[i].p, J[i].q); fflush(stdout); } }
