// Reader B's check of Statement T (notes/proofs/lobster_anyletters_26dec.md).  It searches for nothing: it reads
//   BLOCKS   lines  "x y sg p q P Q places"  (y read from the outer end of the word; places in base 36, node by node)
//   LABELS   lines  "word p q places"
// tests every line from the definition, and then does the whole argument again: base 19..25, step for n >= 38, parity, base 26..37.
// usage: check BLOCKS LABELS          (make.cpp includes this file and fills the two lists)
#include <bits/stdc++.h>
#include <atomic>
#include <mutex>
#include <thread>
using namespace std; typedef unsigned long long U; typedef unsigned u32; typedef vector<int> W;
static const int INF = 1000, N0 = 25;                       // INF stands for "every n >= 38"
template <class F> void par(size_t n, F fn) { atomic<size_t> nx{0}; vector<thread> t;
  for (unsigned k = 0; k < thread::hardware_concurrency(); k++) t.emplace_back([&] { size_t i; while ((i = nx++) < n) fn(i); }); for (auto &x : t) x.join(); }
static string str(const W &w) { string s; for (int l : w) s += char('0' + l); return s; }
static W word(const string &s) { W w; for (char c : s) w.push_back(c - '0'); return w; }
static bool classK(const W &w) { for (size_t i = 2; i < w.size(); i++) if (!w[i] && !w[i-1] && !w[i-2]) return false; return true; }
static int size(const W &w) { int n = 0; for (int l : w) n += l + 1; return n; }
// ---- the tree of a word: spine node, then its leaf or the two nodes of its leg, letter by letter; the first spine node is on side s
struct Tree { vector<int> side, deg; vector<array<int,2>> edge; vector<int> spine; int cnt[2] = {0, 0};
  int node(int s) { side.push_back(s); deg.push_back(0); cnt[s]++; return side.size() - 1; }
  void join(int a, int b) { edge.push_back({a, b}); deg[a]++; deg[b]++; }
  void add(const W &w, int s) { int last = -1; for (int l : w) { int v = node(s); if (last >= 0) join(last, v); last = v; spine.push_back(v);
      if (l) { int u = node(1 - s); join(v, u); if (l == 2) join(u, node(s)); } s = 1 - s; } } };
// ---- definitions, tested
static bool lowPlaces(const Tree &T, const vector<int> &f) { U u[2] = {0, 0}; if (f.size() != T.side.size()) return false;
  for (size_t v = 0; v < f.size(); v++) { int s = T.side[v]; if (f[v] < 0 || f[v] >= T.cnt[s] || (u[s] >> f[v] & 1)) return false; u[s] |= 1ull << f[v]; } return true; }
static bool lowSums(const Tree &T, const vector<int> &f) { U m = 0; for (auto &e : T.edge) { int s = f[e[0]] + f[e[1]]; if (m >> s & 1) return false; m |= 1ull << s; } return m == (1ull << T.edge.size()) - 1; }
static bool alpha(const W &w, int p, int q, const vector<int> &f) { Tree T; T.add(w, 0); return classK(w) && lowPlaces(T, f) && lowSums(T, f) && f[T.spine[0]] == p && f[T.spine.back()] == q; }
static bool inT(int p, int q) { int a = min(p, q), b = max(p, q); return a <= 4 && !(a == 0 && b <= 4); }
struct Block { W x, y; int sg, p, q, P, Q; vector<int> f; };
static bool blockOK(const Block &b) { Tree T; T.add(b.x, 0); int xl = T.spine.back(), ns = T.spine.size(); T.add(b.y, b.sg); int yo = T.spine[ns], yl = T.spine.back();
  if (b.x.empty() || b.y.empty() || !lowPlaces(T, b.f) || !lowSums(T, b.f) || b.f[0] != b.p || b.f[yo] != b.q) return false;
  int a = T.cnt[T.side[xl]] - 1 - b.f[xl], c = T.cnt[T.side[yl]] - 1 - b.f[yl]; if (T.side[xl] == T.side[yl] && b.P == b.Q) return false;
  return inT(b.P, b.Q) && b.P <= 5 && b.Q <= 5 && ((b.P == a - 1 && b.Q == c) || (b.P == a && b.Q == c - 1)); }
