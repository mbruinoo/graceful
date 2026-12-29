// Reader B's check of ../long_arms_12_B_29dec.md: whole trees built by the proof and tested from the definition.
// Own code throughout (rough rule, cuts, end places, piece labeller, test); no earlier program is included.
//   ./build TOPW E SEED NZ [noD | two]     height 2: a kind-N junction over a kind-F junction.
//   TOPW = nodes on the top parent stretch (the lower one has 4*TOPW = W, end stretches have at least R*W, R = env R or 400)
//   E = colour bound e of the words; NZ = number of root positions tried (0 = only the rough test of every row)
//   noD: control, joining edges computed as if every block had equal colours. two: control, no three-piece places.
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
static mt19937_64 RNG(1);
static ll rnd(ll a, ll b) { return a + (ll)(RNG() % (unsigned long long)(b - a + 1)); }
#define REQ(c, ...) do { if (!(c)) { printf("FAIL: "); printf(__VA_ARGS__); printf("\n"); exit(1); } } while (0)

// ---------------------------------------------------------------- words
struct Stretch {
  vector<uint8_t> w; vector<uint32_t> nd, c0;   // prefix: nodes, nodes of the colour of letter 0
  int col0 = 0; ll off = 0;                     // colour of letter 0; number of its first node in the tree
  ll nodes() const { return nd.back(); }
};
static void letterCounts(int l, int &own, int &oth) { own = 1 + (l == 2) + 2 * (l == 3); oth = (l > 0); }
// random word with about len nodes: no 000, colour difference of every initial part at most e
static Stretch randomStretch(ll len, int e) {
  Stretch s; s.nd = {0}; s.c0 = {0}; int diff = 0, zeros = 0, odd = 0, alt = 0;
  while ((ll)s.nd.back() < len) {
    int i = s.w.size(), l, own, oth, d, tries = 0;
    for (;; tries++) {
      if (tries == 60) break;
      l = RNG() % 4; letterCounts(l, own, oth); d = (i & 1) ? oth - own : own - oth;
      if (abs(diff + d) <= e && !(l == 0 && zeros == 2) && !((l & 1) && odd >= 12) && !(!(l & 1) && alt >= 12 && s.w.back() != l)) break; }
    if (tries == 60) {                                       // dead end: take letters back and go on
      for (int k = 0; k < 20 && !s.w.empty(); k++) { int j = s.w.size() - 1, o, t; letterCounts(s.w[j], o, t); diff -= (j & 1) ? t - o : o - t; s.w.pop_back(); s.nd.pop_back(); s.c0.pop_back(); }
      zeros = odd = alt = 0;
      for (size_t j = 0; j < s.w.size(); j++) { int x = s.w[j]; zeros = x == 0 ? zeros + 1 : 0; odd = (x & 1) ? odd + 1 : 0; alt = (x & 1) ? 0 : (alt && s.w[j - 1] != x) ? alt + 1 : 1; }
      continue;
    }
    odd = (l & 1) ? odd + 1 : 0; alt = (l & 1) ? 0 : (alt && s.w.back() != l) ? alt + 1 : 1;
    diff += d; zeros = l == 0 ? zeros + 1 : 0;
    s.w.push_back(l); s.nd.push_back(s.nd.back() + l + 1); s.c0.push_back(s.c0.back() + ((i & 1) ? oth : own));
  }
  return s;
}
static void checkWord(const Stretch &s, size_t from, size_t to) {   // condition 5 on a piece: no 15 letters all 1/3 or 0/2 in turn
  int odd = 0, alt = 0;
  for (size_t i = from; i < to; i++) {
    int l = s.w[i]; odd = (l == 1 || l == 3) ? odd + 1 : 0;
    alt = (l == 0 || l == 2) ? ((alt && s.w[i - 1] != l) ? alt + 1 : 1) : 0;
    REQ(odd < 15 && alt < 15, "condition 5 broken by the random word");
  }
}

// ---------------------------------------------------------------- the tree of branches
struct Br { bool end; ll size, w = 0, m = 0, c = 0, d = 0; Br *k[2] = {0, 0}; int st = -1, ucol = 0; bool kindN = false; };
static ll W_, MU_;
static bool THREE = true;
static Br *S_(Br *N) { return N->k[0]->size <= N->k[1]->size ? N->k[0] : N->k[1]; }
static Br *B_(Br *N) { return N->k[0]->size <= N->k[1]->size ? N->k[1] : N->k[0]; }
static ll alphaOf(Br *X) { return X->end ? X->m : max(0LL, X->c - X->w + X->m); }
static ll betaOf(Br *X) { return X->end ? X->m : X->d + X->m; }
static void setup(Br *N, ll above) {
  N->m = MU_ + above;
  if (N->end) { N->c = N->d = N->m; return; }
  for (auto k : N->k) setup(k, above + N->w);
  Br *S = S_(N), *B = B_(N); ll D = B->size - S->size; N->size = S->size + B->size + N->w;
  N->kindN = D < 50 * W_;
  if (N->kindN) {
    REQ((S->end || !S->kindN) && (B->end || !B->kindN), "kind N over kind N");
    N->c = N->w + max(S->c, N->w + betaOf(B) - D); N->d = max(S->d, alphaOf(B) - D);
  } else { REQ(4 * D <= S->size, "D > S/4"); N->c = N->w + S->c; N->d = S->d; }
  REQ(N->c <= 5 * W_ && N->d <= 5 * W_, "margins");
}
static bool holeP(Br *X, ll t) { return !X->end && X->kindN && llabs(2 * t - X->size) <= 14 * W_; }
static bool holeF(Br *X, ll x) { return !X->end && X->kindN && llabs(2 * x - X->size) <= 17 * W_; }
static bool inPos(Br *X, ll t) {
  if (X->end) {
    ll s = X->size, m = X->m;
    bool two = t == s || (m <= t && 2 * t <= s - m) || (2 * t >= s + m && t <= s - m);
    return two || (THREE && 3 * m <= t && t <= s - 2 * m);
  }
  return X->c <= t && t <= X->size - X->d && !holeP(X, t);
}
static bool inFr(Br *X, ll x) { ll a = alphaOf(X), b = betaOf(X); return a <= x && x <= X->size - b && !holeF(X, x); }

