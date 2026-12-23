// Reader B's check of notes/proofs/catpos_23dec.md.  Written from the statements in that file.
// Word: one letter per spine node = number of its leaves (0, 1; the lead also uses 2).
// "Type" 2i = spine node i, type 2i+1 = a leaf at spine node i.  Side of a node = parity of its step from the first spine node (side 0).
// T(w)[type][p][t] = set of q: some alpha-labelling has the first spine node on place p, the type on t, the last spine node on q.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef uint32_t U; typedef vector<int> V; typedef mt19937_64 Rng;

struct Cls { int beta = 2, r0 = 2, r1 = 3, top = 1; } K;          // top = most leaves at a spine node; runs of 2 are bounded like runs of 1
bool inclass(const string& w) {                                   // literally: every stretch
  int L = w.size(); for (int a = 0; a < L; a++) { int s = 0; for (int b = a; b < L; b++) { int k = w[b] - '0'; s += ((b - a) & 1 ? -1 : 1) * (1 - k); if (abs(s) > K.beta) return false; } }
  int z = 0, o = 0; for (char c : w) { if (c == '0') z++, o = 0; else o++, z = 0; if (z > K.r0 || o > K.r1) return false; } return true; }
struct Tree { string w; int L, n, F[2]; V cls, idx; vector<V> ad; vector<V> lf;
  Tree(const string& s) : w(s) { L = w.size(); F[0] = F[1] = 0; ad.resize(L); lf.resize(L); for (int i = 0; i < L; i++) cls.push_back(i & 1), idx.push_back(i); for (int i = 0; i + 1 < L; i++) ad[i].push_back(i + 1), ad[i + 1].push_back(i);
    for (int i = 0; i < L; i++) for (int k = 0; k < w[i] - '0'; k++) { int u = ad.size(); ad.push_back({i}); ad[i].push_back(u); cls.push_back(!(i & 1)); idx.push_back(i); lf[i].push_back(u); } n = ad.size(); for (int c : cls) F[c]++; }
  int node(int ty) const { return ty & 1 ? lf[ty / 2][0] : ty / 2; } bool has(int ty) const { return !(ty & 1) || !lf[ty / 2].empty(); } int type(int u) const { return u < L ? 2 * u : 2 * idx[u] + 1; } };
string rv(const string& w) { return string(w.rbegin(), w.rend()); }

// ---- the definition, on real labels: labels 0..n-1 once each, lengths 1..n-1 once each, one side entirely below the other
bool alpha(int n, const vector<pair<int, int>>& e, const V& side, const V& place) { int a = count(side.begin(), side.end(), 0); V lab(n); vector<char> s(n), d(n);
  for (int u = 0; u < n; u++) { lab[u] = side[u] ? n - 1 - place[u] : place[u]; if (lab[u] < 0 || lab[u] >= n || s[lab[u]]) return false; s[lab[u]] = 1; if ((lab[u] < a) != (side[u] == 0)) return false; }
  if ((int)e.size() != n - 1) return false; for (auto& x : e) { int k = abs(lab[x.first] - lab[x.second]); if (!k || d[k] || side[x.first] == side[x.second]) return false; d[k] = 1; } return true; }
vector<pair<int, int>> edges(const Tree& t) { vector<pair<int, int>> e; for (int u = 0; u < t.n; u++) for (int x : t.ad[u]) if (u < x) e.push_back({u, x}); return e; }
bool alpha(const Tree& t, const V& pos) { return alpha(t.n, edges(t), t.cls, pos); }

// ---- search: sums 0, 1, 2, ... in turn; windows lo..hi for every node
struct Search { const Tree& t; V pos, lo, hi, at[2]; vector<char> used; long steps = 0, limit = 0; bool cut = false; Rng* rng = 0; function<bool()> hit;
  Search(const Tree& T) : t(T), pos(T.n, -1), lo(T.n, 0), hi(T.n), used(T.n, 0) { for (int c : {0, 1}) at[c].assign(t.F[c], -1); for (int u = 0; u < t.n; u++) hi[u] = t.F[t.cls[u]] - 1; }
  bool put(int u, int p) { if (p < lo[u] || p > hi[u] || at[t.cls[u]][p] >= 0) return false; V m; bool ok = true; for (int x : t.ad[u]) if (pos[x] >= 0) { int s = pos[x] + p; if (s > t.n - 2 || used[s]) { ok = false; break; } used[s] = 1; m.push_back(s); } if (!ok) { for (int s : m) used[s] = 0; return false; } pos[u] = p; at[t.cls[u]][p] = u; return true; }
  void rem(int u) { int p = pos[u]; for (int x : t.ad[u]) if (pos[x] >= 0) used[pos[x] + p] = 0; at[t.cls[u]][p] = -1; pos[u] = -1; }
  bool go(int s) { while (s < t.n - 1 && used[s]) s++; if (s >= t.n - 1) { if (t.n == 1 && pos[0] < 0) { if (!put(0, 0)) return false; bool h = hit(); if (!h) rem(0); return h; } return hit(); } if (limit && ++steps > limit) { cut = true; return false; }
    struct C { int u, p, z, q; }; vector<C> c; for (int i = max(0, s - t.F[1] + 1); i <= min(s, t.F[0] - 1); i++) { int j = s - i, a = at[0][i], b = at[1][j]; if (a >= 0 && b >= 0) continue;
      if (a >= 0 || b >= 0) { int k = a >= 0 ? a : b, p = a >= 0 ? j : i; bool leaf = false; for (int x : t.ad[k]) if (pos[x] < 0) { if (x >= t.L && lo[x] == 0 && hi[x] == t.F[t.cls[x]] - 1) { if (leaf) continue; leaf = true; } c.push_back({x, p, -1, 0}); } }
      else for (int u = 0; u < t.n; u++) if (!t.cls[u] && pos[u] < 0) { bool leaf = false; for (int z : t.ad[u]) if (pos[z] < 0) { if (z >= t.L && t.w[u] == '2') { if (leaf && lo[z] == 0 && hi[z] == t.F[1] - 1) continue; leaf = true; } c.push_back({u, i, z, j}); } } }
    if (rng) shuffle(c.begin(), c.end(), *rng); if (rng) stable_sort(c.begin(), c.end(), [](const C& a, const C& b) { return (a.z >= 0) < (b.z >= 0); });
    for (auto& e : c) { if (!put(e.u, e.p)) continue; if (e.z < 0) { if (go(s + 1)) return true; } else if (put(e.z, e.q)) { if (go(s + 1)) return true; rem(e.z); } rem(e.u); if (cut) return false; } return false; } };