// ---- the count mod 2 with forcing (section 2 of the proof); conflicts of forced places are counted, none may occur
static atomic<long> conflicts{0};
static bool excluded(const W &w, int p, int q) { static thread_local Tree T; static thread_local W old; static thread_local bool never; int m = w.size();
  if (w != old) { T = Tree(); T.add(w, 0); old = w; never = false; bool h[2][2] = {{0,0},{0,0}}; vector<char> may(T.side.size()); for (int i = 0; i < m; i++) if (i < 3 || i >= m - 3) may[T.spine[i]] = 1; // only these can be known
    for (size_t v = 0; v < may.size(); v++) if (!may[v]) h[T.side[v]][T.deg[v] == 2] = true; never = (h[0][0] && h[0][1]) || (h[1][0] && h[1][1]); } int k[400]; int n = T.side.size(); for (int v = 0; v < n; v++) k[v] = -1; bool bad = false;
  auto set = [&](int v, int x) { if (k[v] >= 0 && k[v] != x) bad = true; k[v] = x; }; set(T.spine[0], p); set(T.spine[m-1], q);
  for (int e = 0; e < 2; e++) { auto at = [&](int i) { return e ? m - 1 - i : i; }; if (m < 3 || w[at(0)]) continue; int v = T.spine[at(0)], u = T.spine[at(1)], t = T.spine[at(2)], s = T.side[v], x = e ? q : p;
    if (x == 0) { set(u, 0); if (w[at(1)] == 0) set(t, 1); } if (x == T.cnt[s] - 1) { set(u, T.cnt[1-s] - 1); if (w[at(1)] == 0) set(t, T.cnt[s] - 2); } }
  if (bad) { conflicts += n >= 19; return true; } if (never) return false;
  int sum = 0; for (int s = 0; s < 2; s++) { bool two = true, odd = true; int a = 0, b = 0; for (int v = 0; v < n; v++) if (T.side[v] == s) { if (T.deg[v] == 2) { if (k[v] < 0) two = false; else a += k[v]; } else { if (k[v] < 0) odd = false; else b += k[v]; } }
    if (two) sum += a; else if (odd) sum += T.cnt[s] * (T.cnt[s] - 1) / 2 - b; else return false; }
  return (sum - (T.cnt[0] - 1) * (T.cnt[1] - 1)) & 1; }
// ---- all words of class K with at most N0 nodes, numbered; number 0 is the empty word
struct Trie { vector<array<int,3>> ch; vector<int> up; vector<char> let, sz, len, c0; vector<vector<int>> by;
  bool legal(int i, int l) const { return l || len[i] < 2 || let[i] || let[up[i]]; }
  Trie() { by.resize(N0 + 1); auto mk = [&](int u, int l, int z, int L, int c) { ch.push_back({-1,-1,-1}); up.push_back(u); let.push_back(l); sz.push_back(z); len.push_back(L); c0.push_back(c); by[z].push_back(ch.size() - 1); return (int)ch.size() - 1; };
    mk(0, 9, 0, 0, 0); for (int n = 0; n <= N0; n++) for (size_t t = 0; t < by[n].size(); t++) { int i = by[n][t]; for (int l = 0; l < 3; l++) if (n + l + 1 <= N0 && legal(i, l)) { int j = mk(i, l, n + l + 1, len[i] + 1, c0[i] + (len[i] % 2 ? l > 0 : 1 + (l == 2))); ch[i][l] = j; } } }
  W w(int i) const { W r; for (; i; i = up[i]) r.push_back(let[i]); reverse(r.begin(), r.end()); return r; }
  int id(const W &w) const { int i = 0; for (int l : w) { if (i < 0) return -1; i = ch[i][l]; } return i; }
  int last(int i) const { return (len[i] - 1) & 1; }                       // side of the last spine node (first one: side 0)
  int cnt(int i, int s) const { return s ? sz[i] - c0[i] : c0[i]; } } static const R;
