// Reader B's check of ../tips_B_29dec.md (tips on the end stretches). Own code: the rough rule, the composite table, the
// junction and top-node rules, the letter cuts, the end places, the tips and the test of the whole tree from the definition.
// Borrowed, and only to PROPOSE piece labellings: the piece labeller of ../check_long_arms_12_B/build.cpp (an earlier
// reader B; run.sh cuts it out into piece.h). Neither the writer's nor referee A's program was opened or used.
// usage: check lemma | lead | tree SHAPE SEED COUNT [WFAC] [control]      SHAPE: 1, 2 (height) or top
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
static mt19937_64 RNG(1);
static ll rnd(ll a, ll b) { return a + (ll)(RNG() % (unsigned long long)(b - a + 1)); }
#define REQ(c, ...) do { if (!(c)) { printf("FAIL: "); printf(__VA_ARGS__); printf("\n"); exit(1); } } while (0)
struct Stretch { vector<uint8_t> w; vector<uint32_t> nd, c0; int col0 = 0; ll off = 0; ll nodes() const { return nd.back(); } };
static void letterCounts(int l, int &own, int &oth) { own = 1 + (l == 2) + 2 * (l == 3); oth = (l > 0); }
static void checkWord(const Stretch &, size_t, size_t) {}
#include "piece.h"

// ================================================================ rough labellings
enum How { BOT, TOP, FREE };
struct End { How how = BOT; ll off = 0; };
enum Kind { PIECE, JUN, TIP };
struct Block { Kind kind; int st = -1; ll len = 0; ll from = 0; End e[2]; };   // piece: nodes from..from+len of stretch st
static vector<Block> BL;
struct Cut { int a, ea, b, eb; };                                              // block a, end ea -- block b, end eb
struct Line { vector<int> ord; vector<Cut> cut; int root = -1, re = 0; };      // cut[i]: the edge of the boundary after ord[i]
static int nb(Kind k, int st, ll len, ll from = 0, End a = End(), End b = End()) { Block x; x.kind = k; x.st = st; x.len = len; x.from = from; x.e[0] = a; x.e[1] = b; BL.push_back(x); return BL.size() - 1; }
static ll total(const Line &L) { ll s = 0; for (int b : L.ord) s += BL[b].len; return s; }
static ll posOf(int b, int e, ll lo) { const Block &x = BL[b]; if (x.kind == JUN) return lo; End en = x.e[e]; return en.how == BOT ? lo : en.how == TOP ? lo + x.len : lo + en.off; }

// every condition of the rough labelling, from the line alone. rooted: conditions (a) and root on top at t
static const char *verify(const Line &L, ll m, ll mu, bool rooted, ll t) {
  int n = L.ord.size(); if ((int)L.cut.size() != n - 1) return "number of cut edges";
  vector<ll> lo(n + 1, 0); map<int, int> at; for (int i = 0; i < n; i++) { at[L.ord[i]] = i; lo[i + 1] = lo[i] + BL[L.ord[i]].len; }
  map<pair<int, int>, int> used;
  int rootIdx = rooted ? at[L.root] : -1;
  for (int i = 0; i + 1 < n; i++) {
    const Cut &c = L.cut[i]; if (!at.count(c.a) || !at.count(c.b)) return "edge to a block not on the line";
    int ia = at[c.a], ib = at[c.b]; if (!((ia <= i) != (ib <= i))) return "edge does not cross its boundary";
    ll pa = posOf(c.a, c.ea, lo[ia]), pb = posOf(c.b, c.eb, lo[ib]); if (pa + pb != 2 * lo[i + 1]) return "not halfway";
    bool fa = BL[c.a].kind == PIECE && BL[c.a].e[c.ea].how == FREE, fb = BL[c.b].kind == PIECE && BL[c.b].e[c.eb].how == FREE;
    if (BL[c.a].kind == PIECE) used[{c.a, c.ea}]++; if (BL[c.b].kind == PIECE) used[{c.b, c.eb}]++;
    if (!fa && !fb) { if (abs(ia - ib) != 1) return "(b) two pinned ends not neighbours";
      // the lower block's end must sit on its top, the upper block's end on its bottom
      int l = ia < ib ? c.a : c.b, le = ia < ib ? c.ea : c.eb, h = ia < ib ? c.b : c.a, he = ia < ib ? c.eb : c.ea;
      if (BL[l].kind != JUN && BL[l].e[le].how != TOP) return "(b) lower end not on top";
      if (BL[h].kind != JUN && BL[h].e[he].how != BOT) return "(b) upper end not on bottom"; }
    if (rooted && i == rootIdx && !fa && !fb) return "(a)";
  }
  if (rooted) for (int i = 0; i < n - 1; i++) { const Cut &c = L.cut[i]; int ia = at[c.a], ib = at[c.b];
      if ((ia <= rootIdx) != (ib <= rootIdx)) { bool f = (BL[c.a].kind == PIECE && BL[c.a].e[c.ea].how == FREE) || (BL[c.b].kind == PIECE && BL[c.b].e[c.eb].how == FREE); if (!f) return "(a) an edge over the root's block has no free end"; } }
  for (auto &u : used) if (u.second > 1) return "an end on two edges";
  for (int i = 0; i < n; i++) { int b = L.ord[i]; const Block &x = BL[b]; if (x.kind != PIECE) continue;
    bool u[2] = {used.count({b, 0}) > 0, used.count({b, 1}) > 0};
    if (rooted && b == L.root) { if (u[L.re]) return "the root is on an edge"; u[L.re] = true; }
    if (x.len < mu) return "(d) piece shorter than mu";
    if (u[0] && u[1]) { if (x.e[0].how == FREE && x.e[1].how == FREE) return "(c) two free ends";
      if (x.e[0].how != FREE && x.e[1].how != FREE && x.e[0].how == x.e[1].how) return "(c) two pinned ends at one rim"; }
    for (int k = 0; k < 2; k++) if (u[k] && x.e[k].how == FREE && (x.e[k].off < m || x.len - x.e[k].off < m)) return "(d) free point near a rim"; }
  if (rooted) { if (BL[L.root].e[L.re].how != TOP) return "root not on top"; if (lo[rootIdx + 1] != t) return "root not at t"; }
  return nullptr;
}