struct Tab { Tree t; int L, F0; vector<U> M; Tab(const string& w) : t(w), L(t.L), F0(t.F[0]), fm(max(t.F[0], t.F[1])) { M.assign(2 * L * F0 * fm, 0); } int fm;
  U& at(int ty, int p, int x) { return M[(ty * F0 + p) * fm + x]; } U at(int ty, int p, int x) const { return M[(ty * F0 + p) * fm + x]; } int lc() const { return (L - 1) & 1; } int sd(int ty) const { return (ty / 2 + ty) & 1; } int FL() const { return t.F[lc()]; }
  void put(int ty, int p, int x, U q) { if (!q) return; at(ty, p, x) |= q; U r = 0; int f = FL(); for (U z = q; z; z &= z - 1) r |= 1u << (f - 1 - __builtin_ctz(z)); at(ty, F0 - 1 - p, t.F[sd(ty)] - 1 - x) |= r; }
  void add(const V& pos) { for (int u = 0; u < t.n; u++) put(t.type(u), pos[0], pos[u], 1u << pos[L - 1]); } };
V mirror(const Tree& a, const Tree& b, const V& pos) { V o(a.n); for (int i = 0; i < a.L; i++) { o[a.L - 1 - i] = pos[i]; for (size_t k = 0; k < a.lf[i].size(); k++) o[b.lf[a.L - 1 - i][k]] = pos[a.lf[i][k]]; } return o; }

vector<vector<string>> words; vector<unordered_map<string, unique_ptr<Tab>>> G; unordered_map<string, vector<V>> cert; long CAP = getenv("CAP") ? atol(getenv("CAP")) : 200000000; /* longest single search; smaller only for the lead */ int J = 5, NX = 15, NT = 33, N0 = 21;
const Tab& T(const string& w) { int n = w.size(); for (char c : w) n += c - '0'; return *G[n].at(w); }
int sz(const string& w) { int n = w.size(); for (char c : w) n += c - '0'; return n; }
void genwords(int N, bool all) { words.assign(N + 1, {}); vector<vector<string>> o(N + 1); o[0] = {""}; for (int n = 1; n <= N; n++) for (int k = 0; k <= K.top; k++) if (n - 1 - k >= 0) for (auto& w : o[n - 1 - k]) { string z = w + char('0' + k); if (all || inclass(z)) o[n].push_back(z); } for (int n = 1; n <= N; n++) words[n] = o[n]; }

// demands: 0 none, 1 "not on the first j places", 2 "not on the last j places"
U window(int d, int f, int j) { U all = f >= 32 ? ~0u : (1u << f) - 1; if (!d) return all; if (f <= j) return 0; return d == 1 ? all & ~((1u << j) - 1) : (1u << (f - j)) - 1; }
bool meets(const Tab& t, int ty, int x, int a, int b, int j) { U P = window(a, t.F0, j), Q = window(b, t.FL(), j); for (; P; P &= P - 1) if (t.at(ty, __builtin_ctz(P), x) & Q) return true; return false; }
template <class Fn> void demands(int L, int ty, Fn f) { bool l = ty / 2 >= 1, r = ty / 2 <= L - 2; for (int a = l; a <= (l ? 2 : 0); a++) for (int b = r; b <= (r ? 2 : 0); b++) f(a, b); }
bool Jh(const Tab& t, int ty, int j) { bool ok = true; for (int x = 0; x < t.t.F[t.sd(ty)] && ok; x++) demands(t.L, ty, [&](int a, int b) { ok = ok && meets(t, ty, x, a, b, j); }); return ok; }
bool full(const Tab& t, int ty) { for (int x = 0; x < t.t.F[t.sd(ty)]; x++) if (!meets(t, ty, x, 0, 0, 1)) return false; return true; }

void enumerate(Tab& t, long& cnt) { Search s(t.t); s.hit = [&] { cnt++; t.add(s.pos); return false; }; s.go(0); }
// joins at all cuts, or at one cut and for some types only
void joins(Tab& w, int only = 0, const vector<char>* want = 0) { const string& s = w.t.w; for (int c = only ? only : 1; c < (only ? only + 1 : w.L); c++) { string xs = s.substr(0, c), ys = s.substr(c); if (sz(xs) > NT || sz(ys) > NT) continue; const Tab &x = T(xs), &y = T(ys); int P = (c - 1) & 1, FP = x.t.F[P], m = min(FP, y.F0), hl = x.t.F[w.lc()];
    vector<U> X(m, 0), Y(m, 0); for (int d = 0; d < m; d++) { for (int p = 0; p < x.F0; p++) if (x.at(2 * (c - 1), p, FP - 1 - d) >> (FP - 1 - d) & 1) X[d] |= 1u << p; Y[d] = y.at(0, d, d); }
    for (int ty = 0; ty < 2 * y.L; ty++) if (y.t.has(ty) && (!want || (*want)[ty + 2 * c])) { int R = w.sd(ty + 2 * c), h = x.t.F[R]; for (int d = 0; d < m; d++) if (X[d]) for (int t = 0; t < y.t.F[y.sd(ty)]; t++) { U q = y.at(ty, d, t); if (q) for (U z = X[d]; z; z &= z - 1) w.put(ty + 2 * c, __builtin_ctz(z), t + h, q << hl); } }
    for (int ty = 0; ty < 2 * c; ty++) if (x.t.has(ty) && (!want || (*want)[ty])) for (int p = 0; p < x.F0; p++) for (int t = 0; t < x.t.F[x.sd(ty)]; t++) { U o = 0; for (U z = x.at(ty, p, t); z; z &= z - 1) { int d = FP - 1 - __builtin_ctz(z); if (d < m) o |= Y[d]; } w.put(ty, p, t, o << hl); } } }