static const int AM = 18; static vector<array<u32,AM>> met;                 // met[i][p]: bits q shown so far
// ---- the two lists
struct Key { static U b(int x, int y, int sg, int p, int q) { return ((((U)x << 24 | (U)y) << 1 | sg) << 3 | p) << 4 | q; } };
static unordered_map<U, vector<array<int,3>>> B; static vector<Block> blk; // key -> (P, Q, number)
static unordered_map<string, vector<int>> Lab; static string lk(const W &w, int p, int q) { return str(w) + " " + to_string(p) + " " + to_string(q); }
static void addBlock(const Block &b) { auto &v = B[Key::b(R.id(b.x), R.id(b.y), b.sg, b.p, b.q)]; for (auto &e : v) if (e[0] == b.P && e[1] == b.Q) return; v.push_back({b.P, b.Q, (int)blk.size()}); blk.push_back(b); }
// ---- hooks: the maker fills gaps here; the checker leaves them empty
static function<bool(const W &, int, int)> findLabel = [](const W &, int, int) { return false; };
static function<bool(int, int, int, int, int, int, bool)> findBlock = [](int, int, int, int, int, int, bool) { return false; };
static function<bool(const W &, int, int, int, int)> findTool = [](const W &, int, int, int, int) { return false; };
static mutex mu; static atomic<long> bad{0}; static void fail(const string &s) { if (bad++ < 40) { lock_guard<mutex> g(mu); printf("OPEN %s\n", s.c_str()); } }
// ==== 1. words of 1 to 25 nodes: joining, turning, blocks around shorter words, stored labellings
static bool viaBlockExact(const W &w, const vector<int> &pre, const vector<int> &suf, int p, int q, int maxM) { int m = w.size(), sg = (m - 1) & 1, n = size(w); if (p > 4 || q > 11) return false;
  for (int i = 1; i < m && pre[i] >= 0 && R.sz[pre[i]] < 19; i++) for (int j = 1; i + j < m && suf[j] >= 0 && R.sz[suf[j]] + R.sz[pre[i]] <= 19; j++) { int k = R.sz[pre[i]] + R.sz[suf[j]]; if (n - k > maxM) continue;
    auto it = B.find(Key::b(pre[i], suf[j], sg, p, q)); if (it == B.end()) continue; int M = R.id(W(w.begin() + i, w.end() - j)); for (auto &e : it->second) if (met[M][e[0]] >> e[1] & 1) return true; } return false; }
static void ends(const W &w, vector<int> &pre, vector<int> &suf) { int m = w.size(); pre.assign(m + 1, 0); suf.assign(m + 1, 0); for (int i = 0; i < m; i++) { pre[i+1] = pre[i] < 0 ? -1 : R.ch[pre[i]][w[i]]; suf[i+1] = suf[i] < 0 ? -1 : R.ch[suf[i]][w[m-1-i]]; } }
static void small(int N) { met.assign(R.ch.size(), {}); met[R.ch[0][0]][0] = 1; long asked = 0, exT = 0, op = 0;
  for (int n = 2; n <= N; n++) { auto &L = R.by[n]; atomic<long> ask{0}, ex{0}, lb{0}, bk{0}, exm{0};
    par((L.size() + 255) / 256, [&](size_t z) { for (size_t t = z * 256; t < min(L.size(), z * 256 + 256); t++) { int i = L[t]; W w = R.w(i); vector<int> pre, suf; ends(w, pre, suf); int m = w.size(), ls = R.last(i); auto &a = met[i];
        if (m == 1) { continue; } // two or three nodes at one spine node: p = q, not used by joining below
        for (int c = 1; c < m; c++) { int x = pre[c], yr = suf[m-c], z2 = R.last(x), P = R.cnt(x, z2), G = R.cnt(x, ls); if (R.len[x] == 1) { /* one spine node: both ends the same node */
              for (int p = 0; p < P; p++) if (met[x][p] >> p & 1) { int d = P - 1 - p; int y = R.id(W(w.begin() + c, w.end())); if (d < R.c0[y]) a[p] |= met[y][d] << G; } continue; }
            int y = R.id(W(w.begin() + c, w.end())); (void)yr; for (int p = 0; p < R.c0[x]; p++) for (int d = 0; d < min<int>(P, R.c0[y]); d++) if (met[x][p] >> (P - 1 - d) & 1) a[p] |= met[y][d] << G; } } });
    par((L.size() + 63) / 64, [&](size_t z) { for (size_t t = z * 64; t < min(L.size(), z * 64 + 64); t++) { int i = L[t]; W w = R.w(i); int m = w.size(); W v(w.rbegin(), w.rend()); int j = R.id(v); if (j < i) continue;
        int A = R.c0[i], C = R.cnt(i, R.last(i)); bool same = m % 2; auto &a = met[i], &b = met[j]; vector<int> pre, suf; ends(w, pre, suf);
        auto set = [&](int p, int q) { a[p] |= 1u << q; b[q] |= 1u << p; a[A-1-p] |= 1u << (C-1-q); b[C-1-q] |= 1u << (A-1-p); };
        auto lab = [&](int p, int q) { return Lab.count(lk(w, p, q)) || Lab.count(lk(v, q, p)) || Lab.count(lk(w, A-1-p, C-1-q)) || Lab.count(lk(v, C-1-q, A-1-p)); };
        for (int p = 0; p < A; p++) for (int q = 0; q < C; q++) if ((a[p] >> q & 1) || (b[q] >> p & 1)) set(p, q);
        for (int p = 0; p < A; p++) for (int q = 0; q < C; q++) { if (m == 1 ? p != q : same && p == q) continue; bool T = inT(p, q) || inT(A-1-p, C-1-q); if (n >= 17 && !T) continue;
            bool e = m > 1 && excluded(w, p, q); if (n >= 19) { ask++; ex += e; } if (a[p] >> q & 1) { exm += e; continue; } if (e) continue;
            if (n >= 19 && (viaBlockExact(w, pre, suf, p, q, N0) || viaBlockExact(v, suf, pre, q, p, N0) || viaBlockExact(w, pre, suf, A-1-p, C-1-q, N0) || viaBlockExact(v, suf, pre, C-1-q, A-1-p, N0))) { bk++; set(p, q); continue; }
            if (lab(p, q) || findLabel(w, p, q)) { lb++; set(p, q); } else if (n >= 19) fail(lk(w, p, q)); } } });
    if (n >= 19) printf("n=%d words %zu, pairs of T (up to turning the word) %ld, excluded %ld, by a block %ld, stored labellings %ld\n", n, L.size(), (long)ask, (long)ex, (long)bk, (long)lb); if (exm) fail("an excluded pair is met"); fflush(stdout); asked += ask; exT += ex; op += lb; }
  printf("19 to 25 nodes: %ld pairs asked, %ld excluded, none open unless listed\n", asked, exT); }