// ================================================================ the composite: end stretch F (f nodes) with tip G (g nodes)
static const char *ARN[7] = {"I", "II", "III", "IV", "top", "free, G above", "free, G below"};
struct Comp { int st, tip; ll f, g, m, mu; };
static bool arFits(const Comp &c, int ar, ll t) {
  ll f = c.f, g = c.g, m = c.m, s = f + g;
  switch (ar) { case 0: return t >= m && 2 * t <= f - m;
    case 1: return t >= 2 * m && t <= f - 3 * m;
    case 2: return t >= g + 3 * m && t <= g + f - 2 * m;
    case 3: return t >= g + f - 3 * m && t <= g + f - m;
    case 4: return t == s;
    case 5: return t >= m && t <= f - m;          // t is the free-root place x here and below
    case 6: return t >= g + m && t <= g + f - m; }
  return false;
}
// builds the row of the table; returns the line (F's root is end 0 of p0)
static bool composite(const Comp &k, int ar, ll t, Line &L) {
  ll f = k.f, g = k.g, m = k.m; if (!arFits(k, ar, t)) return false; L = Line();
  auto B = [] { return End{BOT, 0}; }; auto T = [] { return End{TOP, 0}; }; auto F = [](ll off) { return End{FREE, off}; };
  auto piece = [&](ll from, ll len, End a, End b) { return nb(PIECE, k.st, len, from, a, b); };
  auto tip = [&](How h) { return nb(TIP, k.tip, g, 0, End{h, 0}, End{h, 0}); };
  if (ar == 0) { ll p0 = t, p1 = f - t;
    int a = piece(0, p0, T(), B()), b = piece(p0, p1, F(t), T()), G = tip(BOT);
    L.ord = {a, b, G}; L.cut = {{a, 1, b, 0}, {b, 1, G, 0}}; L.root = a; }
  else if (ar == 1) { ll p0 = t, p1 = m, p2 = f - t - m;
    int a = piece(0, p0, T(), F(t - m)), b = piece(p0, p1, T(), B()), c = piece(p0 + p1, p2, F(m), T()), G = tip(BOT);
    L.ord = {a, b, c, G}; L.cut = {{a, 1, b, 0}, {b, 1, c, 0}, {c, 1, G, 0}}; L.root = a; }
  else if (ar == 2) { ll p0 = m, p2 = t - g - m, p1 = f - m - p2;
    int a = piece(0, p0, T(), B()), b = piece(p0, p1, F(m), B()), c = piece(p0 + p1, p2, F(p2 - m), B()), G = tip(TOP);
    L.ord = {G, c, a, b}; L.cut = {{c, 1, G, 0}, {b, 1, c, 0}, {a, 1, b, 0}}; L.root = a; }
  else if (ar == 3) { ll r = g + f - t, a_ = max(g + m, r + m), p0 = a_, p1 = r, p2 = f - r - a_;
    if (p2 <= 0) return false;
    int a = piece(0, p0, T(), F(a_ - r)), b = piece(p0, p1, T(), B()), c = piece(p0 + p1, p2, F(f - r - 2 * a_ + g), T()), G = tip(BOT);
    L.ord = {c, G, a, b}; L.cut = {{c, 1, G, 0}, {b, 1, c, 0}, {a, 1, b, 0}}; L.root = a; }
  else if (ar == 4) { int a = piece(0, f, T(), B()), G = tip(TOP); L.ord = {G, a}; L.cut = {{a, 1, G, 0}}; L.root = a; }
  else if (ar == 5) { int a = piece(0, f, F(t), T()), G = tip(BOT); L.ord = {a, G}; L.cut = {{a, 1, G, 0}}; L.root = a; }
  else { int a = piece(0, f, F(t - g), B()), G = tip(TOP); L.ord = {G, a}; L.cut = {{a, 1, G, 0}}; L.root = a; }
  L.re = 0; return true;
}

