// rehang.cpp -- leaf-by-leaf building of graceful labellings with at most one re-hung bracket per step.
//
// Placement on n labels: p[k] (k = 1..n-1), bracket k joins p[k] and p[k]+k.  Packed in a u64,
// 4 bits per length (n <= 16).  Tree shapes are 64-bit AHU-style hashes (centre-rooted);
// checked against the tree counts 1,1,1,2,3,6,11,23,47,106,235,551,1301,3159,7741.
//
// A step P (n labels, tree T) -> Q (n+1 labels, tree T + a leaf, as shapes):
//   insert cell x (labels >= x move up one, brackets over x stretch), keep all old brackets but
//   at most c (as pairs of feet), add the new ones.  c = E.  Same definition as onestep.cpp, but
//   edge sets are compared exactly (onestep's u64 edge masks alias for n >= 12, see REPORT).
//
// Modes:
//   rehang chain N c [menu]     forward reachability, E <= c; menu = comma list of allowed E=1 step types
//   rehang cost N [menu]        min number of E=1 steps per tree; chains for trees needing >= 1
//   rehang orders N             shape orders (leaf-addition sequences) for every tree on <= N vertices
//   rehang dead N               E=0 "dead" placements: no interior clean insertion
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef unsigned long long u64;
const int MX = 17;

static inline int gp(u64 c, int k) { return (c >> (4 * (k - 1))) & 15; }
static inline u64 H(u64 x) {
  x += 0x9e3779b97f4a7c15ULL;
  x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
  x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
  return x ^ (x >> 31);
}

// ---------------- tree hashing ----------------
struct TA {
  int n; int deg[MX + 1]; int adj[MX + 1][MX];
  void init(int nn) { n = nn; for (int i = 1; i <= n; i++) deg[i] = 0; }
  void add(int a, int b) { adj[a][deg[a]++] = b; adj[b][deg[b]++] = a; }
};
static u64 rh(const TA& t, int v, int p) {
  u64 ch[MX]; int c = 0;
  for (int i = 0; i < t.deg[v]; i++) { int w = t.adj[v][i]; if (w != p) ch[c++] = rh(t, w, v); }
  sort(ch, ch + c);
  u64 h = H(1000 + c);
  for (int i = 0; i < c; i++) h = H(h ^ (ch[i] * 0x2545F4914F6CDD1DULL + i));
  return h;
}
static u64 thash(const TA& t) {
  int n = t.n;
  if (n == 1) return H(7);
  int deg[MX + 1], q[MX + 1], qn = 0; bool gone[MX + 1] = {0};
  for (int i = 1; i <= n; i++) { deg[i] = t.deg[i]; if (deg[i] <= 1) q[qn++] = i; }
  int rem = n;
  while (rem > 2) {
    int nq[MX + 1], nn = 0;
    for (int a = 0; a < qn; a++) { int l = q[a]; gone[l] = 1; rem--; for (int i = 0; i < t.deg[l]; i++) { int w = t.adj[l][i]; if (!gone[w] && --deg[w] == 1) nq[nn++] = w; } }
    memcpy(q, nq, sizeof(int) * nn); qn = nn;
  }
  int c[2], cn = 0; for (int i = 1; i <= n; i++) if (!gone[i]) c[cn++] = i;
  if (cn == 1) return H(rh(t, c[0], 0) ^ 0xAAAAULL);
  u64 a = rh(t, c[0], c[1]), b = rh(t, c[1], c[0]); if (a > b) swap(a, b);
  return H(H(a ^ 0x5555ULL) ^ b);
}
// tree of a code on m labels, optionally deleting vertex u (relabel)
static void codeTree(u64 code, int m, TA& t, int skip = 0) {
  t.init(skip ? m - 1 : m);
  for (int k = 1; k < m; k++) {
    int a = gp(code, k), b = a + k;
    if (a == skip || b == skip) continue;
    if (skip) { if (a > skip) a--; if (b > skip) b--; }
    t.add(a, b);
  }
}
static u64 shapeOfCode(u64 code, int m) { TA t; codeTree(code, m, t); return thash(t); }

// ---------------- all tree shapes (representatives), down-shapes ----------------
struct ShapeInfo { vector<pair<int,int>> edges; u64 h; vector<u64> down; };
vector<ShapeInfo> SHP[MX + 1];
unordered_map<u64, int> SHI[MX + 1];
static u64 hashEdges(int n, const vector<pair<int,int>>& e, int skip = 0) {
  TA t; t.init(skip ? n - 1 : n);
  for (auto [a, b] : e) { if (a == skip || b == skip) continue; if (skip) { if (a > skip) a--; if (b > skip) b--; } t.add(a, b); }
  return thash(t);
}
void buildShapes(int N) {
  SHP[1].push_back({{}, 0, {}}); SHP[1][0].h = hashEdges(1, {}); SHI[1][SHP[1][0].h] = 0;
  for (int n = 2; n <= N; n++) {
    for (auto& s : SHP[n - 1]) for (int v = 1; v <= n - 1; v++) {
      auto e = s.edges; e.push_back({v, n});
      u64 h = hashEdges(n, e);
      if (!SHI[n].count(h)) { SHI[n][h] = SHP[n].size(); SHP[n].push_back({e, h, {}}); }
    }
    for (auto& s : SHP[n]) {
      vector<int> deg(n + 1); for (auto [a, b] : s.edges) deg[a]++, deg[b]++;
      set<u64> d; for (int u = 1; u <= n; u++) if (deg[u] == 1) d.insert(hashEdges(n, s.edges, u));
      s.down.assign(d.begin(), d.end());
    }
  }
}
static const long TREECOUNT[] = {0, 1, 1, 1, 2, 3, 6, 11, 23, 47, 106, 235, 551, 1301, 3159, 7741, 19320, 48629};