// ==== 2. one tool for (w, p, q) with a rest of at least 19 nodes whose pair is in T and not excluded
static bool restOK(const W &w, int i, int j, int P, int Q) { W r(w.begin() + i, w.end() - j); int s = (r.size() - 1) & 1; if (P < 0 || Q < 0 || !inT(P, Q) || (s == 0 && P == Q)) return false; return !excluded(r, P, Q); }
static bool tool(const W &w, const vector<int> &pre, const vector<int> &suf, int n, int p, int q) { int m = w.size(), sg = (m - 1) & 1;
  for (int i = 1; i < m && pre[i] >= 0 && R.sz[pre[i]] <= 19 && n - R.sz[pre[i]] >= 19; i++) { int x = pre[i], P = R.cnt(x, R.last(x)), G = R.cnt(x, sg); if (q >= G) for (int d = 0; d <= (q <= 11 ? 5 : 4) && d < P; d++) if ((met[x][p] >> (P-1-d) & 1) && restOK(w, i, 0, d, q - G)) return true; }
  if (q <= 11) for (int i = 1; i < m && pre[i] >= 0 && R.sz[pre[i]] < 19; i++) for (int j = 1; i + j < m && suf[j] >= 0; j++) { int k = R.sz[pre[i]] + R.sz[suf[j]]; if (k > 19 || n - k < 19) break; auto it = B.find(Key::b(pre[i], suf[j], sg, p, q)); if (it != B.end()) for (auto &e : it->second) if (restOK(w, i, j, e[0], e[1])) return true; } return false; }
struct Count { atomic<long> asked{0}, ex{0}, tl{0}, cut{0}, lab{0}, block{0}; };
static void settle(const W &w, int p, int q, bool big, Count &c) { int m = w.size(), n = size(w), sg = (m - 1) & 1; int cn[2] = {0, 0}; for (int i = 0; i < m; i++) { cn[i&1] += 1 + (w[i] == 2); cn[1-(i&1)] += w[i] > 0; } if (p >= cn[0] || q >= cn[sg] || (!sg && p == q)) return;
  c.asked++; vector<int> pre, suf; ends(w, pre, suf);
  if (!big) for (int i = 1; i < m; i++) { int x = pre[i], yr = suf[m-i]; if (x < 0 || yr < 0) continue; int P = R.cnt(x, R.last(x)), G = R.cnt(x, sg); if (q < G) continue; u32 dm = met[yr][q-G]; u32 r = met[x][p]; for (int d = 0; d < P; d++) if ((r >> (P-1-d) & 1) && (dm >> d & 1)) { c.cut++; return; } }
  if (excluded(w, p, q)) { c.ex++; return; }
  if (tool(w, pre, suf, n, p, q)) { c.tl++; return; } if (!big && viaBlockExact(w, pre, suf, p, q, N0)) { c.block++; return; }
  if (big) { if (!findTool(w, p, q, sg, n)) fail("no tool " + lk(w, p, q)); return; }
  if (Lab.count(lk(w, p, q)) || findLabel(w, p, q)) { c.lab++; return; } fail(lk(w, p, q)); }