// ================================================================ branches, junctions
struct Br { bool end; Comp c; int R = -1; ll w = 0; Br *k[2] = {0, 0}; int u = -1; ll size = 0, m = 0, mu = 0; };
static int USE[7], FORCE = -1;
static bool freeRoot(Br *X, ll x, Line &L);
static void addLine(vector<int> &ord, vector<Cut> &cut, const Line &A) { ord.insert(ord.end(), A.ord.begin(), A.ord.end()); cut.insert(cut.end(), A.cut.begin(), A.cut.end()); }
// move free ends so that every boundary's edge is halfway again
static void repair(Line &L) {
  vector<ll> lo(L.ord.size() + 1, 0); map<int, int> at; for (size_t i = 0; i < L.ord.size(); i++) { at[L.ord[i]] = i; lo[i + 1] = lo[i] + BL[L.ord[i]].len; }
  for (size_t i = 0; i < L.cut.size(); i++) { Cut c = L.cut[i]; int fb = -1, fe = 0, ob = c.a, oe = c.ea;
    if (BL[c.a].kind == PIECE && BL[c.a].e[c.ea].how == FREE) { fb = c.a; fe = c.ea; ob = c.b; oe = c.eb; }
    else if (BL[c.b].kind == PIECE && BL[c.b].e[c.eb].how == FREE) { fb = c.b; fe = c.eb; }
    if (fb < 0) continue; BL[fb].e[fe].off = 2 * lo[i + 1] - posOf(ob, oe, lo[at[ob]]) - lo[at[fb]]; }
}
static bool rootTop(Br *X, ll t, Line &L) {
  if (X->end) {
    vector<int> ars; for (int a = 0; a < 5; a++) if (arFits(X->c, a, t)) ars.push_back(a);
    if (FORCE >= 0 && find(ars.begin(), ars.end(), FORCE) != ars.end()) ars = {FORCE};
    if (ars.empty()) return false; int a = ars[rnd(0, ars.size() - 1)];
    if (!composite(X->c, a, t, L)) return false; const char *bad = verify(L, X->m, X->mu, true, t); REQ(!bad, "row %s: %s", ARN[a], bad); return true; }
  vector<int> rows = {0, 1, 2, 3}; shuffle(rows.begin(), rows.end(), RNG);
  for (int r : rows) { Br *P = X->k[r & 1], *F = X->k[1 - (r & 1)]; bool above = r & 2;
    ll tp = above ? t - X->w : t - F->size - X->w, x = above ? P->size + X->w - tp : F->size - tp;
    if (tp <= 0 || tp > P->size || x <= 0 || x >= F->size) continue;
    size_t mark = BL.size(); Line lp, lf; if (!rootTop(P, tp, lp) || !freeRoot(F, x, lf)) { BL.resize(mark); continue; }
    int u = nb(JUN, X->u, 0), R = nb(PIECE, X->R, X->w, 0, End{BOT, 0}, End{TOP, 0});
    size_t iA = find(lp.ord.begin(), lp.ord.end(), lp.root) - lp.ord.begin();
    Line o; o.ord.assign(lp.ord.begin(), lp.ord.begin() + iA + 1); o.cut.assign(lp.cut.begin(), lp.cut.begin() + iA);
    o.ord.push_back(u); o.cut.push_back({lp.root, lp.re, u, 0});       // boundary A | u
    o.ord.push_back(R); o.cut.push_back({u, 0, R, 0});                 // boundary u | R
    for (size_t i = iA + 1; i < lp.ord.size(); i++) { o.cut.push_back(lp.cut[i - 1]); o.ord.push_back(lp.ord[i]); }
    Cut uf = {u, 0, lf.root, lf.re}; Line z;
    if (above) { z.ord = o.ord; z.cut = o.cut; z.cut.push_back(uf); addLine(z.ord, z.cut, lf); }
    else { z = lf; z.cut.push_back(uf); addLine(z.ord, z.cut, o); }
    z.root = R; z.re = 1; repair(z);
    const char *bad = verify(z, X->m, X->mu, true, t); REQ(!bad, "junction rule: %s (row %d, t %lld)", bad, r, (long long)t);
    L = z; return true; }
  return false;
}
static bool freeRoot(Br *X, ll x, Line &L) {
  if (X->end) { vector<int> ars; for (int a = 5; a < 7; a++) if (arFits(X->c, a, x)) ars.push_back(a); if (ars.empty()) return false;
    return composite(X->c, ars[rnd(0, ars.size() - 1)], x, L); }
  ll lo = x + X->m, hi = x + X->w - X->m; if (lo > hi) return false;
  for (int tr = 0; tr < 40; tr++) { ll z = rnd(lo, hi); size_t mark = BL.size(); if (z <= X->size && rootTop(X, z, L)) {
      Block &R = BL[L.root]; R.e[1] = End{FREE, x - (z - R.len)}; return true; } BL.resize(mark); }
  return false;
}

// ================================================================ trees
static vector<Stretch> ST; static vector<pair<ll, ll>> ED; static ll NN;
struct Tip { ll n = 0, off = 0; int u = 0, pi = 0; vector<uint32_t> pl; vector<int8_t> col; int sz[2] = {0, 0}; int kind = 0; };
static vector<Tip> TP; static ll TIPKIND[8]; static int EC = 3; static ll DCAP = 200;

static Stretch word(ll len) {            // at least len nodes: no 000, no 15 letters all 1/3 or 0/2 in turn, colour difference <= EC
  Stretch s; s.nd = {0}; s.c0 = {0}; int diff = 0; int style = rnd(0, 3);
  auto bad = [&](int l) { size_t n = s.w.size(); if (l == 0 && n >= 2 && s.w[n - 1] == 0 && s.w[n - 2] == 0) return true;
    if (n >= 14) { bool odd = l & 1, alt = !(l & 1); int prev = l; for (int i = n - 1; i >= (int)n - 14; i--) { odd &= s.w[i] & 1; alt &= !(s.w[i] & 1) && s.w[i] != prev; prev = s.w[i]; } if (odd || alt) return true; }
    return false; };
  while ((ll)s.nd.back() < len) {
    int i = s.w.size(), l = 0, own = 0, oth = 0, d = 0, tries = 0;
    for (;; tries++) { l = (style == 1 && rnd(0, 3)) ? (rnd(0, 1) ? 1 : 3) : (style == 2 && rnd(0, 3)) ? (i % 2 ? 2 : 0) : rnd(0, 3);
      letterCounts(l, own, oth); d = (i & 1) ? oth - own : own - oth; if (tries > 200 || (abs(diff + d) <= EC && !bad(l))) break; }
    if (tries > 200) { for (int k = 0; k < 12 && !s.w.empty(); k++) { int o, t, j = s.w.size() - 1; letterCounts(s.w[j], o, t); diff -= (j & 1) ? t - o : o - t; s.w.pop_back(); s.nd.pop_back(); s.c0.pop_back(); } continue; }
    diff += d; s.w.push_back(l); s.nd.push_back(s.nd.back() + l + 1); s.c0.push_back(s.c0.back() + ((i & 1) ? oth : own));
  }
  return s;
}
static void letterEdges(const Stretch &s, ll base) {
  for (size_t i = 0; i < s.w.size(); i++) { ll v = base + s.nd[i]; int l = s.w[i]; if (i) ED.push_back({base + s.nd[i - 1], v});
    if (l) { ED.push_back({v, v + 1}); for (int j = 2; j <= l; j++) ED.push_back({v + 1, v + j}); } }
}
static int addStretch(ll len) { Stretch s = word(len); s.off = NN; NN += s.nodes(); letterEdges(s, s.off); ST.push_back(s); return ST.size() - 1; }
static ll lastSpine(const Stretch &s) { return s.off + s.nd[s.w.size() - 1]; }