// describe a tree: spider legs or branch structure
string describe(const vector<pair<int,int>>& e, int n) {
  vector<vector<int>> adj(n + 1); for (auto [a, b] : e) adj[a].push_back(b), adj[b].push_back(a);
  vector<int> br; for (int v = 1; v <= n; v++) if (adj[v].size() >= 3) br.push_back(v);
  if (br.empty()) return "P" + to_string(n);
  auto legs = [&](int b) {
    vector<int> L;
    for (int w : adj[b]) { int prev = b, cur = w, len = 1; while (adj[cur].size() == 2) { int nx = adj[cur][0] == prev ? adj[cur][1] : adj[cur][0]; prev = cur; cur = nx; len++; } if (adj[cur].size() == 1) L.push_back(len); }
    sort(L.rbegin(), L.rend()); return L;
  };
  string s;
  if (br.size() == 1) { s = "S("; auto L = legs(br[0]); for (size_t i = 0; i < L.size(); i++) s += (i ? "," : "") + to_string(L[i]); return s + ")"; }
  // several branch vertices: list legs of each, and distances between consecutive
  vector<int> dist(n + 1, -1);
  s = to_string(br.size()) + " branch: ";
  for (size_t i = 0; i < br.size(); i++) {
    auto L = legs(br[i]); s += "[deg" + to_string(adj[br[i]].size()) + " legs ";
    for (size_t j = 0; j < L.size(); j++) s += (j ? "," : "") + to_string(L[j]);
    s += "]";
  }
  // distances between branch vertices
  s += " d=";
  for (size_t i = 0; i < br.size(); i++) {
    fill(dist.begin(), dist.end(), -1); dist[br[i]] = 0; queue<int> q; q.push(br[i]);
    while (!q.empty()) { int v = q.front(); q.pop(); for (int w : adj[v]) if (dist[w] < 0) dist[w] = dist[v] + 1, q.push(w); }
    for (size_t j = i + 1; j < br.size(); j++) s += to_string(dist[br[j]]) + (j + 1 < br.size() || i + 2 < br.size() ? "/" : "");
  }
  return s;
}
string describeCode(u64 code, int m) { vector<pair<int,int>> e; for (int k = 1; k < m; k++) e.push_back({gp(code, k), gp(code, k) + k}); return describe(e, m); }
string edgesStr(u64 code, int m) { string s; for (int k = m - 1; k >= 1; k--) s += to_string(gp(code, k)) + "-" + to_string(gp(code, k) + k) + " "; return s; }
string draw(u64 code, int m, int mark = 0) {
  string s;
  for (int k = m - 1; k >= 1; k--) {
    string row(3 * m, ' ');
    int a = gp(code, k), b = a + k;
    for (int i = 1; i <= m; i++) row[3 * i - 2] = '.';
    row[3 * a - 2] = '|'; row[3 * b - 2] = '|';
    for (int i = 3 * a - 1; i < 3 * b - 2; i++) row[i] = '_';
    char buf[16]; snprintf(buf, sizeof buf, "%3d ", k);
    s += buf + row + (mark == k ? "   <==" : "") + "\n";
  }
  string lab = "    ";
  for (int i = 1; i <= m; i++) { char b[8]; snprintf(b, sizeof b, "%-3d", i); lab += b; }
  return s + lab + "\n";
}

// ---------------- the step generator ----------------
// meta of one step
struct Meta {
  int8_t cost, x, k0;   // k0 = removed old bracket (its old length), 0 if none
  int8_t deg;           // degree of x in Q
  int8_t y1, y2;        // other feet of x's new brackets (y2 = 0 if deg 1)
  int8_t ga, gb;        // re-hung bracket (deg 1, cost 1)
  int8_t ea, eb;        // feet of the removed bracket after insertion
  int8_t coll;          // insertion produced a length collision (fixed by the removal)
  int8_t faithful;      // Q minus x is T (deg 1)
  int8_t lenE, lenG, lenF, d; // lengths: removed (after stretch), re-hung, new leaf bracket, freed by stretch (0 if coll)
};

// Step-type names (for E=1 steps):
//   deg 1 (new cell is a leaf, one other bracket re-hung, g):
//     RS  rail slide    : g has e's (stretched) length, moved by 1
//     RF  rail flip     : g has e's length and shares a foot with e (pivots over that foot)
//     RJ  rail jump     : g has e's length, moved by >1, no shared foot
//     TP  trade pivot   : g has another length, shares a foot with e
//     TJ  trade jump    : g has another length, no shared foot
//   deg 2 (new cell has two brackets; one old bracket gone):
//     SUB subdivide     : x's brackets go to both feet of e (x put into the middle of e)
//     PIV pivot-to-x    : x's brackets go to one foot of e and elsewhere
//     JX  jump-to-x     : x's brackets go to two vertices, neither a foot of e
//   suffix "*" if the insertion produced a collision (removal forced)
string stepType(const Meta& mt) {
  if (mt.cost == 0) return "E0";
  string s;
  if (mt.deg == 1) {
    bool share = (mt.ga == mt.ea || mt.ga == mt.eb || mt.gb == mt.ea || mt.gb == mt.eb);
    if (mt.lenG == mt.lenE) { int dl = abs(mt.ga - mt.ea); s = dl == 1 ? "RS" : (share ? "RF" : "RJ"); }
    else s = share ? "TP" : "TJ";
  } else {
    set<int> ys = {mt.y1, mt.y2};
    int hit = ys.count(mt.ea) + ys.count(mt.eb);
    s = hit == 2 ? "SUB" : (hit == 1 ? "PIV" : "JX");
  }
  return s;
}