// ---------------------------------------------------------------- rough labellings
enum How { BOT, TOP, FREE, UNUSED, JUN };
struct End { int blk; int which; How how; ll off; };          // which: 0 first letter of the piece, 1 last
struct Edge { End a, b; };
struct Block { bool jun; int st; Br *br; ll lo, hi; int ucol; };  // piece: nodes [lo,hi] (rough) of the stretch
struct Rough { vector<Block> blk; vector<Edge> ed; vector<int> order; vector<int> up; };
static int newBlock(Rough &R, Block b) { R.blk.push_back(b); R.up.push_back(-1); return R.blk.size() - 1; }
static vector<ll> positions(const Rough &R, const vector<int> &ord) {
  vector<ll> pos(R.blk.size(), 0); ll at = 0;
  for (int b : ord) { pos[b] = at; if (!R.blk[b].jun) at += R.blk[b].hi - R.blk[b].lo; }
  return pos;
}
static int THREES;
// labelling of X with root on top at t, appended into R; returns the blocks in order and the root block
struct Lab { vector<int> order; int root; int rootWhich; };
static Lab buildTop(Rough &R, Br *X, ll t, int prefer3);
static Lab buildEnd(Rough &R, Br *X, ll t, int prefer3) {
  ll s = X->size, a = X->m;
  bool two = t == s || (a <= t && 2 * t <= s - a) || (2 * t >= s + a && t <= s - a);
  bool three = THREE && 3 * a <= t && t <= s - 2 * a;
  REQ(two || three, "end stretch: t=%lld not available, s=%lld m=%lld", t, s, a);
  if (t == s) { int A = newBlock(R, {false, X->st, X, 0, s, 0}); return {{A}, A, 0}; }
  if (three && (prefer3 || !two)) {
    THREES++;
    int p0 = newBlock(R, {false, X->st, X, 0, a, 0}), p1 = newBlock(R, {false, X->st, X, a, a + s - t, 0}),
        p2 = newBlock(R, {false, X->st, X, a + s - t, s, 0});
    int e01 = R.ed.size(); R.ed.push_back({{p0, 1, BOT, 0}, {p1, 0, FREE, a}});
    int e12 = R.ed.size(); R.ed.push_back({{p1, 1, BOT, 0}, {p2, 0, FREE, t - 2 * a}});
    R.up[p2] = e12; R.up[p0] = e01;
    return {{p2, p0, p1}, p0, 0};
  }
  int A = newBlock(R, {false, X->st, X, 0, t, 0}), B = newBlock(R, {false, X->st, X, t, s, 0});
  R.up[A] = R.ed.size();
  if (2 * t > s) R.ed.push_back({{A, 1, FREE, 2 * t - s}, {B, 0, TOP, s - t}});
  else R.ed.push_back({{A, 1, BOT, 0}, {B, 0, FREE, t}});
  return {{A, B}, A, 0};
}
// the proof's rows (section 2.2): 0 R1, 1 R2, 2 R3, 3 R4
struct Row { Br *first, *other; bool above; ll t, x; };
static Row rowOf(Br *N, int r, ll z) {
  Br *S = S_(N), *B = B_(N); ll w = N->w, s = S->size, b = B->size;
  if (r == 0) { ll t = z - w; return {S, B, true, t, s + w - t}; }
  if (r == 1) { ll t = z - s - w; return {B, S, false, t, s - t}; }
  if (r == 2) { ll t = z - w; return {B, S, true, t, b + w - t}; }
  ll t = z - b - w; return {S, B, false, t, b - t};
}
static bool rowOk(Br *N, int r, ll z) { Row q = rowOf(N, r, z); return inPos(q.first, q.t) && inFr(q.other, q.x); }
static int ROWUSE[2][4];
static int proofRow(Br *N, ll z) {
  Br *S = S_(N), *B = B_(N); ll w = N->w, s = S->size, b = B->size, a = 13 * W_ / 2;
  REQ(N->c <= z && z <= N->size - N->d, "z outside [c,|N|-d]");
  int r = -1;
  if (N->kindN) {
    vector<int> c;                                             // every row whose stated z-interval holds z
    if (z <= s + 2 * w - a) c.push_back(0);
    if (z >= s + w + a && z <= 2 * s + w - a) c.push_back(1);
    ll t3 = z - w;
    if (t3 >= max(B->c, b - s + w + betaOf(S)) && t3 <= b + w - a) c.push_back(2);
    ll t4 = z - b - w;
    if (t4 >= max(S->c, betaOf(B)) && z <= N->size - N->d) c.push_back(3);
    if (c.empty()) { REQ(z > b + 2 * w - a && z < s + w + a, "kind N: no row outside the stated gap"); return -1; }
    r = c[RNG() % c.size()];
  } else {
    if (z <= s + w - a) r = (holeP(S, z - w) || holeF(B, s + w - (z - w))) ? 2 : 0;
    else if (z >= b + w + a) { ll t = z - b - w; r = (holeP(S, t) || holeF(B, b - t)) ? 1 : 3; }
    else if (z <= b + 2 * w - a) r = 2;
    else r = 1;
  }
  REQ(rowOk(N, r, z), "row R%d named by the proof fails: kind %c z=%lld S=%lld B=%lld w=%lld", r + 1, N->kindN ? 'N' : 'F', z, s, b, w);
  ROWUSE[N->kindN][r]++;
  return r;
}
static Lab buildTop(Rough &R, Br *X, ll z, int prefer3) {
  if (X->end) return buildEnd(R, X, z, prefer3);
  int r = proofRow(X, z); REQ(r >= 0, "z in the hole");
  Row q = rowOf(X, r, z);
  int before = R.ed.size();
  Lab P = buildTop(R, q.first, q.t, prefer3);
  Lab F; int froot;
  if (!q.other->end) {
    Br *Y = q.other; ll lo = max(q.x + Y->m, Y->c), hi = min(q.x + Y->w - Y->m, Y->size - Y->d);
    REQ(lo <= hi, "no window for the free root");
    ll tF = -1;
    for (int k = 0; k < 64 && tF < 0; k++) { ll v = k == 0 ? lo : k == 1 ? hi : rnd(lo, hi); if (!holeP(Y, v)) tF = v; }
    REQ(tF >= 0, "window inside the hole");
    F = buildTop(R, Y, tF, prefer3);
    auto pos = positions(R, F.order);
    froot = F.root;
    ll off = q.x - pos[froot]; REQ(off >= Y->m && off <= Y->w - Y->m, "free root outside its margins");
  } else {
    ll s = q.other->size; REQ(q.x >= q.other->m && q.x <= s - q.other->m, "free root of end stretch");
    froot = newBlock(R, {false, q.other->st, q.other, 0, s, 0}); F = {{froot}, froot, 0};
  }
  auto posF = positions(R, F.order);
  int u = newBlock(R, {true, -1, X, 0, 0, X->ucol});
  int Rb = newBlock(R, {false, X->st, X, 0, X->w, 0});
  int A = P.root;
  int e1 = R.ed.size(); R.ed.push_back({{A, P.rootWhich, TOP, R.blk[A].hi - R.blk[A].lo}, {u, 0, JUN, 0}});
  int e2 = R.ed.size(); R.ed.push_back({{u, 0, JUN, 0}, {Rb, 0, BOT, 0}});
  vector<int> line;
  for (int b : P.order) { line.push_back(b); if (b == A) { line.push_back(u); line.push_back(Rb); } }
  R.up[Rb] = R.up[A]; R.up[A] = e1; R.up[u] = e2;
  int link = R.ed.size(); R.ed.push_back({{u, 0, JUN, 0}, {froot, F.rootWhich, FREE, q.x - posF[froot]}});
  vector<int> order;
  if (q.above) { R.up[line.back()] = link; order = line; order.insert(order.end(), F.order.begin(), F.order.end()); }
  else { R.up[F.order.back()] = link; order = F.order; order.insert(order.end(), line.begin(), line.end()); }
  // repair the free ends (section 2 of reader B's page-eight file): move each so that its boundary is halfway
  auto pos = positions(R, order);
  for (size_t i = 0; i + 1 < order.size(); i++) {
    int b = order[i], e = R.up[b]; REQ(e >= 0, "boundary without an edge");
    if (e < before) continue;
    Edge &E = R.ed[e]; ll bd = pos[order[i + 1]];
    ll pa = pos[E.a.blk] + E.a.off, pb = pos[E.b.blk] + E.b.off;
    if (pa + pb != 2 * bd) {
      End &f = E.a.how == FREE ? E.a : E.b; REQ(f.how == FREE, "(a): a boundary went off centre with no free end");
      ll need = 2 * bd - (E.a.how == FREE ? pb : pa) - pos[f.blk];
      REQ(llabs(need - f.off) == X->w, "a free end moved by other than w");
      f.off = need;
    }
  }
  return {order, Rb, 1};
}
// (b),(c),(d), halfway and the matching, from scratch
static void verify(Rough &R, const Lab &L, ll z, Br *T) {
  auto pos = positions(R, L.order); vector<int> at(R.blk.size(), -1), nfree(R.blk.size(), 0);
  for (size_t i = 0; i < L.order.size(); i++) at[L.order[i]] = i;
  REQ(pos[L.root] + R.blk[L.root].hi - R.blk[L.root].lo == z, "root not at z");
  REQ(R.ed.size() + 1 == L.order.size(), "edges and boundaries differ in number");
  set<int> used;
  for (size_t i = 0; i + 1 < L.order.size(); i++) {
    int e = R.up[L.order[i]]; REQ(e >= 0 && used.insert(e).second, "matching");
    Edge &E = R.ed[e]; int x = at[E.a.blk], y = at[E.b.blk];
    REQ(min(x, y) <= (int)i && max(x, y) > (int)i, "edge does not cross its boundary");
    for (End *p : {&E.a, &E.b}) {
      Block &b = R.blk[p->blk]; ll len = b.hi - b.lo;
      if (p->how == FREE) { nfree[p->blk]++; REQ(p->off >= T->m && len - p->off >= T->m, "(d)"); }
      if (p->how == BOT) REQ(p->off == 0, "bottom rim");
      if (p->how == TOP) REQ(p->off == len, "top rim");
    }
    REQ(pos[E.a.blk] + E.a.off + pos[E.b.blk] + E.b.off == 2 * pos[L.order[i + 1]], "not halfway");
    if (E.a.how != FREE && E.b.how != FREE) REQ((R.blk[E.a.blk].jun != R.blk[E.b.blk].jun) && abs(x - y) == 1, "(b)");
  }
  for (int b : L.order) if (!R.blk[b].jun) REQ(nfree[b] <= 1 && R.blk[b].hi - R.blk[b].lo >= MU_, "(c) or short piece");
}