// Lemma 2's hypotheses for a cut after c letters.  form 1: v in y; form 2: v in x (the mirror image)
struct Cut { int c, form; };
bool usable(const Tree& t, const vector<array<int, 2>>& pre, int ty, int c, int form, int j) { int i = ty / 2, R = (i + ty) & 1; if (c < 2 && form == 1) return false; if (c > t.L - 2 && form == 2) return false; if (c < 1 || c >= t.L) return false; int P = (c - 1) & 1, Q = 1 - P; int xs[2] = {pre[c][0], pre[c][1]}, ys[2] = {t.F[0] - xs[0], t.F[1] - xs[1]}; if (min(min(xs[0], xs[1]), min(ys[0], ys[1])) < j) return false;
  if (form == 1) return i > c && xs[R] <= ys[R] && ys[Q] - xs[P] <= j; return c >= i + 2 && xs[R] >= ys[R] && xs[P] - ys[Q] <= j; }
vector<array<int, 2>> prefix(const string& w) { vector<array<int, 2>> p(1, {0, 0}); for (size_t i = 0; i < w.size(); i++) { auto a = p.back(); a[i & 1]++; a[!(i & 1)] += w[i] - '0'; p.push_back(a); } return p; }
Cut lemma3(const Tree& t, const vector<array<int, 2>>& pre, int ty) { int i = ty / 2, R = (i + ty) & 1, c0 = 0; for (int c = 0; c <= t.L; c++) if (2 * pre[c][R] - t.F[R] <= 0) c0 = c; return i > c0 ? Cut{c0, 1} : i < c0 ? Cut{c0 + 1, 2} : Cut{c0 - 1, 1}; }

// ---- explicit labellings
V glue(const Tree& w, int c, const Tree& x, const V& px, const Tree& y, const V& py) { V o(w.n); for (int i = 0; i < c; i++) { o[i] = px[i]; for (size_t k = 0; k < x.lf[i].size(); k++) o[w.lf[i][k]] = px[x.lf[i][k]]; } for (int i = 0; i < y.L; i++) { o[c + i] = py[i] + x.F[(c + i) & 1]; for (size_t k = 0; k < y.lf[i].size(); k++) o[w.lf[c + i][k]] = py[y.lf[i][k]] + x.F[!((c + i) & 1)]; } return o; }
V turn(const Tree& t, V p) { for (int u = 0; u < t.n; u++) p[u] = t.F[t.cls[u]] - 1 - p[u]; return p; }
V derive(const string& w, int ty, int p, int x, int q, Rng& g) { const Tab& t = T(w); if (!(t.at(ty, p, x) >> q & 1)) throw runtime_error("not in table");
  if (t.t.n <= NX) { Search s(t.t); s.hit = [] { return true; }; int u = t.t.node(ty); s.lo[0] = s.hi[0] = p; if (u == 0 && x != p) throw runtime_error("x"); s.lo[u] = s.hi[u] = x; if (t.L == 1 && p != q) throw runtime_error("q"); if (u == t.L - 1 && x != q) throw runtime_error("y"); s.lo[t.L - 1] = s.hi[t.L - 1] = q; if (!s.go(0)) throw runtime_error("list wrong"); return s.pos; }
  auto it = cert.find(w); if (it != cert.end()) for (auto& z : it->second) for (int m = 0; m < 2; m++) { V o = m ? turn(t.t, z) : z; if (o[0] != p || o[t.L - 1] != q) continue; for (int u = 0; u < t.t.n; u++) if (t.t.type(u) == ty && o[u] == x) return o; }
  V cs; for (int c = 1; c < t.L; c++) cs.push_back(c); shuffle(cs.begin(), cs.end(), g); int R = t.sd(ty);
  for (int c : cs) for (int m = 0; m < 2; m++) { int p1 = m ? t.F0 - 1 - p : p, x1 = m ? t.t.F[R] - 1 - x : x, q1 = m ? t.FL() - 1 - q : q; const Tab &X = T(w.substr(0, c)), &Y = T(w.substr(c)); int P = (c - 1) & 1, FP = X.t.F[P], qq = q1 - X.t.F[t.lc()]; if (p1 >= X.F0 || qq < 0) continue;
    for (int d = 0; d < min(FP, Y.F0); d++) { int r = FP - 1 - d; V a, b; if (ty / 2 >= c) { int y1 = x1 - X.t.F[R]; if (y1 < 0 || !(X.at(2 * (c - 1), p1, r) >> r & 1) || !(Y.at(ty - 2 * c, d, y1) >> qq & 1)) continue; a = derive(X.t.w, 2 * (c - 1), p1, r, r, g); b = derive(Y.t.w, ty - 2 * c, d, y1, qq, g); }
      else { if (x1 >= X.t.F[R] || !(X.at(ty, p1, x1) >> r & 1) || !(Y.at(0, d, d) >> qq & 1)) continue; a = derive(X.t.w, ty, p1, x1, r, g); b = derive(Y.t.w, 0, d, d, qq, g); }
      V o = glue(t.t, c, X.t, a, Y.t, b); return m ? turn(t.t, o) : o; } }
  throw runtime_error("no derivation"); }