// does some leaf of Q (m labels) give shape sh?  prefer leaf x.  returns 2 if x works, 1 if another leaf, 0 none
static int downCheck(u64 Q, int m, u64 sh, int x) {
  int deg[MX + 1] = {0};
  for (int k = 1; k < m; k++) { deg[gp(Q, k)]++; deg[gp(Q, k) + k]++; }
  TA t;
  if (deg[x] == 1) { codeTree(Q, m, t, x); if (thash(t) == sh) return 2; }
  for (int u = 1; u <= m; u++) if (u != x && deg[u] == 1) { codeTree(Q, m, t, u); if (thash(t) == sh) return 1; }
  return 0;
}

template <class F>
void gen(u64 P, int n, int maxc, u64 shP, F&& emit) {
  int p[MX]; for (int k = 1; k < n; k++) p[k] = gp(P, k);
  int m = n + 1;
  for (int x = 1; x <= m; x++) {
    int A[MX], L[MX], cnt[MX + 2] = {0};
    for (int k = 1; k < n; k++) { int a = p[k], b = a + k; if (a >= x) a++; if (b >= x) b++; A[k] = a; L[k] = b - a; cnt[L[k]]++; }
    int coll = 0, collLen = -1, miss[MX], nm = 0;
    for (int l = 1; l <= n; l++) { if (cnt[l] == 0) miss[nm++] = l; if (cnt[l] >= 2) { coll++; collLen = l; } }
    auto base = [&](int skip) { u64 q = 0; for (int k = 1; k < n; k++) if (k != skip) q |= (u64)A[k] << (4 * (L[k] - 1)); return q; };
    if (coll == 0) {
      int d = miss[0];
      u64 q0 = base(0);
      for (int y : {x - d, x + d}) if (y >= 1 && y <= m) {
        Meta mt{}; mt.cost = 0; mt.x = x; mt.deg = 1; mt.y1 = y; mt.faithful = 1; mt.d = d; mt.lenF = d;
        emit(q0 | ((u64)min(x, y) << (4 * (d - 1))), mt);
      }
    }
    if (maxc < 1 || coll >= 2) continue;
    for (int k0 = 1; k0 < n; k0++) {
      if (coll == 1 && L[k0] != collLen) continue;
      int M1, M2;
      if (coll == 0) { M1 = miss[0]; M2 = L[k0]; } else { M1 = miss[0]; M2 = miss[1]; }
      // components of P' - e (vertices 1..m except x)
      int comp[MX + 2]; for (int v = 1; v <= m; v++) comp[v] = v;
      function<int(int)> fd = [&](int v) { while (comp[v] != v) v = comp[v] = comp[comp[v]]; return v; };
      for (int k = 1; k < n; k++) if (k != k0) { int a = fd(A[k]), b = fd(A[k] + L[k]); comp[a] = b; }
      int cmp[MX + 2]; for (int v = 1; v <= m; v++) cmp[v] = fd(v);
      int ea = A[k0], eb = A[k0] + L[k0];
      u64 qb = base(k0);
      Meta mt{}; mt.cost = 1; mt.x = x; mt.k0 = k0; mt.ea = ea; mt.eb = eb; mt.coll = coll; mt.lenE = L[k0]; mt.d = coll ? 0 : miss[0];
      // deg 1
      for (int sw = 0; sw < 2; sw++) {
        int lf = sw ? M2 : M1, lg = sw ? M1 : M2;
        for (int y : {x - lf, x + lf}) if (y >= 1 && y <= m) {
          for (int a = 1; a + lg <= m; a++) {
            int b = a + lg;
            if (a == x || b == x) continue;
            if (cmp[a] == cmp[b]) continue;
            if (a == ea && b == eb) continue;
            u64 Q = qb | ((u64)min(x, y) << (4 * (lf - 1))) | ((u64)a << (4 * (lg - 1)));
            int dc = downCheck(Q, m, shP, x);
            if (!dc) continue;
            Meta m2 = mt; m2.deg = 1; m2.y1 = y; m2.y2 = 0; m2.ga = a; m2.gb = b; m2.faithful = dc == 2; m2.lenG = lg; m2.lenF = lf;
            emit(Q, m2);
          }
        }
      }
      // deg 2
      for (int y1 : {x - M1, x + M1}) if (y1 >= 1 && y1 <= m)
        for (int y2 : {x - M2, x + M2}) if (y2 >= 1 && y2 <= m) {
          if (cmp[y1] == cmp[y2]) continue;
          u64 Q = qb | ((u64)min(x, y1) << (4 * (M1 - 1))) | ((u64)min(x, y2) << (4 * (M2 - 1)));
          int dc = downCheck(Q, m, shP, x);
          if (!dc) continue;
          Meta m2 = mt; m2.deg = 2; m2.y1 = y1; m2.y2 = y2; m2.faithful = 0; m2.lenF = 0; m2.lenG = 0;
          emit(Q, m2);
        }
    }
  }
}

// ---------------- concurrent hash table ----------------
struct Table {
  vector<atomic<u64>> key; vector<atomic<uint8_t>> cost; u64 mask;
  bool par = false; vector<u64> pcode; vector<Meta> pmeta; vector<omp_lock_t> locks;
  Table(u64 cap, bool parents) : key(cap), cost(cap), mask(cap - 1), par(parents) {
    for (u64 i = 0; i < cap; i++) { key[i].store(0, memory_order_relaxed); cost[i].store(255, memory_order_relaxed); }
    if (par) { pcode.assign(cap, 0); pmeta.assign(cap, Meta{}); locks.resize(4096); for (auto& l : locks) omp_init_lock(&l); }
  }
  u64 slot(u64 c) {
    u64 i = H(c) & mask;
    while (true) {
      u64 k = key[i].load(memory_order_relaxed);
      if (k == c) return i;
      if (k == 0) { u64 z = 0; if (key[i].compare_exchange_strong(z, c)) return i; if (z == c) return i; }
      i = (i + 1) & mask;
    }
  }
  void put(u64 c, uint8_t cs, u64 pc, const Meta& mt) {
    u64 i = slot(c);
    if (cost[i].load(memory_order_relaxed) <= cs) return;
    if (par) {
      omp_lock_t& l = locks[i & 4095]; omp_set_lock(&l);
      if (cost[i].load() > cs) { cost[i].store(cs); pcode[i] = pc; pmeta[i] = mt; }
      omp_unset_lock(&l);
    } else {
      uint8_t cur = cost[i].load();
      while (cur > cs && !cost[i].compare_exchange_weak(cur, cs)) {}
    }
  }
};