// ---------------------------------------------------------------- piece labeller (own)
// local tree of letters: per letter the spine node, then what it carries
struct Small { int n = 0, sz[2] = {0, 0}; int8_t col[96]; int8_t eu[96], ev[96]; int ne = 0, first = -1, last = -1;
  int add(int c) { col[n] = c; sz[c]++; return n++; }
  void word(const uint8_t *w, int len, int c, int step) { int prev = -1;
    for (int i = 0; i < len; i++, c ^= 1) { int l = w[(ptrdiff_t)i * step]; int v = add(c); if (prev >= 0) edge(prev, v); else if (first < 0) first = v; prev = v;
      if (l) { int y = add(1 - c); edge(v, y); for (int k = 1; k < l; k++) edge(y, add(c)); } }
    last = prev; }
  void edge(int a, int b) { eu[ne] = a; ev[ne] = b; ne++; } };
struct Solver { const Small &t; int hi; long budget; int pl[96]; char at[2][96]; char used[96];
  Solver(const Small &t, int hi, long b) : t(t), hi(hi), budget(b) { memset(pl, -1, sizeof pl); memset(at, 0, sizeof at); memset(used, 0, sizeof used); }
  bool put(int v, int x, vector<int> &log) { int c = t.col[v]; if (x < 0 || x >= t.sz[c] || at[c][x] || pl[v] >= 0) return false;
    pl[v] = x; at[c][x] = 1; log.push_back(~v);
    for (int e = 0; e < t.ne; e++) { int u = t.eu[e] == v ? t.ev[e] : t.ev[e] == v ? t.eu[e] : -1; if (u < 0 || pl[u] < 0) continue;
      int s = x + pl[u]; if (s > hi || used[s]) return false; used[s] = 1; log.push_back(s); }
    return true; }
  void undo(vector<int> &log) { for (int k = log.size() - 1; k >= 0; k--) { int e = log[k]; if (e >= 0) used[e] = 0; else { int v = ~e; at[t.col[v]][pl[v]] = 0; pl[v] = -1; } } log.clear(); }
  bool rec(int s) { while (s <= hi && used[s]) s++; if (s > hi) return true; if (--budget < 0) return false;
    vector<array<int, 4>> o;
    for (int e = 0; e < t.ne; e++) { int u = t.eu[e], v = t.ev[e]; if (t.col[u]) swap(u, v); int a = pl[u], b = pl[v]; if (a >= 0 && b >= 0) continue;
      if (a >= 0) o.push_back({v, s - a, -1, 0}); else if (b >= 0) o.push_back({u, s - b, -1, 0});
      else for (int x = max(0, s - t.sz[1] + 1); x < t.sz[0] && x <= s; x++) o.push_back({u, x, v, s - x}); }
    shuffle(o.begin(), o.end(), RNG); vector<int> log;
    for (auto &c : o) { if (put(c[0], c[1], log) && (c[2] < 0 || put(c[2], c[3], log)) && used[s] && rec(s + 1)) return true; undo(log); if (budget < 0) return false; }
    return false; } };
