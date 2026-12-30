// Reader B, half (B): all rooted trees with no listed piece cut away from the root, and the sizes they can have
// when the root is a centroid.  The argument is in ../gracious6_B_30dec.md, section 4.
//   avoid TABLE            the closure and the sizes
//   avoid TABLE test       reads rooted trees (n, then parents of nodes 1..n-1, parent < child), prints 1 = has a piece
#include <algorithm>
#include <bitset>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <numeric>
#include <set>
#include <string>
#include <vector>
using namespace std;
typedef vector<int> VI;
const int MA = 1024, MP = 4096;          // room for coloured cuts and for pairs of coloured cuts
typedef bitset<MA> A; typedef bitset<MP> P;
struct Forest { int full; VI cnt; int tot; };
int nS, nAt, nP;
map<VI, int> shapeOf;                    // sorted child shapes -> shape
vector<Forest> atom, one;                // cuts of lines with 2 or 3 cuts; lines with 1 cut
A partner[MA];                           // partner[a]: b such that {a,b} is a whole line
A third[MP];                             // third[p]: c such that pair p with c is a whole line
int pid[MA][MA]; int pa[MP], pb[MP], pflip[MP];
A hasPair[MA];                           // b with pid[a][b] >= 0
// coloured cut 2*a+c: c = 0 same colour as the node we stand at, 1 the other colour
struct State { int shape; A s1; P s2;
  bool operator<(const State& o) const {
    if (shape != o.shape) return shape < o.shape;
    int c = memcmp(&s1, &o.s1, sizeof(A)); if (c) return c < 0;
    return memcmp(&s2, &o.s2, sizeof(P)) < 0; } };
A flip(const A& x) { A y; for (int i = x._Find_first(); i < MA; i = x._Find_next(i)) y[i ^ 1] = 1; return y; }
P flip(const P& x) { P y; for (int i = x._Find_first(); i < MP; i = x._Find_next(i)) y[pflip[i]] = 1; return y; }
struct Kid { int shape; A s1; P s2; };   // a child's state with colours seen from the parent
Kid seen(const State& s) { return {s.shape, flip(s.s1), flip(s.s2)}; }

// what a set of children offers, one after the other; false if a whole line is found
struct Acc { A s1; P s2; };
void pairsUp(const A& x, const A& y, P& out) {
  for (int a = x._Find_first(); a < MA; a = x._Find_next(a)) { A z = hasPair[a] & y;
    for (int b = z._Find_first(); b < MA; b = z._Find_next(b)) out[pid[a][b]] = 1; } }
bool add(Acc& u, const Kid& c) {
  for (int a = c.s1._Find_first(); a < MA; a = c.s1._Find_next(a)) if ((partner[a] & u.s1).any()) return false;
  for (int p = c.s2._Find_first(); p < MP; p = c.s2._Find_next(p)) if ((third[p] & u.s1).any()) return false;
  for (int p = u.s2._Find_first(); p < MP; p = u.s2._Find_next(p)) if ((third[p] & c.s1).any()) return false;
  P np; pairsUp(u.s1, c.s1, np);
  u.s1 |= c.s1; u.s2 |= c.s2 | np; return true; }

// kind 0: more children may still come (cuts marked full are not looked at)
// kind 1: these are all children, and the node has a parent: full = all children taken
// kind 2: these are all children, and the node is the root: full = all children but one taken
bool node(const vector<const Kid*>& ch, int kind, State* out) {
  int m = ch.size(); static VI have; have.assign(nS, 0);
  for (auto c : ch) if (c->shape >= 0) have[c->shape]++;
  auto fits = [&](const Forest& f) {
    if (f.tot > m) return false;
    if (f.full && (kind == 0 || f.tot != (kind == 1 ? m : m - 1))) return false;
    for (int s = 0; s < nS; s++) if (f.cnt[s] > have[s]) return false;
    return true; };
  for (auto& f : one) if (fits(f)) return false;
  Acc all; for (auto c : ch) if (!add(all, *c)) return false;
  A own; P ownp;
  for (int a = 0; a < nAt; a++) if (fits(atom[a])) {
    VI left = atom[a].cnt; Acc r;                      // children not taken by this cut
    for (auto c : ch) { if (c->shape >= 0 && left[c->shape] > 0) { left[c->shape]--; continue; } if (!add(r, *c)) abort(); }
    if ((partner[2 * a] & r.s1).any()) return false;
    for (int p = r.s2._Find_first(); p < MP; p = r.s2._Find_next(p)) if (third[p][2 * a]) return false;
    own[2 * a] = 1; A z = hasPair[2 * a] & r.s1;
    for (int b = z._Find_first(); b < MA; b = z._Find_next(b)) ownp[pid[2 * a][b]] = 1; }
  if (out) { VI sh; bool ok = true; for (auto c : ch) { if (c->shape < 0) ok = false; sh.push_back(c->shape); }
    sort(sh.begin(), sh.end()); auto it = ok ? shapeOf.find(sh) : shapeOf.end();
    out->shape = it == shapeOf.end() ? -1 : it->second; out->s1 = all.s1 | own; out->s2 = all.s2 | ownp; }
  return true; }