// a tip: a tree with an alpha-labelling in places, joined by a node u on place pi <= 4 (or turned: depth pi)
static int makeTip(ll gmax, int kind) {
  Tip t; vector<pair<int, int>> E; t.kind = kind;
  auto add = [&](int c) { t.col.push_back(c); t.sz[c]++; return (int)t.n++; };
  if (kind == 0) { add(0); t.pl = {0}; t.u = 0; }
  else if (kind == 1) {                      // random tree, any degree, up to 16 nodes; labelling by own search
    for (;;) { t = Tip(); t.kind = kind; E.clear(); int n = rnd(2, 16); add(0); for (int i = 1; i < n; i++) { int p = rnd(0, 2) ? rnd(0, i - 1) : 0; add(1 - t.col[p]); E.push_back({p, i}); }
      vector<int> pl(n, -1); vector<char> used[2] = {vector<char>(t.sz[0]), vector<char>(t.sz[1])}, sum(n); ll budget = 200000; vector<int> order(n); iota(order.begin(), order.end(), 0);
      vector<int> par(n, -1); for (auto &e : E) par[e.second] = e.first;
      function<bool(int)> rec = [&](int v) { if (v == n) return true; if (--budget < 0) return false; int c = t.col[v]; vector<int> o(t.sz[c]); iota(o.begin(), o.end(), 0); shuffle(o.begin(), o.end(), RNG);
          for (int x : o) { if (used[c][x]) continue; int q = v ? x + pl[par[v]] : -1; if (v && (q > n - 2 || sum[q])) continue; used[c][x] = 1; pl[v] = x; if (v) sum[q] = 1; if (rec(v + 1)) return true; used[c][x] = 0; if (v) sum[q] = 0; } return false; };
      if (!rec(0)) continue; t.pl.assign(pl.begin(), pl.end());
      int best = -1; for (int v = 0; v < n; v++) { int h = min(pl[v], t.sz[t.col[v]] - 1 - pl[v]); if (h <= 4 && h > best) { best = h; t.u = v; } } break; } }
  else if (kind == 2 || kind == 3) {         // star with k leaves: joined at the centre, or at the leaf on place 4
    int k = rnd(10, max<ll>(10, min<ll>(DCAP, gmax - 1))); add(0); t.pl = {0}; for (int i = 0; i < k; i++) { add(1); E.push_back({0, i + 1}); t.pl.push_back(i); } t.u = kind == 2 ? 0 : 5; }
  else if (kind == 4) {                      // a long path, joined at its 9th node (place 4) or its end
    ll n = rnd(gmax / 2, gmax); for (ll i = 0; i < n; i++) { add(i & 1); if (i) E.push_back({(int)i - 1, (int)i}); t.pl.push_back(i / 2); } t.u = (rnd(0, 1) && n > 12) ? 8 : 0; }
  else {                                     // a long lobster stretch, up to 9/10 of its host, first spine node on place pi
    for (;;) { Stretch s = word(gmax - 3); ll n = s.nodes(); ll A = s.c0.back(); int pi = rnd(0, 4); vector<uint32_t> loc;
      ll eA = ((s.w.size() - 1) & 1) ? n - A : A; if (!labelPiece(s, 0, s.w.size(), pi, eA - 1 - (pi ? 0 : 1), loc)) continue;
      t = Tip(); t.kind = kind; E.clear(); for (size_t i = 0; i < s.w.size(); i++) { int c = i & 1, l = s.w[i]; ll v = t.n; add(c); if (i) E.push_back({(int)(s.nd[i - 1]), (int)v}); if (l) { add(1 - c); E.push_back({(int)v, (int)v + 1}); for (int j = 2; j <= l; j++) { add(c); E.push_back({(int)v + 1, (int)v + j}); } } }
      t.pl = loc; t.u = 0; break; } }
  ll p = t.pl[t.u], d = t.sz[t.col[t.u]] - 1 - p;
  if (p > d) { for (ll v = 0; v < t.n; v++) t.pl[v] = t.sz[t.col[v]] - 1 - t.pl[v]; swap(p, d); }
  REQ(p <= 4, "tip: joining node not within 4 (place %lld)", (long long)p); t.pi = p;
  t.off = NN; NN += t.n; for (auto &e : E) ED.push_back({t.off + e.first, t.off + e.second});
  TIPKIND[kind]++; TP.push_back(t); return TP.size() - 1;
}