static bool solveSmall(const Small &t, int p, int q, int hi, vector<uint8_t> &out, int tries, long budget) {
  for (int k = 0; k < tries; k++) { Solver s(t, hi, budget << (k / 3)); vector<int> log;
    if (!s.put(t.first, p, log)) return false;
    if (t.last == t.first) { if (p != q) return false; } else if (!s.put(t.last, q, log)) return false;
    if (s.rec(0)) { out.assign(s.pl, s.pl + t.n); return true; }
    if (s.budget >= 0) return false; }
  return false; }
static unordered_map<string, vector<uint8_t>> CACHE;     // empty value = not found
static const vector<uint8_t> &cached(const uint8_t *w1, int l1, const uint8_t *w2, int l2, int c2, int step, int p, int q, int hi) {
  string key; for (int i = 0; i < l1; i++) key += '0' + w1[(ptrdiff_t)i * step]; key += '|';
  for (int i = 0; i < l2; i++) key += '0' + w2[(ptrdiff_t)i * step];
  key += char('a' + c2); key += to_string(p) + "," + to_string(q);
  auto it = CACHE.find(key); if (it != CACHE.end()) return it->second;
  Small t; t.word(w1, l1, 0, step); int f = t.first; if (l2) { t.first = -1; t.word(w2, l2, c2, step); t.first = f; }
  vector<uint8_t> out; if (p < 0 || q < 0 || p >= t.sz[0] || q >= t.sz[t.col[t.last]] || !solveSmall(t, p, q, hi, out, 6, 400)) out.clear();
  return CACHE.emplace(key, out).first->second; }