int uu(const Tree& t, int ty, const V& p, int x) { for (int u = 0; u < t.n; u++) if (t.type(u) == ty && p[u] == x) return u; return -1; }
bool okdem(int d, int p, int f) { return !d || (d == 1 ? p >= J : p < f - J); }
atomic<long> litsteps{0}, tabjoin{0};
// a labelling with ty on x that meets the demands a, b: the proof, run literally from N0 nodes on wherever a usable cut with pieces >= N0 exists
V build(const string& w, int ty, int x, int a, int b, Rng& g, int forced = 0) { Tree t(w); int R = (ty / 2 + ty) & 1;
  if (t.n <= NT) { const Tab& s = T(w); vector<pair<int, int>> c; for (U P = window(a, s.F0, J); P; P &= P - 1) for (U q = s.at(ty, __builtin_ctz(P), x) & window(b, s.FL(), J); q; q &= q - 1) c.push_back({__builtin_ctz(P), __builtin_ctz(q)}); if (c.empty()) throw runtime_error("demand not met at " + w); auto e = c[g() % c.size()]; return derive(w, ty, e.first, x, e.second, g); }
  auto pre = prefix(w); Cut k{0, 0}; auto good = [&](Cut e) { return usable(t, pre, ty, e.c, e.form, J) && pre[e.c][0] + pre[e.c][1] >= N0 && t.n - pre[e.c][0] - pre[e.c][1] >= N0; };
  if (forced) { k = {forced, 1}; if (!good(k)) throw runtime_error("mirror image of a cut at " + w); } else if (t.n >= 2 * N0 + 6 + 3 * K.beta) { k = lemma3(t, pre, ty); if (!good(k)) throw runtime_error("Lemma 3 fails at " + w); } else { vector<Cut> c; for (int i = 1; i < t.L; i++) for (int f : {1, 2}) if (good({i, f})) c.push_back({i, f}); if (c.empty()) { // base: a join from the tables
      tabjoin++; int F0 = t.F[0], lc = (t.L - 1) & 1, FL = t.F[lc]; for (int c1 = 1; c1 < t.L; c1++) { string xs = w.substr(0, c1), ys = w.substr(c1); if (sz(xs) > NT || sz(ys) > NT) continue; const Tab &X = T(xs), &Y = T(ys); int P = (c1 - 1) & 1, FP = X.t.F[P];
        for (int m = 0; m < 2; m++) { int x1 = m ? t.F[R] - 1 - x : x, a1 = m && a ? 3 - a : a, b1 = m && b ? 3 - b : b; for (int d = 0; d < min(FP, Y.F0); d++) { int r = FP - 1 - d; for (U z = window(a1, F0, J) & window(0, X.F0, J); z; z &= z - 1) { int p = __builtin_ctz(z); U q; int y1 = x1 - X.t.F[R]; bool in = ty / 2 >= c1; if (in) { if (y1 < 0 || !(X.at(2 * (c1 - 1), p, r) >> r & 1)) continue; q = Y.at(ty - 2 * c1, d, y1); } else { if (x1 >= X.t.F[R] || !(X.at(ty, p, x1) >> r & 1)) continue; q = Y.at(0, d, d); }
              q &= window(b1, FL, J) >> X.t.F[lc]; if (!q) continue; int qq = __builtin_ctz(q); V A = in ? derive(xs, 2 * (c1 - 1), p, r, r, g) : derive(xs, ty, p, x1, r, g), B = in ? derive(ys, ty - 2 * c1, d, y1, qq, g) : derive(ys, 0, d, d, qq, g); V o = glue(t, c1, X.t, A, Y.t, B); return m ? turn(t, o) : o; } } } }
      throw runtime_error("base fails at " + w); } k = c[g() % c.size()]; }
  if (k.form == 2) { string v = rv(w); Tree s(v); V o = build(v, 2 * (t.L - 1 - ty / 2) + (ty & 1), x, b, a, g, t.L - k.c); return mirror(s, t, o); }
  litsteps++; int c = k.c; Tree X(w.substr(0, c)), Y(w.substr(c)); int P = (c - 1) & 1; bool m = x < X.F[R]; int x1 = m ? t.F[R] - 1 - x : x, a1 = m ? 3 - a : a, b1 = m && b ? 3 - b : b; if (x1 < X.F[R] || !a) throw runtime_error("proof step");
  // y: first node "not on the last j"; last node: what w asks if that is "not on the last j", otherwise any choice.   x: first node as w asks if "not on the first j", otherwise any choice
  V py = build(Y.w, ty - 2 * c, x1 - X.F[R], 2, b1 == 0 ? 0 : b1 == 2 ? 2 : 1 + (int)(g() % 2), g); int d = py[0]; if (d >= X.F[P]) throw runtime_error("d too large"); V px = build(X.w, 2 * (c - 1), X.F[P] - 1 - d, a1 == 1 ? 1 : 1 + (int)(g() % 2), 0, g);
  V o = glue(t, c, X, px, Y, py); if (m) o = turn(t, o); return o; }