// ================================================================ rough to real
static int CTRL = 0; static ll CTRLHIT;
struct Dem { bool depth; ll v; };
static const char *realise(const Line &L, vector<ll> &fin, ll &maxK) {
  int K = L.ord.size(); maxK = max<ll>(maxK, K);
  struct Re { ll n = 0, c[2] = {0, 0}, below[2] = {0, 0}, lf = 0, lt = 0; int colf = 0, coll = 0; };
  vector<Re> re(K); map<int, int> at; for (int i = 0; i < K; i++) at[L.ord[i]] = i;
  // letter cuts: the boundary nearest the rough one
  auto cutAt = [&](const Stretch &s, ll x) { size_t i = lower_bound(s.nd.begin(), s.nd.end(), (uint32_t)max<ll>(0, x)) - s.nd.begin(); if (i >= s.nd.size()) i = s.nd.size() - 1; if (i && x - (ll)s.nd[i - 1] < (ll)s.nd[i] - x) i--; return (ll)i; };
  vector<int> gcol(NN, -1); { vector<vector<ll>> ad(NN); for (auto &e : ED) { ad[e.first].push_back(e.second); ad[e.second].push_back(e.first); }
    vector<ll> q = {0}; gcol[0] = 0; for (size_t i = 0; i < q.size(); i++) for (ll y : ad[q[i]]) if (gcol[y] < 0) { gcol[y] = 1 - gcol[q[i]]; q.push_back(y); } REQ((ll)q.size() == NN && (ll)ED.size() == NN - 1, "not a tree"); }
  ll belowN = 0, belowC[2] = {0, 0}; vector<ll> M(K);
  for (int i = 0; i < K; i++) { const Block &b = BL[L.ord[i]]; Re &r = re[i]; r.below[0] = belowC[0]; r.below[1] = belowC[1];
    ll first = 0, lastn = 0;
    if (b.kind == PIECE) { const Stretch &s = ST[b.st]; r.lf = cutAt(s, b.from); r.lt = b.from + b.len >= (ll)s.nodes() ? (ll)s.w.size() : cutAt(s, b.from + b.len);
      REQ(r.lt - r.lf >= 6, "piece too short");
      r.n = s.nd[r.lt] - s.nd[r.lf]; for (ll v = s.off + s.nd[r.lf]; v < s.off + s.nd[r.lt]; v++) r.c[gcol[v]]++; first = s.off + s.nd[r.lf]; lastn = s.off + s.nd[r.lt - 1]; }
    else if (b.kind == JUN) { r.n = 1; r.c[gcol[b.st]] = 1; first = lastn = b.st; }
    else { const Tip &t = TP[b.st]; r.n = t.n; for (ll v = 0; v < t.n; v++) r.c[gcol[t.off + v]]++; first = lastn = t.off + t.u; }
    r.colf = gcol[first]; r.coll = gcol[lastn]; belowN += r.n; belowC[0] += r.c[0]; belowC[1] += r.c[1]; M[i] = belowN; }
  REQ(belowN == NN, "blocks do not cover the tree (%lld of %lld)", (long long)belowN, (long long)NN);
  vector<array<Dem, 2>> dem(K); vector<array<bool, 2>> set(K, {false, false}); vector<int> tipPlace(K, -1);
  auto col = [&](int i, int e) { return e ? re[i].coll : re[i].colf; };
  auto finalOf = [&](int i, int e) { int c = col(i, e); Dem d = dem[i][e]; return re[i].below[c] + (d.depth ? re[i].c[c] - 1 - d.v : d.v); };
  auto give = [&](int i, int e, bool depth, ll v) { dem[i][e] = {depth, v}; set[i][e] = true; };
  int firstFree = -1;
  for (int i = 0; i + 1 < K; i++) { Cut c = L.cut[i]; int a = at[c.a], b = at[c.b], ea = c.ea, eb = c.eb;
    auto isFree = [&](int j, int e) { const Block &x = BL[L.ord[j]]; return x.kind == PIECE && x.e[e].how == FREE; };
    if (isFree(a, ea)) { swap(a, b); swap(ea, eb); }
    Kind ka = BL[L.ord[a]].kind, kb = BL[L.ord[b]].kind;
    if (!isFree(b, eb)) {
      if (ka != PIECE && kb != PIECE) return "edge between two non-pieces";
      if (ka == PIECE) { swap(a, b); swap(ea, eb); swap(ka, kb); }                 // a: junction or tip, b: piece
      bool below = a < b;
      if (ka == JUN) { give(a, 0, false, 0); give(b, eb, !below, 0); }
      else if (ka == TIP) { const Tip &t = TP[BL[L.ord[a]].st]; bool turn = CTRL == 1 && t.pl[t.u] * 2 + 1 != (ll)t.sz[t.col[t.u]]; if (turn) CTRLHIT++;
        give(b, eb, !below, t.pi);                                                   // piece above: place pi; below: depth pi
        tipPlace[a] = (below != turn) ? 1 : 0;                                       // 1: u must be pi deep
        give(a, 0, tipPlace[a] == 1, t.pi); }
      else return "two pieces joined by two pinned ends";
    } else {
      Kind k = ka; if (k == TIP) return "tip with a free partner";
      if (k == JUN) give(a, 0, false, 0); else give(a, ea, BL[L.ord[a]].e[ea].how == TOP, 1);
      int cy = col(b, eb); ll q = M[i] - 1 - finalOf(a, ea) - re[b].below[cy];
      if (CTRL == 3) { ll h = M[i] / 2 - finalOf(a, ea) - (re[b].below[0] + re[b].below[1]) / 2; q = h; CTRLHIT++; }
      if (CTRL == 2 && firstFree < 0) { q += 1; firstFree = i; CTRLHIT++; }
      if (q < 0 || q >= re[b].c[cy]) return "a free end falls outside its block";
      give(b, eb, false, q);
    } }
  for (int i = 0; i < K; i++) { const Block &b = BL[L.ord[i]]; if (b.kind != PIECE) continue;
    for (int e = 0; e < 2; e++) if (!set[i][e]) { REQ(set[i][1 - e], "piece with both ends unused");
        const End &o = b.e[1 - e]; if (o.how == FREE) give(i, e, false, 1); else give(i, e, o.how == BOT, 1); } }
  fin.assign(NN, -1);
  for (int i = 0; i < K; i++) { const Block &b = BL[L.ord[i]]; Re &r = re[i];
    if (b.kind == JUN) { fin[b.st] = r.below[gcol[b.st]]; continue; }
    if (b.kind == TIP) { const Tip &t = TP[b.st]; bool deep = tipPlace[i] == 1; REQ(tipPlace[i] >= 0, "tip on no edge");
      for (ll v = 0; v < t.n; v++) { int c = gcol[t.off + v]; ll p = t.pl[v]; if (deep) p = t.sz[t.col[v]] - 1 - p; fin[t.off + v] = r.below[c] + p; } continue; }
    const Stretch &s = ST[b.st]; ll pq[2];
    for (int e = 0; e < 2; e++) { int c = col(i, e); pq[e] = dem[i][e].depth ? r.c[c] - 1 - dem[i][e].v : dem[i][e].v; }
    vector<uint32_t> loc; ll p = pq[0], q = pq[1];
    if (!labelPiece(s, r.lf, r.lt, p, q, loc)) return "no labelling found for a piece";
    if (!pieceRight(s, r.lf, r.lt, p, q, loc)) return "labeller returned a wrong piece";
    for (size_t li = r.lf; li < (size_t)r.lt; li++) { int l = s.w[li]; ll v = s.off + s.nd[li]; for (int j = 0; j <= l; j++) fin[v + j] = r.below[gcol[v + j]] + loc[s.nd[li] - s.nd[r.lf] + j]; }
  }
  return nullptr;
}
// the definition: places on the two colours, each used once; labels 0..n-1; lengths 1..n-1 once each; alpha
static const char *test(const vector<ll> &fin) {
  vector<vector<ll>> ad(NN); for (auto &e : ED) { ad[e.first].push_back(e.second); ad[e.second].push_back(e.first); }
  vector<int> col(NN, -1); vector<ll> q = {0}; col[0] = 0; for (size_t i = 0; i < q.size(); i++) for (ll y : ad[q[i]]) if (col[y] < 0) { col[y] = 1 - col[q[i]]; q.push_back(y); }
  ll sz[2] = {0, 0}; for (ll v = 0; v < NN; v++) sz[col[v]]++;
  vector<ll> lab(NN); vector<char> seen(NN), len(NN);
  for (ll v = 0; v < NN; v++) { int c = col[v]; if (fin[v] < 0 || fin[v] >= sz[c]) return "place out of range"; lab[v] = c ? sz[0] + fin[v] : sz[0] - 1 - fin[v]; if (seen[lab[v]]) return "label twice"; seen[lab[v]] = 1; }
  for (auto &e : ED) { ll a = lab[e.first], b = lab[e.second], d = llabs(a - b); if (d < 1 || d >= NN || len[d]) return "length twice"; len[d] = 1; if ((a < sz[0]) == (b < sz[0])) return "not alpha"; }
  return nullptr;
}