struct Level { vector<u64> code; vector<u64> shape; vector<uint8_t> cost; vector<u64> pcode; vector<Meta> pmeta; };

set<string> MENU; bool useMenu = false; int SEED = 0; int E1UNTIL = getenv("E1UNTIL") ? atoi(getenv("E1UNTIL")) : 0;
bool allowed(const Meta& mt) {
  if (mt.cost == 0) return true;
  if (!useMenu) return true;
  return MENU.count(stepType(mt)) > 0;
}

// forward run.  costs accumulate (number of E=1 steps).  keepParents for reconstruction.
vector<Level> LV;
void forward(int N, int maxc, bool keepParents, bool quiet = false) {
  LV.assign(N + 1, Level());
  LV[2].code = {1}; LV[2].shape = {shapeOfCode(1, 2)}; LV[2].cost = {0}; LV[2].pcode = {0}; LV[2].pmeta = {Meta{}};
  int start = 3;
  if (SEED > 2) {  // all tree placements on SEED labels
    int s = SEED; vector<int> par(s + 1); iota(par.begin(), par.end(), 0);
    function<int(int)> fd = [&](int v) { while (par[v] != v) v = par[v]; return v; };
    vector<u64> out;
    function<void(int, u64)> rec = [&](int k, u64 code) {
      if (k == 0) { out.push_back(code); return; }
      for (int p = 1; p + k <= s; p++) { int a = fd(p), b = fd(p + k); if (a == b) continue; par[a] = b; rec(k - 1, code | ((u64)p << (4 * (k - 1)))); par[a] = a; }
    };
    rec(s - 1, 0);
    auto& L = LV[s]; L.code = out; L.cost.assign(out.size(), 0); L.pcode.assign(out.size(), 0); L.pmeta.assign(out.size(), Meta{}); L.shape.resize(out.size());
    for (size_t i = 0; i < out.size(); i++) L.shape[i] = shapeOfCode(out[i], s);
    printf("  seed: all %zu tree placements on %d labels\n", out.size(), s);
    start = s + 1;
  }
  for (int m = start; m <= N; m++) {
    int n = m - 1;
    auto& cur = LV[n];
    u64 est = max<u64>(cur.code.size() * 12, 1024);
    u64 cap = 1; while (cap < est * 2) cap <<= 1;
    if (getenv("CAPLOG")) cap = 1ULL << atoi(getenv("CAPLOG"));
    Table T(cap, keepParents);
    double t0 = omp_get_wtime();
#pragma omp parallel for schedule(dynamic, 64)
    for (size_t i = 0; i < cur.code.size(); i++) {
      u64 P = cur.code[i]; uint8_t c = cur.cost[i];
      gen(P, n, (E1UNTIL && m > E1UNTIL) ? 0 : maxc, cur.shape[i], [&](u64 Q, const Meta& mt) {
        if (!allowed(mt)) return;
        T.put(Q, c + mt.cost, P, mt);
      });
    }
    auto& nx = LV[m];
    for (u64 i = 0; i < cap; i++) if (T.key[i].load(memory_order_relaxed)) {
      nx.code.push_back(T.key[i]); nx.cost.push_back(T.cost[i]);
      if (keepParents) { nx.pcode.push_back(T.pcode[i]); nx.pmeta.push_back(T.pmeta[i]); }
    }
    // free table
    { Table tmp(1, false); }
    nx.shape.resize(nx.code.size());
#pragma omp parallel for schedule(static)
    for (size_t i = 0; i < nx.code.size(); i++) nx.shape[i] = shapeOfCode(nx.code[i], m);
    if (!quiet) {
      map<u64, int> best; for (size_t i = 0; i < nx.code.size(); i++) { auto it = best.find(nx.shape[i]); if (it == best.end() || it->second > nx.cost[i]) best[nx.shape[i]] = nx.cost[i]; }
      map<int, int> hist; for (auto& [s, c] : best) hist[c]++;
      printf("  m=%d placements reached %zu, trees %zu / %ld   (%.1fs)   trees by min #E1 steps:", m, nx.code.size(), best.size(), TREECOUNT[m], omp_get_wtime() - t0);
      for (auto [c, k] : hist) printf(" %d:%d", c, k);
      printf("\n");
      if (!SHP[m].empty()) for (auto& sh : SHP[m]) if (!best.count(sh.h)) printf("     missed: %s   edges", describe(sh.edges, m).c_str()), [&]{ for (auto [a,b] : sh.edges) printf(" %d-%d", a, b); printf("\n"); }();
      fflush(stdout);
    }
    if (m > 2 && !keepParents && m - 1 > 2) { vector<u64>().swap(LV[m - 1].code); }  // keep memory small
    if (!keepParents) { vector<u64>().swap(LV[n].shape); vector<uint8_t>().swap(LV[n].cost); vector<u64>().swap(LV[n].code); }
  }
}