FILE* fin;
int rd() { int x; if (fscanf(fin, "%d", &x) != 1) { puts("bad table"); exit(2); } return x; }
Forest rdF() { Forest f; f.full = rd(); f.tot = rd(); f.cnt.assign(nS, 0); for (int i = 0; i < f.tot; i++) f.cnt[rd()]++; return f; }
void load(const char* fn) {
  fin = fopen(fn, "r"); nS = rd();
  for (int i = 0; i < nS; i++) { VI v(rd()); for (int& x : v) x = rd(); sort(v.begin(), v.end()); shapeOf[v] = i; }
  nAt = rd(); if (2 * nAt > MA) { puts("too many cuts"); exit(2); }
  for (int i = 0; i < nAt; i++) atom.push_back(rdF());
  int n = rd(); for (int i = 0; i < n; i++) one.push_back(rdF());
  memset(pid, -1, sizeof pid); n = rd();
  auto pairId = [&](int a, int b) { if (pid[a][b] < 0) { if (nP >= MP) { puts("too many pairs"); exit(2); }
    pa[nP] = a; pb[nP] = b; pid[a][b] = pid[b][a] = nP++; hasPair[a][b] = hasPair[b][a] = 1; } return pid[a][b]; };
  while (n--) { VI v(rd()); for (int& x : v) x = rd();
    for (int fl = 0; fl < 2; fl++) { VI w = v; for (int& x : w) x ^= fl;
      if (w.size() == 2) partner[w[0]][w[1]] = partner[w[1]][w[0]] = 1;
      else for (int i = 0; i < 3; i++) third[pairId(w[(i + 1) % 3], w[(i + 2) % 3])][w[i]] = 1; } }
  for (int p = 0; p < nP; p++) pflip[p] = pid[pa[p] ^ 1][pb[p] ^ 1]; }

vector<State> st; vector<Kid> kid; map<State, int> idx;
struct Comp { VI ch; int to; };          // children (states, repeated) -> state of the node
vector<Comp> comp; vector<VI> tops;      // tops: child lists with no piece when the node is the root
long nsemi = 0; int maxKids = 0;
void visit(const VI& ch) {               // ch passed kind 0
  nsemi++; maxKids = max(maxKids, (int)ch.size());
  vector<const Kid*> v; for (int c : ch) v.push_back(&kid[c]);
  if (node(v, 2, nullptr)) tops.push_back(ch);
  State s; if (!node(v, 1, &s)) return;
  auto it = idx.find(s); int id;
  if (it == idx.end()) { id = st.size(); idx[s] = id; st.push_back(s); kid.push_back(seen(s)); } else id = it->second;
  comp.push_back({ch, id}); }
void grow(VI& ch, const VI& cand) {      // cand: states <= last child that may still be added (kind 0 is hereditary)
  VI ok; for (int c : cand) { ch.push_back(c); vector<const Kid*> v; for (int x : ch) v.push_back(&kid[x]);
    if (node(v, 0, nullptr)) ok.push_back(c); ch.pop_back(); }
  for (size_t i = 0; i < ok.size(); i++) { ch.push_back(ok[i]); visit(ch); grow(ch, VI(ok.begin(), ok.begin() + i + 1)); ch.pop_back(); } }