// ==== 3. every way of reading letters from both ends
struct Used { set<array<int,3>> cut; set<int> block; };                    // cuts (x, p, d); blocks by number
static void walk(int n, Used &U0, vector<array<int,5>> &open) { int mt = min(19, n - 19); struct J { int p, q, sg; }; vector<J> js; for (int p = 0; p <= 4; p++) for (int q = max(p, p ? 1 : 5); q <= (n == INF ? 30 : 26); q++) for (int sg = 0; sg < 2; sg++) if (sg || p != q) js.push_back({p, q, sg});
  atomic<long> closed{0}; par(js.size(), [&](size_t z) { auto [p, q, sg] = js[z]; Used u; vector<array<int,5>> op; long cl = 0; bool far = q >= 12;
    auto cut = [&](int x) { int P = R.cnt(x, R.last(x)), G = R.cnt(x, sg); if (q < G) return false; bool same = (1 - R.last(x)) == sg; for (int d = 0; d <= (far ? 4 : 5) && d < P; d++) if (met[x][p] >> (P-1-d) & 1) { int Q = q - G; if (q == 30 && Q < 5) { fail("q=30 is not above every G"); } if (inT(d, Q) && !(same && d == Q)) { u.cut.insert({x, p, d}); return true; } } return false; };
    auto block = [&](int x, int y) { if (!x || !y || R.sz[x] + R.sz[y] > mt) return false; auto it = B.find(Key::b(x, y, sg, p, q)); if (it == B.end()) return findBlock(x, y, sg, p, q, mt, false); u.block.insert(it->second[0][2]); return true; };
    function<void(int,int,bool,bool)> rec = [&](int x, int y, bool fx, bool fy) { if (fx && fy) { if (!far && op.size() < 3000 && findBlock(x, y, sg, p, q, mt, true)) { cl++; return; } op.push_back({x, y, p, q, sg}); return; }
      bool front = !fx && (fy || R.sz[x] <= R.sz[y]); int v = front ? x : y; bool stop = false;
      for (int l = 0; l < 3; l++) { if (!R.legal(v, l)) continue; if (R.sz[v] + l + 1 > mt) { stop = true; continue; } int c = R.ch[v][l]; bool ok = false; if (front) { ok = cut(c); if (!far) for (int b = y; b && !ok; b = R.up[b]) ok = block(c, b); } else for (int a = x; a && !ok; a = R.up[a]) ok = block(a, c);
        if (ok) cl++; else if (front) rec(c, y, false, fy); else rec(x, c, fx, false); }
      if (stop) { if (front) rec(x, y, true, fy); else rec(x, y, fx, true); } };
    rec(0, 0, false, far); closed += cl; lock_guard<mutex> g(mu); U0.cut.insert(u.cut.begin(), u.cut.end()); U0.block.insert(u.block.begin(), u.block.end()); open.insert(open.end(), op.begin(), op.end()); });
  printf("%s: %zu pairs of places, %ld branches closed, %zu left open; tools used: %zu cuts, %zu blocks\n", n == INF ? "n >= 38" : ("n = " + to_string(n)).c_str(), js.size(), (long)closed, open.size(), U0.cut.size(), U0.block.size()); map<array<int,3>, int> by; for (auto &o : open) by[{o[2], o[3], o[4]}]++; if (n == INF) for (auto &[k, c] : by) printf("   open (%d,%d) %s: %d\n", k[0], k[1], k[2] ? "other side" : "same side", c); fflush(stdout); }