// ---------------- helpers on kept levels ----------------
void sortLevel(int m) {
  auto& L = LV[m]; size_t K = L.code.size();
  vector<size_t> id(K); iota(id.begin(), id.end(), 0);
  sort(id.begin(), id.end(), [&](size_t a, size_t b) { return L.code[a] < L.code[b]; });
  Level S; S.code.resize(K); S.shape.resize(K); S.cost.resize(K); S.pcode.resize(K); S.pmeta.resize(K);
  for (size_t i = 0; i < K; i++) { S.code[i] = L.code[id[i]]; S.shape[i] = L.shape[id[i]]; S.cost[i] = L.cost[id[i]]; S.pcode[i] = L.pcode[id[i]]; S.pmeta[i] = L.pmeta[id[i]]; }
  L = move(S);
}
long findCode(int m, u64 c) { auto& v = LV[m].code; auto it = lower_bound(v.begin(), v.end(), c); return (it != v.end() && *it == c) ? it - v.begin() : -1; }

string metaStr(const Meta& mt) {
  char b[256];
  if (mt.cost == 0) { snprintf(b, sizeof b, "E0: cell %d, leaf bracket %d-%d (length %d)", mt.x, min(mt.x, mt.y1), max(mt.x, mt.y1), mt.lenF); return b; }
  if (mt.deg == 1)
    snprintf(b, sizeof b, "%s: cell %d, leaf bracket %d-%d (len %d); old bracket %d-%d (len %d after stretch%s) re-hung as %d-%d (len %d)%s; freed d=%d",
      stepType(mt).c_str(), mt.x, min(mt.x, mt.y1), max(mt.x, mt.y1), mt.lenF, mt.ea, mt.eb, mt.lenE, mt.coll ? ", collision" : "", mt.ga, mt.gb, mt.lenG, mt.faithful ? "" : " [new leaf is not x]", mt.d);
  else
    snprintf(b, sizeof b, "%s: cell %d gets brackets to %d and %d; old bracket %d-%d (len %d after stretch%s) removed; freed d=%d",
      stepType(mt).c_str(), mt.x, mt.y1, mt.y2, mt.ea, mt.eb, mt.lenE, mt.coll ? ", collision" : "", mt.d);
  return b;
}
// is old bracket e (post-insertion feet ea,eb in P') a leaf bracket of P?
bool leafBracket(u64 P, int n, const Meta& mt) {
  int deg[MX + 2] = {0}; for (int k = 1; k < n; k++) { deg[gp(P, k)]++; deg[gp(P, k) + k]++; }
  auto back = [&](int v) { return v > mt.x ? v - 1 : v; };
  return deg[back(mt.ea)] == 1 || deg[back(mt.eb)] == 1;
}

void modeCost(int N) {
  forward(N, 1, true);
  for (int m = 2; m <= N; m++) sortLevel(m);
  buildShapes(N);
  for (int m = 12; m <= N; m++) {
    map<u64, int> best; for (size_t i = 0; i < LV[m].code.size(); i++) { auto it = best.find(LV[m].shape[i]); if (it == best.end() || it->second > LV[m].cost[i]) best[LV[m].shape[i]] = LV[m].cost[i]; }
    printf("\n===== m=%d: trees needing at least one E=1 step =====\n", m);
    for (auto& sh : SHP[m]) {
      int c = best.count(sh.h) ? best[sh.h] : -1;
      if (c == 0) continue;
      // all min-cost placements; type histogram along reconstructed chains
      map<string, int> hist; map<string, int> attr; long npl = 0; size_t ex = SIZE_MAX;
      for (size_t i = 0; i < LV[m].code.size(); i++) if (LV[m].shape[i] == sh.h && LV[m].cost[i] == c) {
        npl++; if (ex == SIZE_MAX) ex = i;
        int mm = m; size_t j = i;
        while (mm > 2) {
          const Meta& mt = LV[mm].pmeta[j];
          u64 P = LV[mm].pcode[j];
          if (mt.cost == 1) {
            hist[stepType(mt)]++;
            attr[string("at level ") + to_string(mm)]++;
            attr[leafBracket(P, mm - 1, mt) ? "re-hung is leaf bracket" : "re-hung is inner bracket"]++;
            attr[mt.x == 1 || mt.x == mm ? "cell at an end" : "cell inside"]++;
            if (mt.deg == 1) attr[mt.faithful ? "faithful (x is the new leaf)" : "unfaithful"]++;
            if (mt.coll) attr["collision"]++;
            if (mt.deg == 1) {
              bool over = mt.ea < mt.x && mt.x < mt.eb;
              attr[over ? "e passes over x (stretched)" : "e not over x"]++;
              bool et = mt.ea == mt.y1 || mt.eb == mt.y1, gt = mt.ga == mt.y1 || mt.gb == mt.y1;
              attr[string("e ") + (et ? "touches" : "misses") + " leaf's foot y, g " + (gt ? "touches" : "misses") + " y"]++;
              int dir = mt.ga - mt.ea; int towardx = (mt.x > mt.ea) == (dir > 0);
              if (stepType(mt) == "RS") attr[towardx ? "slide toward x" : "slide away from x"]++;
              attr["lenE vs d: " + string(mt.lenE > mt.d ? "longer" : (mt.lenE == mt.d ? "equal" : "shorter"))]++;
            }
          }
          j = findCode(mm - 1, P); mm--;
        }
      }
      printf("\n%s   min #E1 steps %d, %ld min-cost placements\n  types on their chains:", describe(sh.edges, m).c_str(), c, npl);
      for (auto& [k, v] : hist) printf(" %s:%d", k.c_str(), v);
      printf("\n  attributes:"); for (auto& [k, v] : attr) printf(" [%s]:%d", k.c_str(), v); printf("\n");
      if (getenv("SHOW")) {
        int mm = m; size_t j = ex; vector<string> steps;
        while (mm > 2) {
          const Meta& mt = LV[mm].pmeta[j]; u64 P = LV[mm].pcode[j];
          if (mt.cost == 1) {
            printf("  -- step %d -> %d: %s\n  before:\n%s  after:\n%s", mm - 1, mm, metaStr(mt).c_str(), draw(P, mm - 1).c_str(), draw(LV[mm].code[j], mm, mt.deg == 1 ? mt.lenG : 0).c_str());
          }
          j = findCode(mm - 1, P); mm--;
        }
      }
    }
    fflush(stdout);
  }
}