struct State { ll lo, hi; int rev; ll p, q; ll off[2]; int sg; int cs; };   // letters [lo,hi); cs: local colour s = piece colour s^cs
static ll PIECES, STEPS;
// places (local to the piece, per colour) for the piece [from,to) of stretch st, first spine node on p, last on q.
// out[node - nd[from]] receives the place.
static bool labelPiece(const Stretch &st, ll from, ll to, ll p, ll q, vector<uint32_t> &out) {
  checkWord(st, from, to);
  ll base = st.nd[from]; out.assign(st.nd[to] - base, UINT32_MAX);
  auto counts = [&](ll lo, ll hi, ll c[2]) { ll n = st.nd[hi] - st.nd[lo], z = st.c0[hi] - st.c0[lo];
    c[0] = z; c[1] = n - z; };                                  // c[k]: nodes on stretch colour k
  auto curCounts = [&](ll lo, ll hi, int rev, ll c[2]) { ll a[2]; counts(lo, hi, a); int fc = rev ? (hi - 1) & 1 : lo & 1; c[0] = a[fc]; c[1] = a[fc ^ 1]; };
  auto small = [](ll x, ll y) { return min(x, y) <= 4 && (min(x, y) > 0 || max(x, y) >= 5); };
  // write the places of letters [a,b) (current reading order) with given small labelling
  auto write = [&](const State &s, ll letter, int nletters, const vector<uint8_t> &lab, size_t &k, int startCol) {
    int c = startCol;
    for (int i = 0; i < nletters; i++, c ^= 1) {
      ll li = s.rev ? letter - i : letter + i; int l = st.w[li]; ll nb = st.nd[li] - base;
      for (int j = 0; j <= l; j++) { int col = j == 0 ? c : j == 1 ? c ^ 1 : c; ll v = s.off[col] + (ll)s.sg * lab[k++]; REQ(v >= 0, "negative place"); out[nb + j] = v; }
    } };
  State first = {from, to, 0, p, q, {0, 0}, 1, 0};
  vector<State> stack = {first}; long back = 0; ll least = to - from;   // back: retries since the rest last got shorter
  while (!stack.empty()) {
    State s = stack.back(); ll L = s.hi - s.lo, n = st.nd[s.hi] - st.nd[s.lo]; ll N[2]; curCounts(s.lo, s.hi, s.rev, N);
    int e = (L - 1) & 1;
    if (L < least) { least = L; back = 0; }
    if (!small(s.p, s.q)) {                                    // count both places from the top
      ll pp = N[0] - 1 - s.p, qq = N[e] - 1 - s.q;
      if (small(pp, qq)) { s.off[0] += s.sg * (N[0] - 1); s.off[1] += s.sg * (N[1] - 1); s.sg = -s.sg; s.p = pp; s.q = qq; }
    }
    if (s.p > s.q) { s.rev ^= 1; swap(s.p, s.q); ll o0 = s.off[e ? 1 : 0], o1 = s.off[e ? 0 : 1]; s.off[0] = o0; s.off[1] = o1; curCounts(s.lo, s.hi, s.rev, N); }
    const uint8_t *head = &st.w[s.rev ? s.hi - 1 : s.lo]; int step = s.rev ? -1 : 1;
    if (n <= 34) {
      const auto &lab = cached(head, L, head, 0, 0, step, s.p, s.q, n - 2);
      if (!lab.empty()) { size_t k = 0; write(s, s.rev ? s.hi - 1 : s.lo, L, lab, k, 0); return true; }
    } else {
      bool done = false;
      for (int tr = 0; tr < 60 && !done; tr++) {
        State y = s;
        if (s.q >= 24 || (s.q >= 3 && RNG() % 2)) {             // cut off a short piece at the start (Tool 2)
          int k = rnd(1, tr < 30 ? 5 : 8); ll X[2]; ll xlo = s.rev ? s.hi - k : s.lo, xhi = xlo + k; curCounts(xlo, xhi, s.rev, X);
          ll nx = st.nd[xhi] - st.nd[xlo]; if (nx > 26 || nx < 2) continue;
          ll zc = X[(k - 1) & 1], g = X[e]; ll d = rnd(0, tr < 40 ? 4 : 9);
          if (zc - 1 - d < 0 || s.q - g < 0) continue;
          y.p = d; y.q = s.q - g; if (s.rev) y.hi -= k; else y.lo += k;
          ll M[2]; curCounts(y.lo, y.hi, y.rev, M); int e2 = (L - k - 1) & 1;
          if (y.p >= M[0] || y.q >= M[e2] || (!small(y.p, y.q) && !small(M[0] - 1 - y.p, M[e2] - 1 - y.q))) continue;
          const auto &lab = cached(head, k, head, 0, 0, step, s.p, zc - 1 - d, nx - 2); if (lab.empty()) continue;
          y.off[0] = s.off[k & 1] + (ll)s.sg * X[k & 1]; y.off[1] = s.off[(k & 1) ^ 1] + (ll)s.sg * X[(k & 1) ^ 1];
          size_t kk = 0; write(s, s.rev ? s.hi - 1 : s.lo, k, lab, kk, 0); done = true;
        } else {                                               // take a block off both ends (Tool 1)
          int i = rnd(1, tr < 30 ? 4 : 6), j = rnd(1, tr < 30 ? 4 : 6);
          const uint8_t *tail = head + (ptrdiff_t)(L - j) * step;
          int tc = (L - j) & 1;
          Small t; t.word(head, i, 0, step); int f = t.first, xl = t.last; t.first = -1; t.word(tail, j, tc, step); int yf = t.first, l = t.last; t.first = f;
          int k = t.n; if (k > 30 || k < 4) continue;
          if (s.p >= t.sz[t.col[f]] || s.q >= t.sz[t.col[l]]) continue;
          const auto &lab = cached(head, i, tail, j, tc, step, s.p, s.q, k - 3); if (lab.empty()) continue;
          ll aa = t.sz[t.col[xl]] - 1 - lab[xl], bb = t.sz[t.col[yf]] - 1 - lab[yf];
          if (s.rev) { y.hi -= i; y.lo += j; } else { y.lo += i; y.hi -= j; }
          ll M[2]; curCounts(y.lo, y.hi, y.rev, M); int e2 = (L - i - j - 1) & 1;
          int c0 = RNG() % 2;
          for (int cc = 0; cc < 2; cc++) { int c = c0 ^ cc; ll P = aa - (c == 0), Q = bb - (c == 1);
            if (P < 0 || Q < 0 || P >= M[0] || Q >= M[e2] || (!e2 && P == Q)) continue;
            if (!small(P, Q) && !small(M[0] - 1 - P, M[e2] - 1 - Q)) continue;
            y.p = P; y.q = Q; y.off[0] = s.off[i & 1] + (ll)s.sg * t.sz[i & 1]; y.off[1] = s.off[(i & 1) ^ 1] + (ll)s.sg * t.sz[(i & 1) ^ 1];
            size_t kk = 0; write(s, s.rev ? s.hi - 1 : s.lo, i, lab, kk, 0);
            write(s, s.rev ? s.hi - 1 - (L - j) : s.lo + (L - j), j, lab, kk, tc); done = true; break; }
        }
        if (done) { STEPS++; stack.back() = s; stack.push_back(y); }
      }
      if (done) continue;
    }
    if (++back > 20000) { if (getenv("DBG")) fprintf(stderr, "stuck: len %lld nodes %lld p %lld q %lld N %lld %lld depth %zu\n", L, n, s.p, s.q, N[0], N[1], stack.size()); return false; }
    if (getenv("DBG") && back % 500 == 0) fprintf(stderr, "back %ld: len %lld p %lld q %lld N %lld %lld depth %zu\n", back, L, s.p, s.q, N[0], N[1], stack.size());
    int drop = 1 + RNG() % 6; while (drop-- && !stack.empty()) stack.pop_back();
    if (stack.empty()) stack.push_back(first);
  }
  return false; }