bool good(const string& w, int ty, int x, int a, int b, const V& o) { Tree t(w); return alpha(t, o) && uu(t, ty, o, x) >= 0 && okdem(a, o[0], t.F[0]) && okdem(b, o[t.L - 1], t.F[(t.L - 1) & 1]); }
// a uniformly random word of the class with n nodes, by counting completions.  State: running surplus above its lowest value, below its highest, parity of the step, last letter bare or not, run length
struct Gen { bool runs; int B, Z; vector<vector<double>> c; Gen(bool r) : runs(r), B(K.beta + 1), Z(max(K.r0, K.r1) + 1) { if (!r) Z = 1; } int id(int x, int y, int p, int l, int r) const { return (((x * B + y) * 2 + p) * 2 + l) * Z + r; }
  bool step(int k, int& x, int& y, int& p, int& l, int& r) const { int nl = k > 0, nr = runs ? (nl == l ? r + 1 : 1) : 0; if (runs && nr > (nl ? K.r1 : K.r0)) return false; int s = (p ? -1 : 1) * (1 - k); x = max(0, x + s); y = max(0, y - s); if (x + y > K.beta) return false; p = !p; l = nl; r = nr; return true; }
  void grow(int n) { for (int m = c.size(); m <= n; m++) { c.push_back(vector<double>(B * B * 4 * Z, 0)); for (int x = 0; x < B; x++) for (int y = 0; x + y < B; y++) for (int p : {0, 1}) for (int l : {0, 1}) for (int r = 0; r < Z; r++) { double t = m == 0; for (int k = 0; k <= K.top && k < m; k++) { int a = x, b = y, q = p, u = l, v = r; if (step(k, a, b, q, u, v)) t += c[m - 1 - k][id(a, b, q, u, v)]; } c[m][id(x, y, p, l, r)] = t; } } }
  string word(int n, Rng& g) const { int x = 0, y = 0, p = 0, l = 0, r = 0; string w; for (int m = n; m > 0;) { double z = c[m][id(x, y, p, l, r)] * ((g() >> 11) / 9007199254740992.0); int best = -1; for (int k = 0; k <= K.top && k < m; k++) { int a = x, b = y, q = p, u = l, v = r; if (!step(k, a, b, q, u, v)) continue; double h = c[m - 1 - k][id(a, b, q, u, v)]; if (h <= 0) continue; best = k; if (z < h) break; z -= h; } if (best < 0) throw runtime_error("generator"); step(best, x, y, p, l, r); w += char('0' + best); m -= 1 + best; } return w; } };
unique_ptr<Gen> gen; void ready(int n, bool runs) { gen.reset(new Gen(runs)); gen->grow(n); }
string rndword(int n, Rng& g, bool runs) { string w = gen->word(n, g); if (runs && !inclass(w)) throw runtime_error("generator"); return w; }

long tables(bool verbose) { G.clear(); G.resize(NT + 1); cert.clear(); genwords(NT, false); long badcert = 0, fails = 0;
  for (int n = 1; n <= NT; n++) { auto& W = words[n]; for (auto& w : W) G[n][w].reset(new Tab(w)); long lists = 0, extra = 0, asked = 0, found = 0, imp = 0, open = 0, noJ = 0, pairs = 0, nf = 0, joinmiss = 0;
#pragma omp parallel for schedule(dynamic) reduction(+ : lists, extra, asked, found, imp, open, badcert, joinmiss)
    for (size_t k = 0; k < W.size(); k++) { const string& w = W[k]; Tab& t = *G[n].at(w); if (n <= NX) { long c = 0; Tab z(w); joins(z); enumerate(t, c); lists += c; for (size_t i = 0; i < t.M.size(); i++) extra += __builtin_popcount(z.M[i] & ~t.M[i]); continue; }
      string r = rv(w); if (r < w) continue; Tab& u = *G[n].at(r); joins(t); if (r != w) joins(u); Rng g(n * 1000003ull + k); vector<V> C;
      for (int ty = 0; ty < 2 * t.L; ty++) if (t.t.has(ty)) for (int x = 0; x < t.t.F[t.sd(ty)]; x++) demands(t.L, ty, [&](int a, int b) { asked++; if (meets(t, ty, x, a, b, J)) return; joinmiss++;
          U P = window(a, t.F0, J), Q = window(b, t.FL(), J); if (!P || !Q) { imp++; return; } int res = 0; for (long lim = 1000, m = 0; lim <= CAP && !res; lim *= 2, m ^= 1) { // m = 1: the same request turned inside out
            Search s(t.t); s.rng = &g; s.limit = lim; s.hit = [] { return true; }; int u0 = t.t.node(ty), f = t.t.F[t.sd(ty)], e = t.L - 1, pl = __builtin_ctz(P), ph = 31 - __builtin_clz(P), ql = __builtin_ctz(Q), qh = 31 - __builtin_clz(Q); if (m) { int z = t.F0 - 1 - ph; ph = t.F0 - 1 - pl; pl = z; z = t.FL() - 1 - qh; qh = t.FL() - 1 - ql; ql = z; }
            s.lo[0] = pl; s.hi[0] = ph; s.lo[e] = max(s.lo[e], ql); s.hi[e] = min(s.hi[e], qh); if (!s.put(u0, m ? f - 1 - x : x)) { res = -1; break; }
            if (s.go(0)) { res = 1; found++; if (!alpha(t.t, s.pos)) badcert++; V z = mirror(t.t, u.t, s.pos); if (!alpha(u.t, z)) badcert++; t.add(s.pos); u.add(z); if (!meets(t, ty, x, a, b, J)) badcert++; C.push_back(s.pos); } else if (!s.cut) res = -1; } if (res < 0) imp++; if (!res) open++; });
#pragma omp critical
      { for (auto& z : C) { cert[w].push_back(z); if (r != w) cert[r].push_back(mirror(t.t, u.t, z)); else cert[w].push_back(mirror(t.t, u.t, z)); } } }
#pragma omp parallel for schedule(dynamic) reduction(+ : pairs, noJ, nf)
    for (size_t k = 0; k < W.size(); k++) { const Tab& t = *G[n].at(W[k]); for (int ty = 0; ty < 2 * t.L; ty++) if (t.t.has(ty)) { pairs++; noJ += !Jh(t, ty, J); nf += !full(t, ty); } }
    if (n >= N0) fails += noJ; if (verbose && n >= 8) { printf("n=%d words %zu pairs %ld  J_%d missing %ld  not full %ld  |", n, W.size(), pairs, J, noJ, nf); if (n <= NX) printf(" complete lists: %ld labellings, joins outside the list %ld\n", lists, extra); else printf(" demands (one word of each mirror pair) %ld, left open by joins %ld, found %ld, impossible %ld, undecided %ld, wrong %ld\n", asked, joinmiss, found, imp, open, badcert); fflush(stdout); } }
  printf("sizes %d to %d: pairs without J_%d: %ld; wrong search results: %ld\n", N0, NT, J, fails, badcert); return fails + badcert; }