// ================================================================ drivers
static void reset() { BL.clear(); ST.clear(); ED.clear(); TP.clear(); NN = 0; CACHE.clear(); }

static int lemma() {
  ll checked = 0, lines = 0;
  for (ll m = 2; m <= 7; m++) for (ll f = 12 * m; f <= 30 * m; f++) for (ll g = 1; g <= f - 6 * m; g++) {
    Comp c{0, 0, f, g, m, m}; ll s = f + g; BL.clear(); checked++;
    for (ll t = m; t <= s; t++) { if (t > s - m && t < s) continue; int n = 0;
      for (int a = 0; a < 5; a++) if (arFits(c, a, t)) { Line L; REQ(composite(c, a, t, L), "row %s not built m %lld f %lld g %lld t %lld", ARN[a], m, f, g, t); const char *b = verify(L, m, m, true, t); REQ(!b, "row %s: %s (m %lld f %lld g %lld t %lld)", ARN[a], b, m, f, g, t); n++; lines++; }
      REQ(n, "root on top: no row for m %lld f %lld g %lld t %lld", m, f, g, t); }
    for (ll x = m; x <= s - m; x++) { int n = 0; for (int a = 5; a < 7; a++) if (arFits(c, a, x)) { Line L; composite(c, a, x, L); const char *b = verify(L, m, m, false, 0); REQ(!b, "row %s: %s", ARN[a], b); n++; lines++; }
      REQ(n, "free root: no row for m %lld f %lld g %lld x %lld", m, f, g, x); } }
  printf("lemma: %lld triples (m, f, g) with g <= f - 6m, every root place, %lld rough labellings checked: all right\n", checked, lines);
  // control: the hypothesis cannot be dropped to g <= f - 5m
  ll holes = 0; for (ll m = 2; m <= 7; m++) { ll f = 20 * m, g = f - 5 * m; Comp c{0, 0, f, g, m, m}; for (ll t = m; t <= f + g - m; t++) { bool any = false; for (int a = 0; a < 5; a++) any |= arFits(c, a, t); holes += !any; } }
  REQ(holes > 0, "control: no hole at g = f - 5m"); printf("control: at g = f - 5m there are %lld places with no row\n", holes);
  return 0;
}

// lead: for g > f - 6m, is there ANY order of p0, p1, p2, G that reaches the places the table misses?
static int lead() {
  for (ll m : {2, 3}) for (ll f : {20 * m}) for (ll g : {f - 4 * m, f, 2 * f, 4 * f}) {
    Comp k{0, 0, f, g, m, m}; vector<ll> miss; for (ll t = m; t <= f + g - m; t++) { bool any = false; for (int a = 0; a < 5; a++) any |= arFits(k, a, t); if (!any) miss.push_back(t); }
    ll got = 0;
    for (ll t : miss) { bool found = false;
      for (ll p0 = m; p0 <= f && !found; p0++) for (ll p1 = 0; p0 + p1 <= f && !found; p1++) { ll p2 = f - p0 - p1;
        if ((p1 && p1 < m) || (p2 && p2 < m) || (!p1 && p2)) continue;
        vector<ll> len = {p0}; if (p1) len.push_back(p1); if (p2) len.push_back(p2); int np = len.size(); len.push_back(g); int n = np + 1;
        vector<int> ord(n); iota(ord.begin(), ord.end(), 0);
        do { vector<ll> lo(n + 1, 0); vector<int> at(n); for (int i = 0; i < n; i++) { at[ord[i]] = i; lo[i + 1] = lo[i] + len[ord[i]]; }
          if (lo[at[0] + 1] != t) continue;
          vector<int> perm(n - 1); iota(perm.begin(), perm.end(), 0);       // tree edge j joins part j and j+1; boundary perm[j]
          do { bool cross = true; for (int j = 0; j < n - 1; j++) { int i = perm[j]; if (!((at[j] <= i) != (at[j + 1] <= i))) cross = false; } if (!cross) continue;
            // each edge: (end of j, end of j+1) pinned bottom / top, one of them perhaps free
            int E = n - 1; vector<int> ch(E, 0);
            function<bool(int, vector<End> &)> rec = [&](int j, vector<End> &en) -> bool {
              if (j == E) { BL.clear(); Line L; vector<int> id(n); for (int q = 0; q < np; q++) id[q] = nb(PIECE, 0, len[q], 0, en[2 * q], en[2 * q + 1]); id[np] = nb(TIP, 0, g, 0, en[2 * np], en[2 * np]);
                L.ord.resize(n); for (int q = 0; q < n; q++) L.ord[at[q]] = id[q]; L.cut.resize(n - 1);
                for (int q = 0; q < E; q++) L.cut[perm[q]] = {id[q], 1, id[q + 1], q + 1 == np ? 1 : 0};
                L.root = id[0]; L.re = 0; BL[id[0]].e[0] = End{TOP, 0}; return !verify(L, m, m, true, t); }
              int i = perm[j]; ll b = lo[i + 1];
              for (int ha = 0; ha < 3; ha++) for (int hb = 0; hb < 3; hb++) { if (ha == 2 && hb == 2) continue; if (j + 1 == np && hb == 2) continue;
                  int A = 2 * j + 1, B = 2 * (j + 1) + (j + 1 == np ? 1 : 0); ll la = lo[at[j]], lb = lo[at[j + 1]];
                  ll pa = ha == 0 ? la : ha == 1 ? la + len[j] : 0, pb = hb == 0 ? lb : hb == 1 ? lb + len[j + 1] : 0;
                  End ea{(How)ha, 0}, eb{(How)hb, 0};
                  if (ha == 2) { ea.off = 2 * b - pb - la; if (ea.off < m || len[j] - ea.off < m) continue; }
                  else if (hb == 2) { eb.off = 2 * b - pa - lb; if (eb.off < m || len[j + 1] - eb.off < m) continue; }
                  else if (pa + pb != 2 * b) continue;
                  en[A] = ea; en[B] = eb; if (j + 1 == np) en[2 * np] = eb; if (rec(j + 1, en)) return true; }
              return false; };
            vector<End> en(2 * n); if (rec(0, en)) found = true;
          } while (!found && next_permutation(perm.begin(), perm.end()));
        } while (!found && next_permutation(ord.begin(), ord.end()));
      }
      got += found; }
    printf("lead: m %lld f %lld g %lld: the table misses %zu places; some order of at most three parts and the tip reaches %lld of them\n", m, f, g, miss.size(), got);
  }
  return 0;
}