// the piece's own labelling, from the definition (used to report where a failure is; the final test does not rely on it)
static bool pieceRight(const Stretch &st, ll from, ll to, ll p, ll q, const vector<uint32_t> &loc) {
  ll base = st.nd[from], n = st.nd[to] - base, N[2] = {0, 0}; for (ll li = from; li < to; li++) { int own, oth; letterCounts(st.w[li], own, oth); int c = (li - from) & 1; N[c] += own; N[c ^ 1] += oth; }
  vector<char> a[2] = {vector<char>(N[0], 0), vector<char>(N[1], 0)}, sum(n, 0);
  auto take = [&](ll v, int c) { if (loc[v] >= (uint32_t)N[c] || a[c][loc[v]]) return false; a[c][loc[v]] = 1; return true; };
  auto ed = [&](ll u, ll v) { ll x = (ll)loc[u] + loc[v]; if (x > n - 2 || sum[x]) return false; sum[x] = 1; return true; };
  for (ll li = from; li < to; li++) { ll v = st.nd[li] - base; int l = st.w[li], c = (li - from) & 1;
    if (!take(v, c)) return false; for (int j = 1; j <= l; j++) if (!take(v + j, j == 1 ? c ^ 1 : c)) return false;
    if (li > from && !ed(st.nd[li - 1] - base, v)) return false; if (l && !ed(v, v + 1)) return false; for (int j = 2; j <= l; j++) if (!ed(v + 1, v + j)) return false; }
  return loc[0] == p && loc[st.nd[to - 1] - base] == q;
}

// ---------------------------------------------------------------- rough to real, and the test
static bool NOD = false, AT_SIZE = false;   // AT_SIZE: the theorem's conditions hold, so the proof's margin is demanded too
static vector<Stretch> STR;
struct Real { ll nodes = 0; };
static bool realise(Rough &R, const Lab &L, const vector<pair<ll, ll>> &junEdgesUnused, ll njun, const vector<pair<ll, ll>> &treeExtra) {
  size_t nb = R.blk.size();
  vector<ll> lf(nb), lt(nb);                                   // letters of each block
  for (int b : L.order) if (!R.blk[b].jun) {
    Stretch &s = STR[R.blk[b].st];
    auto cut = [&](ll v, ll full) -> ll { if (v <= 0) return 0; if (v >= full) return s.w.size();
      size_t i = lower_bound(s.nd.begin(), s.nd.end(), (uint32_t)v) - s.nd.begin();
      if (i && v - s.nd[i - 1] <= (ll)s.nd[i] - v) i--;
      return i; };
    lf[b] = cut(R.blk[b].lo, R.blk[b].br->end ? R.blk[b].br->size : R.blk[b].br->w);
    lt[b] = cut(R.blk[b].hi, R.blk[b].br->end ? R.blk[b].br->size : R.blk[b].br->w);
  }
  // colour counts and what lies below each block
  vector<array<ll, 2>> cnt(nb), below(nb); array<ll, 2> run = {0, 0};
  for (int b : L.order) {
    Block &B = R.blk[b]; below[b] = run;
    if (B.jun) { cnt[b] = {0, 0}; cnt[b][B.ucol] = 1; }
    else { Stretch &s = STR[B.st]; ll n = s.nd[lt[b]] - s.nd[lf[b]], z = s.c0[lt[b]] - s.c0[lf[b]]; int col = s.col0 ^ 0; cnt[b][col] = z; cnt[b][col ^ 1] = n - z;
      REQ(llabs(n - (B.hi - B.lo)) <= 4, "piece off by more than 4 nodes"); }
    run[0] += cnt[b][0]; run[1] += cnt[b][1];
  }
  ll n = run[0] + run[1];
  { ll at = 0, rough = 0; for (int b : L.order) { ll nn = cnt[b][0] + cnt[b][1]; at += nn; rough += R.blk[b].hi - R.blk[b].lo;
      REQ(llabs(at - rough) <= 2 * (ll)nb, "a boundary further than 2K from its rough place"); } }
  auto endCol = [&](int b, int which) -> int { Stretch &s = STR[R.blk[b].st]; ll li = which ? lt[b] - 1 : lf[b]; return s.col0 ^ (li & 1); };
  const ll NONE = LLONG_MIN;
  vector<array<ll, 2>> pl(nb, {NONE, NONE});                   // local places of the two end spine nodes
  auto setRim = [&](End &e, ll depth) { int c = endCol(e.blk, e.which); ll v = e.how == BOT ? depth : cnt[e.blk][c] - 1 - depth; REQ(pl[e.blk][e.which] == NONE || pl[e.blk][e.which] == v, "end asked twice"); pl[e.blk][e.which] = v; };
  for (size_t i = 0; i + 1 < L.order.size(); i++) {
    Edge &E = R.ed[R.up[L.order[i]]]; ll M = 0; for (size_t k = 0; k <= i; k++) M += 0;
    M = below[L.order[i + 1]][0] + below[L.order[i + 1]][1];
    bool fa = E.a.how == FREE, fb = E.b.how == FREE;
    if (!fa && !fb) { End &z = E.a.how == JUN ? E.b : E.a; setRim(z, 0); continue; }
    End &x = fa ? E.b : E.a, &y = fa ? E.a : E.b;
    int cx; ll fx;
    if (x.how == JUN) { cx = R.blk[x.blk].ucol; fx = below[x.blk][cx]; }
    else { setRim(x, 1); cx = endCol(x.blk, x.which); fx = below[x.blk][cx] + pl[x.blk][x.which]; }
    int cy = endCol(y.blk, y.which); REQ(cy != cx, "edge inside one colour");
    ll M1 = M, sum;
    ll q;
    if (!NOD) { sum = M1 - 1; q = sum - fx - below[y.blk][cy]; }
    else { // control: pretend every block has as many nodes of each colour
      ll nx = below[x.blk][0] + below[x.blk][1], ny = below[y.blk][0] + below[y.blk][1];
      ll fx2 = x.how == JUN ? nx / 2 : nx / 2 + pl[x.blk][x.which];
      q = M1 - 1 - fx2 - ny / 2; }
    if (q < 0 || q >= cnt[y.blk][cy]) { REQ(NOD, "a free end falls outside its piece"); return false; }
    REQ(NOD || !AT_SIZE || (min(q, cnt[y.blk][cy] - 1 - q) >= 5), "free end too near a rim: q=%lld of %lld", q, cnt[y.blk][cy]);
    REQ(pl[y.blk][y.which] == NONE, "end asked twice"); pl[y.blk][y.which] = q;
  }
  for (int b : L.order) if (!R.blk[b].jun) {                   // unused ends
    for (int w = 0; w < 2; w++) if (pl[b][w] == NONE) {
      int o = 1 - w; REQ(pl[b][o] != NONE, "a piece with both ends unused");
      // was the other end pinned at a rim?
      How oh = FREE; for (auto &E : R.ed) for (End *p : {&E.a, &E.b}) if (p->blk == b && p->which == o) oh = p->how;
      if (b == L.root && o == 1) oh = TOP;
      int c = endCol(b, w);
      pl[b][w] = oh == BOT ? cnt[b][c] - 2 : 1;                // depth 1 at the opposite rim, or place 1
    }
  }
  // label pieces, stack
  vector<uint32_t> fin(n, UINT32_MAX); vector<uint8_t> col(n, 0);
  vector<ll> jid(nb, -1); ll next = 0; for (auto &s : STR) { s.off = next; next += s.nodes(); }
  for (int b : L.order) if (R.blk[b].jun) jid[b] = next++;
  REQ(next == n, "node count");
  for (int b : L.order) {
    Block &B = R.blk[b];
    if (B.jun) { col[jid[b]] = B.ucol; fin[jid[b]] = below[b][B.ucol]; continue; }
    Stretch &s = STR[B.st]; vector<uint32_t> loc;
    if (!labelPiece(s, lf[b], lt[b], pl[b][0], pl[b][1], loc)) { REQ(NOD, "no labelling found for a piece of %lld nodes, ends %lld %lld", (ll)(s.nd[lt[b]] - s.nd[lf[b]]), pl[b][0], pl[b][1]); return false; }
    PIECES++;
    if (!pieceRight(s, lf[b], lt[b], pl[b][0], pl[b][1], loc)) { printf("  (a piece of %lld nodes, ends %lld %lld, is labelled wrongly)\n", (ll)(s.nd[lt[b]] - s.nd[lf[b]]), pl[b][0], pl[b][1]); }
    for (ll li = lf[b]; li < lt[b]; li++) { int c = s.col0 ^ (li & 1), l = s.w[li];
      for (int j = 0; j <= l; j++) { int cc = j == 1 ? c ^ 1 : c; ll v = s.off + s.nd[li] + j; col[v] = cc; uint32_t lp = loc[s.nd[li] + j - s.nd[lf[b]]];
        REQ(lp != UINT32_MAX, "node left unlabelled"); fin[v] = below[b][cc] + lp; } }
  }
  // the definition: labels a permutation of 0..n-1, edge differences 1..n-1 once each, and a splitting value
  ll n0 = run[0];
  vector<uint32_t> lab(n); vector<bool> seenL(n, false), seenD(n, false);
  for (ll v = 0; v < n; v++) { ll x = col[v] == 0 ? (ll)fin[v] : n - 1 - (ll)fin[v]; if (x < 0 || x >= n || seenL[x]) return false; seenL[x] = true; lab[v] = x; }
  ll edges = 0;
  auto edge = [&](ll a, ll b) -> bool { ll x = lab[a], y = lab[b]; ll d = llabs(x - y); edges++; if (d < 1 || d > n - 1 || seenD[d]) return false; seenD[d] = true; return (x < n0) != (y < n0); };
  for (auto &s : STR) for (size_t li = 0; li < s.w.size(); li++) { ll v = s.off + s.nd[li]; int l = s.w[li];
    if (li && !edge(s.off + s.nd[li - 1], v)) return false;
    if (l && !edge(v, v + 1)) return false;
    for (int j = 2; j <= l; j++) if (!edge(v + 1, v + j)) return false; }
  // edges at the junctions, taken from the tree itself (not from the rough labelling)
  map<int, ll> junOfU; for (int b : L.order) if (R.blk[b].jun) junOfU[R.blk[b].br->st] = jid[b];
  for (int b : L.order) if (R.blk[b].jun) { Br *X = R.blk[b].br; Stretch &P = STR[X->st];
    if (!edge(jid[b], P.off)) return false;
    for (Br *k : X->k) { Stretch &s = STR[k->st]; if (!edge(jid[b], k->end ? s.off : s.off + s.nd[s.w.size() - 1])) return false; } }
  return edges == n - 1;
}