// a word that starts with x and ends with y (a branch left open): every middle that does not let the branch go on
static void fill(int n, const array<int,5> &o, Count &c) { int mt = n - 19; auto [x, y, p, q, sg] = o; bool far = q >= 12; W w = R.w(x), yr = R.w(y); W tail(yr.rbegin(), yr.rend()); int left = n - R.sz[x] - R.sz[y], sx = R.sz[x], sy = R.sz[y]; size_t x0 = w.size();
  function<void(int)> rec = [&](int r) { if (r == 0) { if (!far && w.size() > x0 && sy + w.back() + 1 <= mt) return; if (w.size() == x0) { if (!tail.empty()) return fail("empty middle"); } W v = w; v.insert(v.end(), tail.begin(), tail.end()); if ((int)((v.size() - 1) & 1) != sg || !classK(v)) return; settle(v, p, q, false, c); return; }
    for (int l = 0; l < 3 && l < r; l++) { if (w.size() == x0 && sx + l + 1 <= mt) continue; if (!l && w.size() > 1 && !w.back() && !w[w.size()-2]) continue; w.push_back(l); rec(r - l - 1); w.pop_back(); } }; rec(left); }
// ==== 4. rests that the count mod 2 excludes
struct Ex { int P, Q; }; static vector<pair<W, vector<Ex>>> rests;         // every word of 19..46 nodes with an excluded pair of T that a tool can ask for
static int MMAX = 46;                                                     // largest rest looked at by the parity part
static void boundRests() { set<W> S; mutex m2; for (int n = 19; n <= 24; n++) par(R.by[n].size(), [&](size_t t) { int i = R.by[n][t]; W w = R.w(i); int A = R.c0[i], C = R.cnt(i, R.last(i)); for (int p = 0; p < A; p++) for (int q = 0; q < C; q++) if (min(p, q) <= 4 && inT(p, q) && !(w.size() % 2 && p == q) && excluded(w, p, q)) { lock_guard<mutex> g(m2); S.insert(w); return; } });
  size_t s1 = S.size(); vector<W> e{{}}; for (size_t i = 0; i < e.size(); i++) if (e[i].size() < 3) for (int l = 0; l < 3; l++) { W a = e[i]; a.push_back(l); e.push_back(a); }
  for (auto &a : e) for (auto &b : e) for (int ty = 0; ty < 3; ty++) for (int L = 1; L < 50; L++) { W w = a; for (int i = 0; i < L; i++) w.push_back(ty == 2 ? 1 : ((i + ty) & 1) * 2); w.insert(w.end(), b.begin(), b.end()); int n = size(w); if (n > MMAX) break; if (n >= 19 && classK(w)) S.insert(w); }
  int least = 99; long pairs = 0; for (auto &w : S) { Tree T; T.add(w, 0); int sg = (w.size() - 1) & 1; vector<Ex> v; for (int P = 0; P < T.cnt[0]; P++) for (int Q = 0; Q < T.cnt[sg]; Q++) if (inT(P, Q) && !(!sg && P == Q) && excluded(w, P, Q)) v.push_back({P, Q}); if (v.empty()) continue; pairs += v.size(); if (size(w) >= 39 && size(w) <= 46) least = min(least, min(T.cnt[0], T.cnt[1])); rests.push_back({w, v}); }
  printf("words with an excluded pair of T: %zu at 19..24 nodes among all words; %zu at 19..%d nodes, %ld pairs; smallest side of such a word with 39..46 nodes: %d\n", s1, rests.size(), MMAX, pairs, least); if (least < 17) fail("side"); }
static void sweep(int n, const Used &u) { Count c; vector<array<int,3>> cu(u.cut.begin(), u.cut.end()); vector<int> bl(u.block.begin(), u.block.end()); auto okn = [&](int m) { return n == INF ? m >= 38 : m == n; };
  par(rests.size(), [&](size_t z) { auto &[r, v] = rests[z]; int m = size(r), rs = (r.size() - 1) & 1; set<string> done; auto ask = [&](const W &w, int p, int q) { if (!classK(w)) return; if (done.insert(lk(w, p, q)).second) settle(w, p, q, n == INF, c); };
    for (auto &[x, p, d] : cu) { if (!okn(m + R.sz[x])) continue; W w = R.w(x); int sg = (R.last(x) + 1 + rs) & 1, G = R.cnt(x, sg); w.insert(w.end(), r.begin(), r.end()); for (auto &e : v) if (e.P == d && (d < 5 || e.Q + G <= 11) && inT(p, e.Q + G) && e.Q + G >= p && !(!sg && p == e.Q + G)) ask(w, p, e.Q + G); }
    for (int i : bl) { auto &b = blk[i]; if (!okn(m + size(b.x) + size(b.y)) || (int)((b.x.size() + b.y.size() + r.size() - 1) & 1) != b.sg) continue; for (auto &e : v) if (e.P == b.P && e.Q == b.Q) { W w = b.x; w.insert(w.end(), r.begin(), r.end()); w.insert(w.end(), b.y.rbegin(), b.y.rend()); ask(w, b.p, b.q); } } });
  printf("   a used tool meets an excluded rest: %ld (word, pair); excluded themselves %ld, another tool %ld, exact pieces %ld, stored %ld\n", (long)c.asked, (long)c.ex, (long)c.tl, c.cut + c.block, (long)c.lab); fflush(stdout); }