// ---------------- orders ----------------
// rule bits (removal direction: which leaf of the bigger tree may be removed)
const char* RULEN[] = {"FAR (peel leaf farthest from centre)", "NEAR (peel leaf nearest centre)", "KEEPDIAM (keep a longest path to the end)", "SHORTLEG (peel the shortest leg)", "LONGLEG (peel the longest leg)"};
const int NR = 5;
void modeOrders(int N) {
  forward(N, 1, true, true);
  for (int m = 2; m <= N; m++) sortLevel(m);
  buildShapes(N);
  // shape index of each placement
  vector<vector<int>> sid(N + 1);
  vector<vector<vector<int>>> byShape(N + 1);
  for (int m = 2; m <= N; m++) {
    sid[m].resize(LV[m].code.size()); byShape[m].assign(SHP[m].size(), {});
    for (size_t i = 0; i < LV[m].code.size(); i++) { sid[m][i] = SHI[m].at(LV[m].shape[i]); byShape[m][sid[m][i]].push_back(i); }
  }
  // transitions with cost, grouped by target shape: adj[m][i] = sorted (shapeQ, idxQ, cost)
  vector<vector<vector<array<int,3>>>> adj(N + 1);
  for (int n = 2; n < N; n++) {
    adj[n].resize(LV[n].code.size());
#pragma omp parallel for schedule(dynamic, 16)
    for (size_t i = 0; i < LV[n].code.size(); i++) {
      map<long, int> best;
      gen(LV[n].code[i], n, 1, LV[n].shape[i], [&](u64 Q, const Meta& mt) {
        long j = findCode(n + 1, Q); if (j < 0) { fprintf(stderr, "missing child\n"); exit(1); }
        auto it = best.find(j); if (it == best.end() || it->second > mt.cost) best[j] = mt.cost;
      });
      for (auto [j, c] : best) adj[n][i].push_back({sid[n + 1][j], (int)j, c});
      sort(adj[n][i].begin(), adj[n][i].end());
    }
  }
  // up-shapes and allowed rule masks for each (s at n, s' at n+1)
  vector<vector<vector<pair<int,int>>>> up(N + 1); // up[n][s] = (s', rulemask)
  for (int n = 2; n <= N; n++) up[n].assign(SHP[n].size(), {});
  for (int m = 3; m <= N; m++) for (size_t s2 = 0; s2 < SHP[m].size(); s2++) {
    auto& e = SHP[m][s2].edges;
    vector<vector<int>> g(m + 1); for (auto [a, b] : e) g[a].push_back(b), g[b].push_back(a);
    auto bfs = [&](int src) { vector<int> d(m + 1, -1); d[src] = 0; queue<int> q; q.push(src); while (!q.empty()) { int v = q.front(); q.pop(); for (int w : g[v]) if (d[w] < 0) d[w] = d[v] + 1, q.push(w); } return d; };
    // centre and diameter
    vector<int> ecc(m + 1); int diam = 0; for (int v = 1; v <= m; v++) { auto d = bfs(v); ecc[v] = *max_element(d.begin() + 1, d.end()); diam = max(diam, ecc[v]); }
    int rad = *min_element(ecc.begin() + 1, ecc.end());
    vector<int> dc(m + 1, 99); for (int c = 1; c <= m; c++) if (ecc[c] == rad) { auto d = bfs(c); for (int v = 1; v <= m; v++) dc[v] = min(dc[v], d[v]); }
    vector<int> leaves; for (int v = 1; v <= m; v++) if (g[v].size() == 1) leaves.push_back(v);
    bool isPath = leaves.size() == 2;
    auto legLen = [&](int l) { int prev = 0, cur = l, len = 0; while (g[cur].size() <= 2) { int nx = -1; for (int w : g[cur]) if (w != prev) nx = w; if (nx < 0) break; prev = cur; cur = nx; len++; if (len > m) break; } return len; };
    int mxd = 0, mnd = 99, mxl = 0, mnl = 99; vector<int> ll(m + 1), dd(m + 1);
    for (int l : leaves) { dd[l] = dc[l]; ll[l] = legLen(l); mxd = max(mxd, dd[l]); mnd = min(mnd, dd[l]); mxl = max(mxl, ll[l]); mnl = min(mnl, ll[l]); }
    map<int, int> mask; // s at m-1 -> mask
    for (int l : leaves) {
      int s = SHI[m - 1].at(hashEdges(m, e, l));
      int r = 0;
      if (dd[l] == mxd) r |= 1;
      if (dd[l] == mnd) r |= 2;
      { vector<pair<int,int>> e2; for (auto [a, b] : e) if (a != l && b != l) e2.push_back({a - (a > l), b - (b > l)});
        // diameter of T - l
        vector<vector<int>> h(m); for (auto [a, b] : e2) h[a].push_back(b), h[b].push_back(a);
        auto bf = [&](int src) { vector<int> d(m, -1); d[src] = 0; queue<int> q; q.push(src); int far = src; while (!q.empty()) { int v = q.front(); q.pop(); far = v; for (int w : h[v]) if (d[w] < 0) d[w] = d[v] + 1, q.push(w); } return make_pair(far, d[far]); };
        int dm = bf(bf(1).first).second;
        if (dm == diam || isPath) r |= 4; }
      if (isPath || ll[l] == mnl) r |= 8;
      if (isPath || ll[l] == mxl) r |= 16;
      mask[s] |= r;
    }
    for (auto [s, r] : mask) up[m - 1][s].push_back({(int)s2, r});
  }
  // total path counts per rule (and unrestricted, bit 5)
  const int ALL = 1 << NR;
  vector<vector<array<double, NR + 1>>> tot(N + 1);
  for (int n = 2; n <= N; n++) tot[n].assign(SHP[n].size(), {});
  for (int r = 0; r <= NR; r++) tot[2][0][r] = 1;
  for (int n = 2; n < N; n++) for (size_t s = 0; s < SHP[n].size(); s++) for (auto [s2, mk] : up[n][s])
    for (int r = 0; r <= NR; r++) if (r == NR || (mk >> r & 1)) tot[n + 1][s2][r] += tot[n][s][r];
  // adversary game: adversary names the next leaf (any up-shape), we must answer with an E<=cmax step.
  for (int rr = -1; rr < NR; rr++)
  for (int cmax = 1; cmax >= 0; cmax--) {
    if (getenv("GAMERULE") && atoi(getenv("GAMERULE")) != rr) continue;
    if (getenv("GAMEONLY") && cmax == 0) continue;
    vector<vector<char>> win(N + 1);
    win[N].assign(LV[N].code.size(), 1);
    for (int n = N - 1; n >= 2; n--) {
      win[n].assign(LV[n].code.size(), 0);
      for (size_t i = 0; i < LV[n].code.size(); i++) {
        bool all = true;
        for (auto [s2, mk] : up[n][sid[n][i]]) {
          if (rr >= 0 && !(mk >> rr & 1)) continue;
          bool any = false;
          auto& A = adj[n][i];
          auto it = lower_bound(A.begin(), A.end(), array<int,3>{s2, -1, -1});
          for (; it != A.end() && (*it)[0] == s2; ++it) if ((*it)[2] <= cmax && win[n + 1][(*it)[1]]) { any = true; break; }
          if (!any) { all = false; break; }
        }
        win[n][i] = all;
      }
    }
    printf("\n===== adversary game to horizon %d, E <= %d, adversary %s: K2 %s =====\n", N, cmax, rr < 0 ? "free" : RULEN[rr], win[2][0] ? "WINS" : "loses");
    for (int n = 2; n <= N; n++) {
      long w = 0; set<int> ws; for (size_t i = 0; i < LV[n].code.size(); i++) if (win[n][i]) { w++; ws.insert(sid[n][i]); }
      printf("  n=%d winning placements %ld / %zu reachable; trees with a winning placement %zu / %zu\n", n, w, LV[n].code.size(), ws.size(), SHP[n].size());
    }
    if (getenv("WINDUMP")) { // dump winning placements per level for later study
      string fn = string("win_") + to_string(N) + "_" + to_string(cmax) + ".txt"; FILE* f = fopen(fn.c_str(), "w");
      for (int n = 2; n <= N; n++) for (size_t i = 0; i < LV[n].code.size(); i++) fprintf(f, "%d %d %llu %d\n", n, sid[n][i], (unsigned long long)LV[n].code[i], (int)win[n][i]);
      fclose(f);
    }
  }
  if (getenv("GAMEONLY")) return;
  for (int cmax = 1; cmax >= 0; cmax--) {
    vector<vector<array<double, NR + 1>>> ok(N + 1);
    for (int n = 2; n <= N; n++) ok[n].assign(SHP[n].size(), {});
    vector<int> stamp(1 << 24, -1); int stampv = 0;  // generous
    function<void(int, int, const vector<int>&, int)> dfs = [&](int n, int s, const vector<int>& R, int msk) {
      for (int r = 0; r < NR; r++) if (msk >> r & 1) ok[n][s][r] += 1;
      ok[n][s][NR] += 1;
      if (n == N) return;
      for (auto [s2, mk] : up[n][s]) {
        vector<int> R2; int sv = ++stampv;
        for (int i : R) {
          auto& A = adj[n][i];
          auto it = lower_bound(A.begin(), A.end(), array<int,3>{s2, -1, -1});
          for (; it != A.end() && (*it)[0] == s2; ++it) if ((*it)[2] <= cmax && stamp[(*it)[1]] != sv) { stamp[(*it)[1]] = sv; R2.push_back((*it)[1]); }
        }
        if (R2.empty()) continue;
        dfs(n + 1, s2, R2, msk & mk);
      }
    };
    dfs(2, 0, {0}, ALL - 1);
    if (getenv("FAILTREE") && cmax == 1) {
      // print the shape orders of the named tree (index at level N, by description substring) that fail
      string want = getenv("FAILTREE"); int target = -1;
      for (size_t s = 0; s < SHP[N].size(); s++) if (describe(SHP[N][s].edges, N) == want) target = s;
      // ancestors
      vector<vector<char>> anc(N + 1); for (int n = 2; n <= N; n++) anc[n].assign(SHP[n].size(), 0);
      if (target >= 0) anc[N][target] = 1;
      for (int n = N - 1; n >= 2; n--) for (size_t s = 0; s < SHP[n].size(); s++) for (auto [s2, mk] : up[n][s]) if (anc[n + 1][s2]) anc[n][s] = 1;
      vector<int> path;
      function<void(int, int, const vector<int>&)> walk = [&](int n, int s, const vector<int>& R) {
        path.push_back(s);
        if (R.empty()) {
          printf("  FAILS (no chain from level %d on):", n);
          for (size_t a = 0; a < path.size(); a++) printf(" %s%s", describe(SHP[a + 2][path[a]].edges, a + 2).c_str(), a + 1 < path.size() ? " ->" : "");
          printf("\n"); path.pop_back(); return;
        }
        if (n == N) { path.pop_back(); return; }
        for (auto [s2, mk] : up[n][s]) if (anc[n + 1][s2]) {
          vector<int> R2; int sv = ++stampv;
          for (int i : R) { auto& A = adj[n][i]; auto it = lower_bound(A.begin(), A.end(), array<int,3>{s2, -1, -1});
            for (; it != A.end() && (*it)[0] == s2; ++it) if ((*it)[2] <= cmax && stamp[(*it)[1]] != sv) { stamp[(*it)[1]] = sv; R2.push_back((*it)[1]); } }
          walk(n + 1, s2, R2);
        }
        path.pop_back();
      };
      printf("failing orders of %s (target found: %d)\n", want.c_str(), target >= 0);
      walk(2, 0, {0});
    }
    printf("\n===== shape orders, E <= %d per step =====\n", cmax);
    for (int n = 4; n <= N; n++) {
      long allOk = 0, someOk = 0, none = 0; double sumFrac = 0;
      long ruleSome[NR] = {0}, ruleAll[NR] = {0};
      for (size_t s = 0; s < SHP[n].size(); s++) {
        double t = tot[n][s][NR], o = ok[n][s][NR];
        if (o == t) allOk++; else if (o > 0) someOk++; else none++;
        sumFrac += o / t;
        for (int r = 0; r < NR; r++) { if (ok[n][s][r] > 0) ruleSome[r]++; if (ok[n][s][r] == tot[n][s][r]) ruleAll[r]++; }
      }
      printf("n=%d trees %zu: every order works %ld, some but not all %ld, none %ld; mean fraction of working orders %.4f\n", n, SHP[n].size(), allOk, someOk, none, sumFrac / SHP[n].size());
      for (int r = 0; r < NR; r++) printf("     rule %-45s works for some tie-break: %4ld trees, for every tie-break: %4ld trees\n", RULEN[r], ruleSome[r], ruleAll[r]);
    }
    // worst trees at N
    vector<pair<double, int>> fr; for (size_t s = 0; s < SHP[N].size(); s++) fr.push_back({ok[N][s][NR] / tot[N][s][NR], (int)s});
    sort(fr.begin(), fr.end());
    printf("lowest fractions at n=%d:\n", N);
    for (int a = 0; a < 15 && a < (int)fr.size(); a++) { int s = fr[a].second; printf("   %.4f  (%g of %g orders)  %s\n", fr[a].first, ok[N][s][NR], tot[N][s][NR], describe(SHP[N][s].edges, N).c_str()); }
    if (getenv("LISTRULE")) { int r = atoi(getenv("LISTRULE")); for (int n = 5; n <= N; n++) for (size_t s = 0; s < SHP[n].size(); s++) if (ok[n][s][r] < tot[n][s][r]) printf("   rule %d n=%d fails some tie-break (%g/%g): %s\n", r, n, ok[n][s][r], tot[n][s][r], describe(SHP[n][s].edges, n).c_str()); }
    fflush(stdout);
  }
}