int main(int argc, char **argv) {
  REQ(argc >= 5, "usage");
  ll top = atoll(argv[1]); int e = atoi(argv[2]); RNG.seed(atoll(argv[3])); int nz = atoi(argv[4]);
  string mode = argc > 5 ? argv[5] : ""; NOD = mode == "noD"; THREE = mode != "two";
  ll ratio = getenv("R") ? atoll(getenv("R")) : 400;
  ll w1 = 4 * top, W = w1; W_ = W; MU_ = top / 20;
  // J1 (kind F): end stretches S1 < B1 with 50W <= D <= S1/4. J0 (kind N): J1 and an end stretch within 50W of it.
  ll ell = ratio * W, D1max = ell / 4 - 8, D1 = min(D1max, max<ll>(50 * W, 56 * W));
  REQ(D1 >= 50 * W, "R too small for a kind-F junction");
  STR.reserve(8);
  auto mk = [&](ll len) { STR.push_back(randomStretch(len, e)); return (int)STR.size() - 1; };
  Br E1, E2, J1, E3, J0; E1.end = E2.end = E3.end = true; J1.end = J0.end = false;
  E1.st = mk(ell); E1.size = STR[E1.st].nodes(); E2.st = mk(E1.size + D1); E2.size = STR[E2.st].nodes();
  J1.st = mk(w1); J1.w = STR[J1.st].nodes(); J1.k[0] = &E1; J1.k[1] = &E2; W_ = J1.w; J1.size = E1.size + E2.size + J1.w;
  int sameD = RNG() % 3; ll D0 = sameD == 0 ? 0 : sameD == 1 ? rnd(0, 49 * W) : -rnd(0, 49 * W);
  E3.st = mk(J1.size + D0 - (D0 == 0 ? 0 : 0)); E3.size = STR[E3.st].nodes();
  if (D0 == 0) {                                               // exactly equal branches: trim the word to the same node count
    Stretch &s = STR[E3.st]; while ((ll)s.nd.back() > J1.size) { s.w.pop_back(); s.nd.pop_back(); s.c0.pop_back(); }
    while ((ll)s.nd.back() < J1.size) { int i = s.w.size(); ll diff = 2 * (ll)s.c0.back() - s.nd.back(); int need = J1.size - s.nd.back();
      int l = -1; for (int t = 0; t < 100 && l < 0; t++) { int c = RNG() % min(need, 4), own, oth; letterCounts(c, own, oth); int d = (i & 1) ? oth - own : own - oth; if (llabs(diff + d) <= e + 1 && !(c == 0 && i > 1 && s.w[i - 1] == 0 && s.w[i - 2] == 0)) l = c; }
      REQ(l >= 0, "cannot trim"); int own, oth; letterCounts(l, own, oth); s.w.push_back(l); s.nd.push_back(s.nd.back() + l + 1); s.c0.push_back(s.c0.back() + ((i & 1) ? oth : own)); }
    E3.size = s.nodes();
  }
  J0.st = mk(top); J0.w = STR[J0.st].nodes(); J0.k[0] = &J1; J0.k[1] = &E3; MU_ = J0.w / 20;
  setup(&J0, 0);
  REQ(J0.kindN && !J1.kindN, "kinds");
  // colours, from the top junction downwards
  J0.ucol = 0; STR[J0.st].col0 = 1;
  STR[E3.st].col0 = 1;
  { Stretch &s = STR[J1.st]; int lastCol = 1; s.col0 = lastCol ^ ((s.w.size() - 1) & 1); J1.ucol = 1 ^ s.col0; }
  STR[E1.st].col0 = STR[E2.st].col0 = 1 ^ J1.ucol;
  ll n = 2; for (auto &s : STR) n += s.nodes();
  printf("tree: %lld nodes; top parent %lld, lower parent %lld (W), end stretches %lld %lld %lld; D(F)=%lld, D(N)=%lld; e=%d, R=%lld, mu=%lld\n",
         n, J0.w, J1.w, E1.size, E2.size, E3.size, E2.size - E1.size, E3.size - J1.size, e, ratio, MU_);
  printf("theorem's conditions: ell/W = %.1f (need 400), least parent %lld (need %d)\n", (double)min({E1.size, E2.size, E3.size}) / J1.w, J0.w, 4 * (400 * e + 1500));
  fflush(stdout);
  AT_SIZE = J0.w >= 4 * (400 * e + 1500);
  // rough test: every kind of special place of the two junctions
  ll a = 13 * W_ / 2;
  vector<ll> zs;
  {
    Br *S = S_(&J0), *B = B_(&J0); ll w = J0.w, s = S->size, b = B->size;
    vector<ll> pts = {J0.c, J0.size - J0.d, s + 2 * w - a, b + 2 * w - a, s + w + a, 2 * s + w - a};
    // places that force a middle cut of an end stretch: of J0's end branch, and of J1's children
    for (ll base : {w, w + J1.size, w + E3.size})
      for (ll mid : {E3.size / 2, J1.w + E1.size / 2, J1.w + E2.size / 2, E1.size + J1.w + E1.size / 2, E2.size + J1.w + E1.size / 2}) pts.push_back(base + mid);
    for (ll p : pts) for (ll d : {-1LL, 0LL, 1LL}) zs.push_back(p + d);
  }
  auto usable = [&](ll z) {
    if (z < J0.c || z > J0.size - J0.d) return false;
    Br *S = S_(&J0), *B = B_(&J0); ll w = J0.w;
    return !(z > B->size + 2 * w - a && z < S->size + w + a);
  };
  vector<ll> good; for (ll z : zs) if (usable(z)) good.push_back(z);
  int nrough = 3000;
  for (int i = 0; i < nrough + (int)good.size(); i++) {
    ll z = i < (int)good.size() ? good[i] : rnd(J0.c, J0.size - J0.d); if (!usable(z)) continue;
    Rough R; Lab L = buildTop(R, &J0, z, i & 1); verify(R, L, z, &J0);
  }
  // J1 on its own, at every part of its range
  for (int i = 0; i < 3000; i++) { ll a2 = 13 * W_ / 2; ll S = S_(&J1)->size, B = B_(&J1)->size, w = J1.w;
    vector<ll> p = {J1.c, J1.size - J1.d, S + w - a2, B + w + a2, B + w - a2, B + 2 * w - a2, w + S / 2, B + w + S / 2};
    ll z = i < (int)p.size() ? p[i] : rnd(J1.c, J1.size - J1.d);
    Rough R; Lab L = buildTop(R, &J1, z, i & 1); verify(R, L, z, &J1); }
  printf("rough: all rows named by the proof work; (a)-(d) re-checked. rows used N: %d %d %d %d, F: %d %d %d %d; three-piece cuts %d\n",
         ROWUSE[1][0], ROWUSE[1][1], ROWUSE[1][2], ROWUSE[1][3], ROWUSE[0][0], ROWUSE[0][1], ROWUSE[0][2], ROWUSE[0][3], THREES);
  fflush(stdout);
  // whole trees
  shuffle(good.begin(), good.end(), RNG);
  int ok = 0, bad = 0;
  for (int i = 0; i < nz; i++) {
    // first the places that force three pieces, then others
    ll z; if (i == 0) z = J0.w + E3.size / 2; else if (i == 1) z = J0.w + J1.w + E1.size / 2 + E3.size; else z = good[i % good.size()];
    for (int k = 0; !usable(z) && k < 1000; k++) z = good[RNG() % good.size()];
    Rough R; int before = THREES; Lab L = buildTop(R, &J0, z, 1); verify(R, L, z, &J0);
    int threes = THREES - before, pieces = 0; for (int b : L.order) pieces += !R.blk[b].jun;
    bool r = realise(R, L, {}, 2, {});
    printf("  whole tree, root place %lld: %d pieces, %d stretches cut in three: %s\n", z, pieces, threes, r ? "alpha-labelling, checked from the definition" : "NOT an alpha-labelling");
    fflush(stdout); r ? ok++ : bad++;
  }
  printf("whole trees: %d right, %d wrong\n", ok, bad);
  return 0;
}