struct Stream { int n; string w; vector<array<int, 2>> pre; long cnt = 0, pairs = 0, nocut = 0, open = 0, direct = 0, directbad = 0; bool all;
  void leaf() { if (rv(w) < w) return; cnt++; Tree t(w); auto p = prefix(w); vector<int> need; for (int ty = 0; ty < 2 * t.L; ty++) if (t.has(ty)) { pairs++; bool g = false; for (int c = 2; c <= t.L - 2 && !g; c++) { int nx = p[c][0] + p[c][1]; if (nx < N0 || n - nx < N0) continue; g = usable(t, p, ty, c, 1, J) || usable(t, p, ty, c, 2, J); } if (!g) nocut++; if (!g || all) need.push_back(g ? ~ty : ty); }
    if (need.empty()) return; Tab z(w); vector<char> want(2 * z.L, 0); int left = 0; for (int e : need) want[e < 0 ? ~e : e] = 1, left++;
    V cs; for (int c = 1; c < z.L; c++) cs.push_back(c); sort(cs.begin(), cs.end(), [&](int a, int b) { return abs(n - 2 * (p[a][0] + p[a][1])) < abs(n - 2 * (p[b][0] + p[b][1])); }); // balanced cuts first; stop when every wanted pair has J
    for (int c : cs) { if (!left) break; joins(z, c, &want); for (int ty = 0; ty < 2 * z.L; ty++) if (want[ty] && Jh(z, ty, J)) want[ty] = 0, left--; }
    for (int e : need) { int ty = e < 0 ? ~e : e; bool h = !want[ty]; if (e < 0) { direct++; directbad += !h; } else if (!h) { open++;
#pragma omp critical
          if (open < 4) printf("  open: %s type %d\n", w.c_str(), ty); } } }
  // surplus kept as (lowest, highest) of the running count, so that every stretch is covered
  void rec(int m, int cur, int lo, int hi, int run) { if (m == n) { leaf(); return; } int i = w.size(); for (int k = 0; k <= K.top; k++) { if (m + 1 + k > n) continue; int r = i && (w[i - 1] == '0') == (k == 0) ? run + 1 : 1; if (r > (k ? K.r1 : K.r0)) continue; int c = cur + (i & 1 ? -1 : 1) * (1 - k), l = min(lo, c), h = max(hi, c); if (h - l > K.beta) continue; w += char('0' + k); rec(m + 1 + k, c, l, h, r); w.pop_back(); } }
  void prefixes(int m0, int m, int cur, int lo, int hi, int run, vector<tuple<string, int, int, int, int, int>>& o) { if (m >= m0) { o.push_back({w, m, cur, lo, hi, run}); return; } int i = w.size(); for (int k = 0; k <= K.top; k++) { int r = i && (w[i - 1] == '0') == (k == 0) ? run + 1 : 1; if (r > (k ? K.r1 : K.r0)) continue; int c = cur + (i & 1 ? -1 : 1) * (1 - k), l = min(lo, c), h = max(hi, c); if (h - l > K.beta) continue; w += char('0' + k); prefixes(m0, m + 1 + k, c, l, h, r, o); w.pop_back(); } } };
long stream(int n, bool all) { vector<tuple<string, int, int, int, int, int>> o; Stream s0; s0.n = n; s0.prefixes(18, 0, 0, 0, 0, 0, o); long c = 0, p = 0, nc = 0, op = 0, d = 0, db = 0;
#pragma omp parallel for schedule(dynamic) reduction(+ : c, p, nc, op, d, db)
  for (size_t k = 0; k < o.size(); k++) { Stream s; s.n = n; s.all = all; int m, cur, lo, hi, run; tie(s.w, m, cur, lo, hi, run) = o[k]; s.rec(m, cur, lo, hi, run); c += s.cnt; p += s.pairs; nc += s.nocut; op += s.open; d += s.direct; db += s.directbad; }
  printf("n=%d words (one of each mirror pair) %ld pairs %ld without a usable cut %ld, of these J open after joins %ld", n, c, p, nc, op); if (all) printf("; pairs with a usable cut tested directly %ld, without J %ld", d, db); puts(""); fflush(stdout); return op + db; }