int main(int argc, char** argv) {
  setvbuf(stdout, 0, _IOLBF, 0); load(argv[1]);
  if (argc > 2) { int n; while (scanf("%d", &n) == 1) { VI par(n, -1); for (int i = 1; i < n; i++) if (scanf("%d", &par[i]) != 1) return 2;
      vector<vector<Kid>> ch(n); int bad = 0;
      for (int i = n - 1; i >= 0 && !bad; i--) { vector<const Kid*> v; for (auto& c : ch[i]) v.push_back(&c); State s;
        if (!node(v, i ? 1 : 2, &s)) bad = 1; else if (i) ch[par[i]].push_back(seen(s)); }
      printf("%d\n", bad); } return 0; }
  int limit = getenv("LIMIT") ? atoi(getenv("LIMIT")) : 20000;
  printf("table: %d shapes, %d one-node lines, %d cuts and %d pairs of cuts in the other lines\n", nS, (int)one.size(), nAt, nP);
  visit({});
  for (size_t i = 0; i < st.size(); i++) {
    if ((int)st.size() > limit) { printf("NOT CLOSED: more than %d kinds\n", limit); return 1; }
    VI c(i + 1); iota(c.begin(), c.end(), 0); VI ch(1, (int)i);
    if (!node({&kid[i]}, 0, nullptr)) continue;
    visit(ch); grow(ch, c);
    if (i % 100 == 99) fprintf(stderr, "  %zu of %zu kinds, %ld child lists\n", i + 1, st.size(), nsemi); }
  int K = st.size();
  // bounded kinds: longest-path computation, peeling kinds all of whose compositions use settled kinds only
  vector<long> mx(K, -1); vector<vector<int>> by(K); for (size_t i = 0; i < comp.size(); i++) by[comp[i].to].push_back(i);
  for (bool ch = true; ch;) { ch = false; for (int s = 0; s < K; s++) if (mx[s] < 0) { long b = 0; bool ok = true;
      for (int i : by[s]) { long t = 1; for (int c : comp[i].ch) { if (mx[c] < 0) { ok = false; break; } t += mx[c]; } if (!ok) break; b = max(b, t); }
      if (ok) { mx[s] = b; ch = true; } } }
  int unb = 0; long L = 0; for (int s = 0; s < K; s++) if (mx[s] < 0) unb++; else L = max(L, mx[s]);
  printf("closed: %d kinds of rooted tree without a piece (%d of them of unbounded size; the others have at most %ld nodes); "
         "%ld child lists, at most %d children\n", K, unb, L, nsemi, maxKids);
  long N1 = 0; int two = 0;
  for (auto& t : tops) { long b = 0; int u = 0; for (int c : t) if (mx[c] < 0) u++; else b += mx[c];
    if (u > 1) two++; N1 = max(N1, u ? 2 * (b + 1) : b + 1); }
  printf("child lists with two children of unbounded kinds: %d\n", two);
  if (two) { puts("NOT SETTLED"); return 1; }
  printf("so a centroid-rooted tree without a piece has at most N1 = %ld nodes\n", N1);
  const int CAP = 2048; if (N1 >= CAP) { puts("NOT SETTLED: raise CAP"); return 1; }
  typedef bitset<CAP> Z; vector<Z> sz(K); Z half; for (int i = 1; i <= N1 / 2; i++) half[i] = 1;
  auto sum = [&](const Z& x, const Z& y) { const Z &a = x.count() < y.count() ? x : y, &b = x.count() < y.count() ? y : x; Z r;
    for (int i = a._Find_first(); i < CAP; i = a._Find_next(i)) r |= b << i; return r; };
  vector<char> dirty(K, 1); int rounds = 0;
  for (bool ch = true; ch;) { ch = false; rounds++; vector<char> nd(K, 0);
    for (auto& c : comp) { bool go = c.ch.empty() && rounds == 1; for (int x : c.ch) go |= dirty[x] | nd[x]; if (!go) continue;
      Z r; r[1] = 1; for (int x : c.ch) { r = sum(r, sz[x]) & half; if (r.none()) break; }
      if ((r & ~sz[c.to]).any()) { sz[c.to] |= r; nd[c.to] = 1; ch = true; } }
    dirty = nd; }
  // exact sizes with every branch at most half the nodes.  At most one child can exceed B = sum of the others + 1,
  // so go through the size of the largest branch: all branches <= h, one = h, n >= 2h.
  Z ans;
  for (auto& t : tops) { VI u = t; int m = u.size();
    if (!m) { ans[1] = 1; continue; }
    // n is possible iff some choice of sizes has sum n-1 and maximum <= n/2: cut all tables at h, for every h
    long hi = 0; for (int c : u) { int z = 0; for (int i = sz[c]._Find_first(); i < CAP; i = sz[c]._Find_next(i)) z = i; hi = max(hi, (long)z); }
    Z le; Z before; before.reset();
    for (int h = 1; h <= hi; h++) { le[h] = 1; bool any = false; for (int c : u) any |= sz[c][h]; if (!any) continue;
      Z r; r[1] = 1; for (int c : u) { r = sum(r, sz[c] & le); if (r.none()) break; }
      for (int n = r._Find_next(2 * h - 1); n < CAP; n = r._Find_next(n)) ans[n] = 1; } }
  printf("edges of the centroid-rooted trees with no listed piece cut away from the root:");
  int last = 0; for (int n = 1; n < CAP; n++) if (ans[n]) { printf(" %d", n - 1); last = n - 1; }
  printf("\nlargest: %d edges\n", last); return 0; }