// ---------------- dead placements ----------------
// receptors(P): old vertices that receive the new leaf in some E=0 step.  Dead: receptors only at labels 1 and n.
void modeDead(int N) {
  for (int n = 4; n <= N; n++) {
    SEED = n; forward(n, 0, true, true);  // enumerates all placements at n into LV[n]
    auto& L = LV[n];
    // E0-reachable set at n (from K2)
    SEED = 0; vector<Level> keep = LV; forward(n, 0, true, true); vector<u64> r0 = LV[n].code; sort(r0.begin(), r0.end()); LV = keep;
    long dead = 0, deadR = 0, tot = L.code.size(), totR = 0; map<int, long> nrec, nrecR;
    for (size_t i = 0; i < L.code.size(); i++) {
      u64 P = L.code[i]; set<int> rec;
      gen(P, n, 0, 0, [&](u64 Q, const Meta& mt) { int y = mt.y1; int old = y > mt.x ? y - 1 : y; rec.insert(old); });
      bool d = true; for (int v : rec) if (v != 1 && v != n) d = false;
      bool inR = binary_search(r0.begin(), r0.end(), P);
      dead += d; nrec[rec.size()]++;
      if (inR) { totR++; deadR += d; nrecR[rec.size()]++; }
    }
    printf("n=%d: placements %ld, dead (E0 leaf only at labels 1, n) %ld (%.1f%%); E0-reachable %ld, of them dead %ld\n", n, tot, dead, 100.0 * dead / tot, totR, deadR);
    printf("   #receptor vertices, all placements:"); for (auto [k, v] : nrec) printf(" %d:%ld", k, v);
    printf("\n   #receptor vertices, E0-reachable:"); for (auto [k, v] : nrecR) printf(" %d:%ld", k, v); printf("\n");
    fflush(stdout);
  }
}