int main(int ac, char** av) { string mode = av[1]; auto A = [&](int i, int d) { return ac > i ? atoi(av[i]) : d; }; setvbuf(stdout, 0, _IOLBF, 0);
  if (mode == "lemma1") { // every two labelled caterpillars with at most N nodes, every node b of X and c of C: valid exactly when the depths agree
    int N = A(2, 7); K.top = 2; genwords(N, true); struct Z { Tree t; vector<V> l; }; vector<Z> z; for (int n = 1; n <= N; n++) for (auto& w : words[n]) { Tree t(w); vector<V> l; Search s(t); s.hit = [&] { l.push_back(s.pos); return false; }; s.go(0); for (auto& p : l) if (!alpha(t, p)) puts("BAD"); z.push_back({t, l}); }
    long same = 0, bad1 = 0, diff = 0, bad2 = 0;
#pragma omp parallel for schedule(dynamic) reduction(+ : same, bad1, diff, bad2)
    for (size_t i = 0; i < z.size(); i++) for (auto& C : z) { auto& X = z[i]; for (int b = 0; b < X.t.n; b++) for (int c = 0; c < C.t.n; c++) { auto e = edges(X.t); for (auto f : edges(C.t)) e.push_back({f.first + X.t.n, f.second + X.t.n}); e.push_back({b, c + X.t.n}); V side = X.t.cls; bool flip = X.t.cls[b] == C.t.cls[c]; for (int s : C.t.cls) side.push_back(s ^ flip);
          for (auto& p : X.l) for (auto& q : C.l) { V o = p; for (int u = 0; u < C.t.n; u++) o.push_back(q[u] + X.t.F[side[X.t.n + u]]); bool eq = X.t.F[X.t.cls[b]] - 1 - p[b] == q[c]; bool g = alpha(o.size(), e, side, o); if (eq) same++, bad1 += !g; else diff++, bad2 += g; } } }
    printf("Lemma 1, caterpillars to %d nodes: place of c = depth of b in %ld joins, %ld not valid; otherwise %ld joins, %ld valid\n", N, same, bad1, diff, bad2); return bad1 + bad2 > 0; }
  if (mode == "lemma2") { // complete lists: all words with letters 0..top, all j
    int N = A(2, 13); K.top = A(3, 2); NT = N; genwords(N, true); G.resize(N + 1); for (int n = 1; n <= N; n++) { auto& W = words[n]; for (auto& w : W) G[n][w].reset(new Tab(w));
#pragma omp parallel for schedule(dynamic)
      for (size_t k = 0; k < W.size(); k++) { long c = 0; enumerate(*G[n].at(W[k]), c); } }
    long inst[8] = {0}, sizeok[8] = {0}, bad = 0; for (int j = 1; j <= 4; j++) for (int n = 1; n <= N; n++) for (auto& w : words[n]) { const Tab& t = T(w); auto p = prefix(w); for (int ty = 0; ty < 2 * t.L; ty++) if (t.t.has(ty)) for (int c = 1; c < t.L; c++) for (int f : {1, 2}) if (usable(t.t, p, ty, c, f, j)) { sizeok[j]++; const Tab &x = T(w.substr(0, c)), &y = T(w.substr(c)); bool h = f == 1 ? Jh(y, ty - 2 * c, j) && Jh(x, 2 * (c - 1), j) : Jh(x, ty, j) && Jh(y, 0, j); if (h) { inst[j]++; if (!Jh(t, ty, j)) { bad++; printf("BAD %s %d %d\n", w.c_str(), ty, c); } } } }
    for (int j = 1; j <= 4; j++) printf("Lemma 2, all words with letters 0..%d to %d nodes, j=%d: cuts meeting the size conditions %ld, meeting all hypotheses %ld\n", K.top, N, j, sizeok[j], inst[j]); printf("conclusion false: %ld\n", bad); return bad > 0; }
  if (mode == "lemma3") { // surplus condition only (no condition on runs), and its size bound
    K.beta = A(2, 2); int extra = A(3, 1), smp = A(4, 20000); K.r0 = K.r1 = 1000; int n0 = 3 * K.beta + 6, j = K.beta + 3, m = 2 * n0 + 6 + 3 * K.beta; long cnt = 0, bad = 0, slack = 99, tight = 0; auto test = [&](const string& w) { Tree t(w); auto p = prefix(w); for (int ty = 0; ty < 2 * t.L; ty++) if (t.has(ty)) { Cut k = lemma3(t, p, ty); int nx = p[k.c][0] + p[k.c][1], s = min(nx, t.n - nx), n1 = (t.n - 6 - 3 * K.beta) / 2; bool ok = usable(t, p, ty, k.c, k.form, j) && s >= n1;
        int P = (k.c - 1) & 1, d = k.form == 1 ? t.F[1 - P] - p[k.c][1 - P] - p[k.c][P] : p[k.c][P] - (t.F[1 - P] - p[k.c][1 - P]);
#pragma omp critical
        { cnt++; bad += !ok; slack = min(slack, (long)s - n1); tight += d == j; } } };
    for (int n = m; n < m + extra; n++) { vector<tuple<string, int, int, int, int, int>> o; Stream s; s.n = n; s.prefixes(n, 0, 0, 0, 0, 0, o); long nw = 0;
#pragma omp parallel for schedule(dynamic, 64) reduction(+ : nw)
      for (size_t k = 0; k < o.size(); k++) if (get<1>(o[k]) == n) { nw++; test(get<0>(o[k])); } printf("Lemma 3, beta=%d, n=%d: all %ld words\n", K.beta, n, nw); }
    ready(m + 300, false); Rng g(5); for (int i = 0; i < smp; i++) test(rndword(m + g() % 300, g, false)); printf("   and %d random words of %d to %d nodes: (word, node) %ld, failures %ld, least slack in the piece size %ld, cuts with the difference exactly j %ld\n", smp, m, m + 299, cnt, bad, slack, tight); return bad > 0; }
  // base beta j n0 NT N3 r1 top : tables to NT, then the sizes to N3 (0 = 2 n0 + 5 + 3 beta); then random explicit labellings
  K.beta = A(2, 2); J = A(3, 5); N0 = A(4, 21); NT = A(5, 33); int N3 = A(6, 0); long R = A(7, 20000); K.top = A(8, 1); NX = A(9, 15); if (!N3) N3 = 2 * N0 + 5 + 3 * K.beta; long bad = tables(true); if (mode == "tables") return 0;
  if (mode == "lemma2t") { // Lemma 2 beyond the complete lists: whenever its hypotheses hold in the tables, joins alone (no search) must give the conclusion
    long size = 0, inst = 0, wrong = 0; vector<string> W; for (int n = NX + 1; n <= NT; n++) W.insert(W.end(), words[n].begin(), words[n].end());
#pragma omp parallel for schedule(dynamic) reduction(+ : size, inst, wrong)
    for (size_t k = 0; k < W.size(); k++) { const string& w = W[k]; Tab z(w); joins(z); auto p = prefix(w); for (int ty = 0; ty < 2 * z.L; ty++) if (z.t.has(ty)) { bool jz = Jh(z, ty, J); for (int c = 1; c < z.L; c++) for (int f : {1, 2}) if (usable(z.t, p, ty, c, f, J)) { size++; const Tab &x = T(w.substr(0, c)), &y = T(w.substr(c)); if (f == 1 ? Jh(y, ty - 2 * c, J) && Jh(x, 2 * (c - 1), J) : Jh(x, ty, J) && Jh(y, 0, J)) inst++, wrong += !jz; } } }
    printf("Lemma 2 from tables, beta=%d, j=%d, %d to %d nodes: cuts meeting the size conditions %ld, all hypotheses %ld, conclusion missed by joins %ld\n", K.beta, J, NX + 1, NT, size, inst, wrong); return wrong > 0; }
  for (int n = NT + 1; n <= N3; n++) bad += stream(n, n <= NT + 2);
  ready(500, true); FILE* dump = getenv("DUMP") ? fopen(getenv("DUMP"), "w") : 0; auto random = [&](int lo, int hi, long cnt, bool dem) { long wrong = 0, fail = 0;
#pragma omp parallel for schedule(dynamic) reduction(+ : wrong, fail)
    for (long k = 0; k < cnt; k++) { Rng g(k * 7919 + lo); int n = lo + g() % (hi - lo + 1); string w = rndword(n, g, true); Tree t(w); int u = g() % t.n, ty = t.type(u), x = g() % t.F[t.cls[u]], a = 0, b = 0; if (dem) { vector<pair<int, int>> d; demands(t.L, ty, [&](int p, int q) { d.push_back({p, q}); }); auto e = d[g() % d.size()]; a = e.first; b = e.second; }
      try { V o; if (dem) o = build(w, ty, x, a, b, g); else { const Tab& s = T(w); vector<pair<int, int>> c; for (int p = 0; p < s.F0; p++) for (U q = s.at(ty, p, x); q; q &= q - 1) c.push_back({p, __builtin_ctz(q)}); if (c.empty()) throw runtime_error("not full"); auto e = c[g() % c.size()]; o = derive(w, ty, e.first, x, e.second, g); } bool ok = good(w, ty, x, a, b, o); wrong += !ok; if (dump && k % 50 == 0) {
#pragma omp critical
          { fprintf(dump, "%s %d %d", w.c_str(), u < t.L ? u : ty, x); fprintf(dump, " %c", u < t.L ? 's' : 'l'); for (int z : o) fprintf(dump, " %d", z); fputc('\n', dump); } } } catch (exception& e) { fail++;
#pragma omp critical
        if (fail < 3) printf("  FAIL %s\n", e.what()); } }
    printf("explicit labellings, %d to %d nodes%s: asked %ld, not built %ld, wrong %ld\n", lo, hi, dem ? ", with demands" : " (fullness)", cnt, fail, wrong); bad += wrong + fail; };
  if (R) { if (K.beta == 2 && K.top == 1) random(16, 20, R, false); random(N0, NT, R, true); random(NT + 1, N3, R, true); random(N3 + 1, N3 + 60, R, true); random(200, 200, R / 4, true); random(500, 500, R / 40, true); printf("steps of the proof carried out %ld, table joins at sizes above %d %ld\n", litsteps.load(), NT, tabjoin.load());
    // consequence: two caterpillars of the class joined by any edge
    int lo = K.beta == 2 ? 16 : N0; long wrong = 0, fail = 0;
#pragma omp parallel for schedule(dynamic) reduction(+ : wrong, fail)
    for (long k = 0; k < R; k++) { Rng g(k * 104729 + 1); Tree t[2] = {Tree(rndword(lo + g() % 60, g, true)), Tree(rndword(lo + g() % 60, g, true))}; V p[2]; int v[2]; try { for (int i : {0, 1}) { v[i] = g() % t[i].n; int ty = t[i].type(v[i]), x = t[i].F[t[i].cls[v[i]]] - 1; if (i) x = 0; if (t[i].n < N0) { const Tab& s = T(t[i].w); bool h = false; for (int q = 0; q < s.F0 && !h; q++) if (U z = s.at(ty, q, x)) p[i] = derive(t[i].w, ty, q, x, __builtin_ctz(z), g), h = true; if (!h) throw runtime_error("not full"); } else { int a = 0, b = 0; demands(t[i].L, ty, [&](int c, int d) { a = c; b = d; }); p[i] = build(t[i].w, ty, x, a, b, g); } v[i] = uu(t[i], ty, p[i], x); }
        auto e = edges(t[0]); int m = t[0].n; for (auto f : edges(t[1])) e.push_back({f.first + m, f.second + m}); e.push_back({v[0], v[1] + m}); V side = t[0].cls, o = p[0]; bool flip = t[0].cls[v[0]] == t[1].cls[v[1]]; for (int u = 0; u < t[1].n; u++) { int s = t[1].cls[u] ^ flip; side.push_back(s); o.push_back(p[1][u] + t[0].F[s]); } wrong += !alpha(o.size(), e, side, o); } catch (exception& e) { fail++;
#pragma omp critical
        if (fail < 3) printf("  FAIL %s\n", e.what()); } }
    printf("two caterpillars of %d to %d nodes joined by a random edge: asked %ld, not built %ld, wrong %ld\n", lo, lo + 59, R, fail, wrong); bad += wrong + fail; }
  if (dump) fclose(dump); puts(bad ? "CHECK FAILED" : "CHECK PASSED"); return bad > 0; }