static double now() { static auto t0 = chrono::steady_clock::now(); return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); }
static void sides() { // smallest side of a word of class K with n nodes, n = 19..60, by how many spine ends lie on it; by listing the states (nodes, side now, count, zeros)
  map<array<int,4>, int> lv[61]; for (int f = 0; f < 2; f++) for (int l = 0; l < 3; l++) lv[l+1][{f, f, l == 0, 0}] = f ? 1 + (l == 2) : l > 0; int lo[3] = {99, 99, 99}, lo22 = 99, hi = 0; for (int n = 1; n <= 60; n++) for (auto &[k, c] : lv[n]) { if (n >= 19) lo[k[0] + k[1]] = min(lo[k[0] + k[1]], c); if (n >= 22) lo22 = min(lo22, c); if (n <= 37) hi = max(hi, n - c);
      for (int l = 0; l < 3; l++) if ((l || k[2] < 2) && n + l + 1 <= 60) { int s = 1 - k[1]; array<int,4> t{k[0], s, l ? 0 : k[2] + 1, 0}; int v = c + (s ? 1 + (l == 2) : l > 0); auto it = lv[n+l+1].find(t); if (it == lv[n+l+1].end() || it->second > v) lv[n+l+1][t] = v; } }
  printf("smallest side at 19..60 nodes: %d with no spine end on it, %d with one, %d with both; at 22..60 nodes: %d; largest side to 37 nodes: %d\n", lo[0], lo[1], lo[2], lo22, hi); if (hi > 27 || lo[0] < 6 || lo[1] < 7 || lo[2] < 7 || lo22 < 7) fail("side size"); }
static void readLists(char **v) { setvbuf(stdout, 0, _IOLBF, 0); now(); auto pl = [](const string &s) { vector<int> f; for (char c : s) f.push_back(c <= '9' ? c - '0' : c - 'a' + 10); return f; }; string s; { ifstream f(v[1]); while (getline(f, s)) { stringstream t(s); string x, y, g; Block b; t >> x >> y >> b.sg >> b.p >> b.q >> b.P >> b.Q >> g; b.x = word(x); b.y = word(y); b.f = pl(g); if (!blockOK(b) || size(b.x) + size(b.y) > 19) fail("block " + s); else addBlock(b); } }
  ifstream f(v[2]); long k = 0; while (getline(f, s)) { stringstream t(s); string w, g; int p, q; t >> w >> p >> q >> g; vector<int> a = pl(g); if (!alpha(word(w), p, q, a)) fail("labelling " + s); else { Lab[lk(word(w), p, q)] = {}; k++; } } printf("read and tested: %zu blocks, %ld labellings\n", blk.size(), k); }
static void all(int n1 = 26, int n2 = 37, int N = N0) { sides(); small(N); boundRests(); { Used u; vector<array<int,5>> o; walk(INF, u, o); for (auto &a : o) fail("branch " + str(R.w(a[0])) + " | " + str(R.w(a[1])) + " (" + to_string(a[2]) + "," + to_string(a[3]) + ")"); sweep(INF, u); }
  for (int n = n1; n <= n2; n++) { Used u; vector<array<int,5>> o; walk(n, u, o); Count c; par(o.size(), [&](size_t i) { fill(n, o[i], c); }); printf("   open branches filled in: %ld (word, pair); two exact pieces %ld, excluded %ld, tool %ld, block %ld, stored labelling %ld   [%.0f s]\n", (long)c.asked, (long)c.cut, (long)c.ex, (long)c.tl, (long)c.block, (long)c.lab, now()); sweep(n, u); }
  printf("forced places in conflict: %ld\n", (long)conflicts); printf(bad ? "NOT COMPLETE: %ld open\n" : "ALL SHOWN (%ld open)\n", (long)bad); }
#ifndef MAKE
int main(int, char **v) { readLists(v); all(); return bad != 0; }
#endif