int main(int argc, char** argv) {
  string mode = argv[1];
  int N = atoi(argv[2]);
  if (N > 16) { fprintf(stderr, "N <= 16 (4-bit positions)\n"); return 1; }
  if (mode == "shapes") {
    buildShapes(N);
    for (int n = 1; n <= N; n++) printf("n=%d shapes %zu (expected %ld)\n", n, SHP[n].size(), TREECOUNT[n]);
    return 0;
  }
  if (mode == "chain") {
    int c = atoi(argv[3]);
    if (argc > 4) { useMenu = true; string s = argv[4]; stringstream ss(s); string t; while (getline(ss, t, ',')) MENU.insert(t); }
    if (getenv("SEED")) SEED = atoi(getenv("SEED"));
    printf("chain E <= %d%s%s\n", c, useMenu ? " menu " : "", useMenu ? argv[4] : "");
    bool listMissed = getenv("MISSED") != nullptr;
    if (listMissed) buildShapes(min(N, 17));
    forward(N, c, false);
    return 0;
  }
  if (mode == "cost") { if (argc > 3) { useMenu = true; string s = argv[3]; stringstream ss(s); string t; while (getline(ss, t, ',')) MENU.insert(t); } modeCost(N); return 0; }
  if (mode == "dead") { modeDead(N); return 0; }
  if (mode == "orders") { modeOrders(N); return 0; }
  fprintf(stderr, "unknown mode\n");
}