static int trees(const string &shape, int seed, int count, ll wfac, int ctrl) {
  CTRL = ctrl; RNG.seed(seed * 7919 + ctrl); ll right = 0, wrong = 0, built = 0, nmin = LLONG_MAX, nmax = 0, maxK = 0, noplace = 0, skipped = 0, dmax = 0; map<string, ll> why; ll mmin = LLONG_MAX, mmax = 0, gmaxr = 0, muUsed = 0;
  for (int it = 0; it < count; it++) {
    reset(); CTRLHIT = 0;
    int force = it % 4; FORCE = force;          // the arrangement that must appear
    DCAP = (it % 3 == 0 && shape == "1" && wfac <= 3) ? 200 : 20;
    int H = shape == "2" ? 2 : shape == "1" ? 1 : (int)rnd(1, 2);
    ll mu = 8 * 24 + 2 * (24 * 7 + 3 * (ll)(2 * DCAP)) + 20;   // above 8K + 2E + 20 for every tree built here
    ll w1 = wfac * mu, w2 = 4 * w1;
    bool top = shape == "top";
    ll deepest = top ? (H == 2 ? mu + w1 : mu) : (H == 2 ? mu + w1 + w2 : mu + w1);
    ll f0 = 61 * deepest;          // so that tips up to 9/10 satisfy g <= f - 6m (the theorems give f >= 71m)
    // tips: first one long or odd in turn
    int ntip = 0;
    auto endBr = [&](ll m, ll f) { Br *b = new Br(); b->end = true; int st = addStretch(f); ll fr = ST[st].nodes();
      int kind = ntip == 0 ? (it % 2 ? 5 : (it / 2) % 6) : (int)rnd(0, 5); if (kind == 5 && ntip > 1) kind = rnd(0, 4); ntip++;
      ll gm = fr * 9 / 10; if (kind == 4 && rnd(0, 1)) gm = fr / 20;
      int tp = makeTip(gm, kind); ll g = TP[tp].n; REQ(g * 10 <= fr * 9, "tip over 9/10"); REQ(g <= fr - 6 * m && fr >= 12 * m, "lemma's hypothesis");
      gmaxr = max(gmaxr, g * 1000 / fr); dmax = max<ll>(dmax, llabs((ll)TP[tp].sz[0] - TP[tp].sz[1]));
      ED.push_back({lastSpine(ST[st]), TP[tp].off + TP[tp].u});
      b->c = Comp{st, tp, fr, g, m, mu}; b->size = fr + g; b->m = m; b->mu = mu; mmin = min(mmin, m); mmax = max(mmax, m); return b; };
    auto junBr = [&](Br *a, Br *c, int R, ll m) { Br *b = new Br(); b->end = false; b->k[0] = a; b->k[1] = c; b->u = NN++; b->R = R; b->w = ST[b->R].nodes(); b->m = m; b->mu = mu;
      auto rootNode = [&](Br *x) { return x->end ? (ll)ST[x->c.st].off : lastSpine(ST[x->R]); };
      ED.push_back({b->u, rootNode(a)}); ED.push_back({b->u, rootNode(c)}); ED.push_back({b->u, (ll)ST[b->R].off}); b->size = a->size + c->size + b->w; return b; };
    auto len = [&](ll f) { return f + rnd(0, f / 4); };
    // m(branch) = mu + the parent stretches above it (inside the branch for the top node)
    // the parent stretch is made first: margins use its true node count
    auto height1 = [&](ll above, ll w, ll f) { int R = addStretch(w); ll m = above + ST[R].nodes(); Br *a = endBr(m, len(f)), *c = endBr(m, len(f)); return junBr(a, c, R, above); };
    Line L; bool ok = false; muUsed = mu;
    if (!top) {
      Br *T;
      if (H == 1) T = height1(mu, w1, f0);
      else { int R = addStretch(w1); ll below = mu + ST[R].nodes(); Br *a = height1(below, w2, f0); Br *c = endBr(below, a->size + rnd(-(ll)(a->size / 6), a->size / 6)); T = junBr(a, c, R, mu); }
      for (int tr = 0; tr < 4000 && !ok; tr++) {
        BL.clear(); ll z = rnd(T->w + 1, T->size);
        if (H == 1 && tr < 2000) {   // aim at the forced arrangement
          int r = rnd(0, 3); Br *P = T->k[r & 1], *F = T->k[1 - (r & 1)]; Comp &c = P->c; ll s = c.f + c.g, lo, hi;
          if (force == 0) { lo = c.m; hi = (c.f - c.m) / 2; } else if (force == 1) { lo = 2 * c.m; hi = c.f - 3 * c.m; } else if (force == 2) { lo = c.g + 3 * c.m; hi = s - 2 * c.m; } else { lo = s - 3 * c.m; hi = s - c.m; }
          if (lo > hi) continue; z = (r & 2) ? rnd(lo, hi) + T->w : rnd(lo, hi) + F->size + T->w; }
        ok = rootTop(T, z, L);
      }
    } else {   // the top node: three branches, no parent stretch at u
      vector<Br *> B; B.push_back(H == 2 ? height1(mu, w1, f0) : endBr(mu, len(f0))); ll big = B[0]->size;
      B.push_back(endBr(mu, len(f0))); B.push_back(rnd(0, 1) ? height1(mu, w1, f0) : endBr(mu, big * rnd(1, 3)));
      int u = NN++; for (Br *x : B) ED.push_back({u, x->end ? (ll)ST[x->c.st].off : lastSpine(ST[x->R])});
      sort(B.begin(), B.end(), [](Br *a, Br *b) { return a->size < b->size; });
      Br *P = B[0], *F2 = B[1], *F3 = B[2]; if (rnd(0, 1)) swap(F2, F3);
      for (int tr = 0; tr < 4000 && !ok; tr++) { BL.clear();
        ll t = rnd(1, P->size - 1);
        if (P->end) { Comp &c = P->c; ll s = c.f + c.g; ll lo = force == 0 ? c.m : force == 1 ? 2 * c.m : force == 2 ? c.g + 3 * c.m : s - 3 * c.m, hi = force == 0 ? (c.f - c.m) / 2 : force == 1 ? c.f - 3 * c.m : force == 2 ? s - 2 * c.m : s - c.m; if (lo <= hi && tr < 2000) t = rnd(lo, hi); }
        Line lp, l2, l3; if (!rootTop(P, t, lp) || !freeRoot(F2, P->size - t, l2) || !freeRoot(F3, F3->size - t, l3)) continue;
        int ub = nb(JUN, u, 0); size_t iA = find(lp.ord.begin(), lp.ord.end(), lp.root) - lp.ord.begin();
        Line z = l3; z.cut.push_back({ub, 0, l3.root, l3.re});          // boundary F3 | P
        for (size_t i = 0; i <= iA; i++) { if (i) z.cut.push_back(lp.cut[i - 1]); z.ord.push_back(lp.ord[i]); }
        z.cut.push_back({lp.root, lp.re, ub, 0}); z.ord.push_back(ub);
        for (size_t i = iA + 1; i < lp.ord.size(); i++) { z.cut.push_back(lp.cut[i - 1]); z.ord.push_back(lp.ord[i]); }
        z.cut.push_back({ub, 0, l2.root, l2.re}); addLine(z.ord, z.cut, l2);
        const char *bad = verify(z, mu, mu, false, 0); REQ(!bad, "top node: %s", bad); L = z; ok = true; }
    }
    if (!ok) { noplace++; continue; }
    built++; nmin = min(nmin, NN); nmax = max(nmax, NN);
    // which rows are in this line (read off the line itself)
    { for (size_t tp = 0; tp < TP.size(); tp++) { int G = -1, st = -1; for (int b : L.ord) if (BL[b].kind == TIP && BL[b].st == (int)tp) G = b; for (auto &c : L.cut) if (c.b == G) st = BL[c.a].st;
          string s; vector<pair<ll, int>> pcs; for (int b : L.ord) if (BL[b].kind == PIECE && BL[b].st == st) pcs.push_back({BL[b].from, 0});
          sort(pcs.begin(), pcs.end()); for (int b : L.ord) { const Block &x = BL[b]; if (b == G) s += 'G'; else if (x.kind == PIECE && x.st == st) { int i = 0; while (pcs[i].first != x.from) i++; s += '0' + i; } }
          int row = s == "01G" ? 0 : s == "012G" ? 1 : s == "G201" ? 2 : s == "2G01" ? 3 : -1;
          if (s == "G0" || s == "0G") { const Block *p = 0; for (int b : L.ord) if (BL[b].kind == PIECE && BL[b].st == st) p = &BL[b]; row = s == "0G" ? 5 : p->e[0].how == FREE ? 6 : 4; }
          REQ(row >= 0, "unknown row %s", s.c_str()); USE[row]++; } }
    vector<ll> fin; const char *bad = realise(L, fin, maxK); if (!bad) bad = test(fin);
    if (CTRL && !CTRLHIT) { skipped++; continue; }
    if (bad) { wrong++; why[bad]++; } else right++;
    if (!CTRL && bad) printf("  tree %d (%lld nodes): %s\n", it, (long long)NN, bad);
    fflush(stdout);
  }
  printf("shape %s seed %d wfac %lld control %d: %lld right, %lld wrong of %lld trees built (%lld with no root place found, %lld where the control does not apply)\n", shape.c_str(), seed, wfac, ctrl, right, wrong, built, noplace, skipped);
  printf("  nodes %lld..%lld; margin of an end stretch %lld..%lld; mu %lld; most blocks %lld; tip up to %lld/1000 of its stretch; colour difference up to %lld\n", nmin, nmax, mmin, mmax, muUsed, maxK, gmaxr, dmax);
  printf("  rows used:"); for (int i = 0; i < 7; i++) printf(" [%s] %d", ARN[i], USE[i]); printf("\n  tips (one node, random, star at centre, star at leaf, path, long lobster):"); for (int i = 0; i < 6; i++) printf(" %lld", TIPKIND[i]); printf("\n");
  for (auto &p : why) printf("  refused: %s x %lld\n", p.first.c_str(), p.second);
  return CTRL ? (right ? 2 : 0) : (wrong || !right ? 1 : 0);
}

int main(int argc, char **argv) {
  string mode = argc > 1 ? argv[1] : "lemma";
  if (mode == "lemma") return lemma();
  if (mode == "lead") return lead();
  return trees(argv[2], atoi(argv[3]), atoi(argv[4]), argc > 5 ? atoll(argv[5]) : 3, argc > 6 ? atoi(argv[6]) : 0);
}
