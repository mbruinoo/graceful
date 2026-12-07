// onestep.cpp -- building a tree one leaf (or one subdivision) at a time in bracket notation.
//
// A placement on m labels: pos[k] (k=1..m-1), bracket k joins pos[k] and pos[k]+k.
// All tree placements for m = 2..N are enumerated (DSU with rollback), shapes are
// identified by AHU canonical strings.
//
// Two distances from a placement P (n labels) to a placement Q (n+1 labels):
//   R ("rail"): new cell at one end of the rail (shift s in {0,1}); R = number of
//       lengths k <= n-1 with Q_k != P_k + s, minimised over s.  The new top bracket
//       {1,n+1} is forced and not counted.  R = 0 is "pure extension".
//   E ("feet"): new cell inserted anywhere (x = 1..n+1), old labels >= x move up one,
//       brackets over x stretch; E = number of P-brackets (as label pairs, after the
//       insertion) that are not brackets of Q, minimised over x.  E = 0 is a clean
//       gap insertion (README Lemma 8, here for all graceful labellings).
//
// Modes:
//   onestep enum N             counts (check against README §4)
//   onestep rot N              exp 1: vertices that never carry an end label
//   onestep dist n [sub]       exp 2 (leaf) / exp 4 (sub = subdivision) brute force, P on n labels
//   onestep chain N c D        exp 3: which trees are reachable from K2 by steps of distance <= c (D = R|E)
#include <bits/stdc++.h>
using namespace std;
typedef unsigned __int128 u128;
typedef unsigned long long u64;

const int MAXM = 14;
struct Pl { uint8_t p[MAXM]; };

int M; // current enumeration size
bool PURE = false; // subdivision: skip targets that are also T + a leaf
vector<Pl> PL[MAXM + 1];
vector<int> SH[MAXM + 1];
vector<string> SHC[MAXM + 1];
unordered_map<string, int> SHID[MAXM + 1];

// ---------- DSU enumeration ----------
int par[MAXM + 2], sz[MAXM + 2];
vector<pair<int, int>> hist;
int fnd(int x) { while (par[x] != x) x = par[x]; return x; }
Pl cur;
void rec(int m, int k) {
  if (k == 0) { PL[m].push_back(cur); return; }
  for (int p = 1; p + k <= m; p++) {
    int a = fnd(p), b = fnd(p + k);
    if (a == b) continue;
    if (sz[a] < sz[b]) swap(a, b);
    par[b] = a; sz[a] += sz[b];
    cur.p[k] = p;
    rec(m, k - 1);
    par[b] = b; sz[a] -= sz[b];
  }
}
void enumerate(int m) {
  for (int i = 1; i <= m; i++) par[i] = i, sz[i] = 1;
  memset(&cur, 0, sizeof cur);
  rec(m, m - 1);
}

// ---------- canonical forms ----------
struct Tr { int n; vector<int> adj[MAXM + 2]; };
string rooted(const Tr& t, int v, int from) {
  vector<string> ch;
  for (int w : t.adj[v]) if (w != from) ch.push_back(rooted(t, w, v));
  sort(ch.begin(), ch.end());
  string s = "(";
  for (auto& c : ch) s += c;
  return s + ")";
}
// vertices labelled 1..n
string freecanon(const Tr& t) {
  int n = t.n;
  if (n == 1) return "()";
  vector<int> deg(n + 1); vector<int> leaves; int rem = n;
  for (int i = 1; i <= n; i++) { deg[i] = t.adj[i].size(); if (deg[i] <= 1) leaves.push_back(i); }
  vector<bool> gone(n + 1);
  while (rem > 2) {
    vector<int> nl;
    for (int l : leaves) { gone[l] = 1; rem--; for (int w : t.adj[l]) if (!gone[w]) { if (--deg[w] == 1) nl.push_back(w); } }
    leaves = nl;
  }
  string best;
  for (int i = 1; i <= n; i++) if (!gone[i]) { string s = rooted(t, i, 0); if (best.empty() || s < best) best = s; }
  return best;
}
Tr treeOf(const Pl& P, int m) {
  Tr t; t.n = m;
  for (int k = 1; k < m; k++) { int a = P.p[k], b = a + k; t.adj[a].push_back(b); t.adj[b].push_back(a); }
  return t;
}
int shapeId(int m, const string& c) {
  auto it = SHID[m].find(c);
  if (it == SHID[m].end()) { fprintf(stderr, "unknown shape at m=%d\n", m); exit(1); }
  return it->second;
}
void build(int N) {
  for (int m = 2; m <= N; m++) {
    enumerate(m);
    SH[m].resize(PL[m].size());
    for (size_t i = 0; i < PL[m].size(); i++) {
      string c = freecanon(treeOf(PL[m][i], m));
      auto it = SHID[m].find(c);
      int id;
      if (it == SHID[m].end()) { id = SHC[m].size(); SHID[m][c] = id; SHC[m].push_back(c); }
      else id = it->second;
      SH[m][i] = id;
    }
    fprintf(stderr, "m=%d placements=%zu shapes=%zu\n", m, PL[m].size(), SHC[m].size());
  }
}
// shape (at m+1) of tree + leaf at vertex u
int upShape(const Tr& t, int u) {
  Tr t2 = t; t2.n = t.n + 1; t2.adj[u].push_back(t.n + 1); t2.adj[t.n + 1].push_back(u);
  return shapeId(t.n + 1, freecanon(t2));
}
// shape (at m+1) of tree with edge (a,b) subdivided
int subShape(const Tr& t, int a, int b) {
  Tr t2 = t; t2.n = t.n + 1; int x = t.n + 1;
  for (auto& w : t2.adj[a]) if (w == b) w = x;
  for (auto& w : t2.adj[b]) if (w == a) w = x;
  t2.adj[x] = {a, b};
  return shapeId(t.n + 1, freecanon(t2));
}
// distinct shapes at m-1 of Q minus a leaf
vector<int> downShapes(const Pl& Q, int m) {
  Tr t = treeOf(Q, m); vector<int> r;
  for (int u = 1; u <= m; u++) if (t.adj[u].size() == 1) {
    Tr t2; t2.n = m - 1;
    auto mp = [&](int x) { return x > u ? x - 1 : x; };
    for (int a = 1; a <= m; a++) if (a != u) for (int b : t.adj[a]) if (b != u && a < b) { t2.adj[mp(a)].push_back(mp(b)); t2.adj[mp(b)].push_back(mp(a)); }
    r.push_back(shapeId(m - 1, freecanon(t2)));
  }
  sort(r.begin(), r.end()); r.erase(unique(r.begin(), r.end()), r.end());
  return r;
}

// ---------- edge masks ----------
inline int pidx(int a, int b) { if (a > b) swap(a, b); return (b - 1) * (b - 2) / 2 + (a - 1); } // a<b, labels>=1
u128 emask(const Pl& P, int m) { u128 r = 0; for (int k = 1; k < m; k++) r |= (u128)1 << pidx(P.p[k], P.p[k] + k); return r; }
// P on n labels, insert cell x (1..n+1): labels >= x go up by one
u128 emaskIns(const Pl& P, int n, int x) {
  u128 r = 0;
  for (int k = 1; k < n; k++) { int a = P.p[k], b = a + k; if (a >= x) a++; if (b >= x) b++; r |= (u128)1 << pidx(a, b); }
  return r;
}
inline int pc(u128 v) { return __builtin_popcountll((u64)v) + __builtin_popcountll((u64)(v >> 64)); }

string draw(const Pl& P, int m) {
  // one row per bracket, longest on top
  string s;
  for (int k = m - 1; k >= 1; k--) {
    string row(3 * m, ' ');
    int a = P.p[k], b = a + k;
    for (int i = 1; i <= m; i++) row[3 * i - 2] = '.';
    row[3 * a - 2] = '|'; row[3 * b - 2] = '|';
    for (int i = 3 * a - 1; i < 3 * b - 2; i++) row[i] = '_';
    char buf[16]; snprintf(buf, sizeof buf, "%3d ", k);
    s += buf + row + "\n";
  }
  string lab = "    ";
  for (int i = 1; i <= m; i++) { char b[8]; snprintf(b, sizeof b, "%-3d", i); lab += b; }
  return s + lab + "\n";
}
string posStr(const Pl& P, int m) { string s = "["; for (int k = 1; k < m; k++) { s += to_string(P.p[k]); if (k < m - 1) s += ","; } return s + "]"; }
string edgesStr(const Pl& P, int m) { string s; for (int k = m - 1; k >= 1; k--) { s += to_string(P.p[k]) + "-" + to_string(P.p[k] + k) + " "; } return s; }

// ---------- exp 1 ----------
void modeRot(int N) {
  for (int m = 3; m <= N; m++) {
    // orbit key per (shape, rooted canon); mark reached when vertex sits at label 1 or m
    unordered_map<string, int> orb; vector<int> orbShape; vector<int> orbSize; vector<char> hit; vector<int> orbExample;
    vector<char> shapeDone(SHC[m].size());
    for (size_t i = 0; i < PL[m].size(); i++) {
      int s = SH[m][i];
      Tr t = treeOf(PL[m][i], m);
      vector<string> rc(m + 1);
      for (int u = 1; u <= m; u++) rc[u] = rooted(t, u, 0);
      if (!shapeDone[s]) {
        shapeDone[s] = 1;
        map<string, int> cnt; for (int u = 1; u <= m; u++) cnt[rc[u]]++;
        for (auto& [k, c] : cnt) { string key = to_string(s) + "|" + k; orb[key] = orbShape.size(); orbShape.push_back(s); orbSize.push_back(c); hit.push_back(0); orbExample.push_back(i); }
      }
      for (int u : {1, m}) hit[orb[to_string(s) + "|" + rc[u]]] = 1;
    }
    long verts = 0, bad = 0, badOrb = 0;
    for (size_t o = 0; o < hit.size(); o++) { verts += orbSize[o]; if (!hit[o]) { bad += orbSize[o]; badOrb++; } }
    printf("m=%d shapes=%zu vertices=%ld orbits=%zu  never-at-an-end: vertices=%ld orbits=%ld\n", m, SHC[m].size(), verts, hit.size(), bad, badOrb);
    for (auto& [key, o] : orb) if (!hit[o]) {
      const Pl& P = PL[m][orbExample[o]];
      Tr t = treeOf(P, m);
      string want = key.substr(key.find('|') + 1);
      string vs; for (int u = 1; u <= m; u++) if (rooted(t, u, 0) == want) vs += to_string(u) + " ";
      printf("  shape %d edges(in a labelling) %s  bad vertices (labels in that labelling): %s\n", orbShape[o], edgesStr(P, m).c_str(), vs.c_str());
      if (m <= 9) printf("%s", draw(P, m).c_str());
    }
    fflush(stdout);
  }
}

// ---------- exp 2 / 4 ----------
// for each P on n labels and each target shape (leaf at u / subdivide edge), min R and min E over Q of target shape
void modeDist(int n, bool sub) {
  int m = n + 1;
  vector<vector<int>> byShape(SHC[m].size());
  for (size_t j = 0; j < PL[m].size(); j++) byShape[SH[m][j]].push_back(j);
  vector<u128> qm(PL[m].size());
  for (size_t j = 0; j < PL[m].size(); j++) qm[j] = emask(PL[m][j], m);
  size_t NP = PL[n].size();
  // per (P,u or edge): store R,E
  int items = sub ? n - 1 : n;
  vector<array<int8_t, 16>> Rv(NP), Ev(NP);
  vector<array<int, 16>> tgt(NP);
  vector<array<int, 16>> Rarg(NP), Earg(NP); vector<array<int8_t,16>> Rs(NP), Ex(NP);
#pragma omp parallel for schedule(dynamic, 64)
  for (size_t i = 0; i < NP; i++) {
    const Pl& P = PL[n][i];
    Tr t = treeOf(P, n);
    map<int, pair<int, int>> memo; // target -> (R,E)
    map<int, array<int,4>> arg;
    u128 ins[MAXM + 2];
    for (int x = 1; x <= n + 1; x++) ins[x] = emaskIns(P, n, x);
    set<int> upset; if (sub && PURE) for (int u = 1; u <= n; u++) upset.insert(upShape(t, u));
    for (int it = 0; it < items; it++) {
      int T = sub ? subShape(t, P.p[it + 1], P.p[it + 1] + it + 1) : upShape(t, it + 1);
      tgt[i][it] = T;
      if (upset.count(T)) { Rv[i][it] = Ev[i][it] = -1; Rarg[i][it] = Earg[i][it] = 0; continue; }
      if (!memo.count(T)) {
        int bR = 99, bE = 99, aR = -1, aE = -1, sR = 0, xE = 0;
        for (int j : byShape[T]) {
          const Pl& Q = PL[m][j];
          for (int s = 0; s <= 1; s++) {
            int c = 0;
            for (int k = 1; k < n && c < bR; k++) c += (Q.p[k] != P.p[k] + s);
            if (c < bR) { bR = c; aR = j; sR = s; }
          }
          for (int x = 1; x <= n + 1; x++) {
            int c = pc(ins[x] & ~qm[j]);
            if (c < bE) { bE = c; aE = j; xE = x; }
          }
        }
        memo[T] = {bR, bE}; arg[T] = {aR, sR, aE, xE};
      }
      Rv[i][it] = memo[T].first; Ev[i][it] = memo[T].second;
      Rarg[i][it] = arg[T][0]; Rs[i][it] = arg[T][1]; Earg[i][it] = arg[T][2]; Ex[i][it] = arg[T][3];
    }
  }
  const char* what = sub ? "subdivided edge" : "leaf vertex";
  for (int D = 0; D < 2; D++) {
    auto& V = D ? Ev : Rv;
    const char* nm = D ? "E" : "R";
    map<int, long> h, hmaxP, hminInt, hMaxMinT;
    // per (shape, target): min over P
    map<pair<int, int>, int> minOverP;
    for (size_t i = 0; i < NP; i++) {
      int mx = 0, mnInt = 99;
      for (int it = 0; it < items; it++) {
        int v = V[i][it]; if (v < 0) continue; h[v]++; mx = max(mx, v);
        bool atEnd = !sub && (it + 1 == 1 || it + 1 == n);
        if (!atEnd) mnInt = min(mnInt, v);
        auto key = make_pair(SH[n][i], tgt[i][it]);
        auto f = minOverP.find(key);
        if (f == minOverP.end() || v < f->second) minOverP[key] = v;
      }
      hmaxP[mx]++; hminInt[mnInt]++;
    }
    for (auto& [k, v] : minOverP) hMaxMinT[v]++;
    printf("n=%d -> %d, %s, distance %s\n", n, m, what, nm);
    printf("  over all (placement, %s) pairs: ", what); for (auto& [k, v] : h) printf(" %d:%ld", k, v); printf("\n");
    printf("  per placement, worst %s: ", what); for (auto& [k, v] : hmaxP) printf(" %d:%ld", k, v); printf("\n");
    if (!sub) { printf("  per placement, cheapest non-end vertex: "); for (auto& [k, v] : hminInt) printf(" %d:%ld", k, v); printf("\n"); }
    printf("  per (tree, target), best placement of the tree: "); for (auto& [k, v] : hMaxMinT) printf(" %d:%ld", k, v); printf("\n");
    // worst (tree,target) examples
    int worst = 0; for (auto& [k, v] : minOverP) worst = max(worst, v);
    if (worst > 0) {
      int shown = 0;
      for (auto& [k, v] : minOverP) if (v == worst && shown < 6) {
        // find a placement of this shape
        for (size_t i = 0; i < NP; i++) if (SH[n][i] == k.first) {
          for (int it = 0; it < items; it++) if (tgt[i][it] == k.second) {
            printf("   worst-for-every-labelling example: tree edges %s, %s %d (labels in this labelling)\n", edgesStr(PL[n][i], n).c_str(), what, sub ? 0 : it + 1);
            if (sub) printf("     edge %d-%d\n", PL[n][i].p[it + 1], PL[n][i].p[it + 1] + it + 1);
            break;
          }
          break;
        }
        shown++;
      }
    }
    fflush(stdout);
  }
  // ---- patterns for R=1 and R=2 repairs, and E=1
  map<string, long> pat[3];
  map<string, pair<size_t, int>> patEx[3];
  for (size_t i = 0; i < NP; i++) for (int it = 0; it < items; it++) {
    int r = Rv[i][it];
    if (r == 1 || r == 2) {
      const Pl& P = PL[n][i]; const Pl& Q = PL[m][Rarg[i][it]]; int s = Rs[i][it];
      vector<string> parts; vector<int> moved;
      for (int k = 1; k < n; k++) if (Q.p[k] != P.p[k] + s) moved.push_back(k);
      for (int k : moved) {
        int d = Q.p[k] - (P.p[k] + s);
        string kind = abs(d) == 1 ? "slide" : (abs(d) == k ? "flip" : "jump");
        parts.push_back(kind + (k == 1 ? "(len1)" : ""));
      }
      string sig = (s ? string("cell-left ") : string("cell-right "));
      // reflection of a block? new = c - old - k for common c
      if (moved.size() == 2) {
        int c1 = Q.p[moved[0]] + P.p[moved[0]] + s + moved[0], c2 = Q.p[moved[1]] + P.p[moved[1]] + s + moved[1];
        if (c1 == c2) sig += "[mirror pair] ";
        // share a foot before/after?
        set<int> oldF = {P.p[moved[0]] + s, P.p[moved[0]] + s + moved[0], P.p[moved[1]] + s, P.p[moved[1]] + s + moved[1]};
        if (oldF.size() < 4) sig += "[old share foot] ";
      }
      sort(parts.begin(), parts.end());
      for (auto& x : parts) sig += x + " ";
      pat[r][sig]++;
      if (!patEx[r].count(sig)) patEx[r][sig] = {i, it};
    }
    if (Ev[i][it] == 1) {
      const Pl& P = PL[n][i]; const Pl& Q = PL[m][Earg[i][it]]; int x = Ex[i][it];
      string sig = (x == 1 || x == n + 1) ? "cell at end " : "cell inside ";
      // how many lengths changed among kept brackets: brackets over x
      int over = 0; for (int k = 1; k < n; k++) if (P.p[k] < x && P.p[k] + k >= x) over++;
      sig += "(" + to_string(over) + " brackets stretched)";
      pat[0][sig]++;
    }
  }
  printf("Repair patterns (one optimal Q per pair):\n");
  for (int r : {1, 2}) {
    vector<pair<long, string>> v; for (auto& [k, c] : pat[r]) v.push_back({c, k});
    sort(v.rbegin(), v.rend());
    printf(" R=%d:\n", r);
    for (size_t a = 0; a < v.size() && a < 8; a++) printf("   %8ld  %s\n", v[a].first, v[a].second.c_str());
  }
  { vector<pair<long, string>> v; for (auto& [k, c] : pat[0]) v.push_back({c, k}); sort(v.rbegin(), v.rend());
    long tot = 0; for (auto& a : v) tot += a.first; printf(" E=1 (%ld):\n", tot);
    for (size_t a = 0; a < v.size() && a < 6; a++) printf("   %8ld  %s\n", v[a].first, v[a].second.c_str()); }
  if (getenv("EXAMPLES")) {
    int r = atoi(getenv("EXAMPLES"));
    vector<pair<long, string>> v; for (auto& [k, c] : pat[r]) v.push_back({c, k}); sort(v.rbegin(), v.rend());
    for (size_t a = 0; a < v.size() && a < 4; a++) {
      auto [i, it] = patEx[r][v[a].second];
      printf("\n=== example of [%s]: leaf at label %d\nOLD (P)\n%s", v[a].second.c_str(), it + 1, draw(PL[n][i], n).c_str());
      printf("NEW (Q), shift s=%d\n%s", (int)Rs[i][it], draw(PL[m][Rarg[i][it]], m).c_str());
    }
  }
  if (getenv("EXAMPLESE")) {
    // first few (P, leaf) pairs with R >= 2 but E == 1, cell inside
    int shown = 0;
    for (size_t i = 0; i < NP && shown < 3; i++) for (int it = 0; it < items && shown < 3; it++)
      if (Rv[i][it] >= 2 && Ev[i][it] == 1 && Ex[i][it] > 1 && Ex[i][it] < n + 1 && (i % 7 == 3)) {
        shown++;
        printf("\n=== E=1 example: leaf at label %d, new cell inserted at %d (R=%d)\nOLD\n%sNEW\n%s", it + 1, (int)Ex[i][it], (int)Rv[i][it], draw(PL[n][i], n).c_str(), draw(PL[m][Earg[i][it]], m).c_str());
      }
  }
  if (getenv("WORSTE")) {
    int mx = 0; size_t bi = 0; int bit = 0;
    for (size_t i = 0; i < NP; i++) for (int it = 0; it < items; it++) if (Ev[i][it] > mx) { mx = Ev[i][it]; bi = i; bit = it; }
    printf("\nA placement with worst-leaf E=%d (leaf at label %d, R=%d):\n%s", mx, bit + 1, (int)Rv[bi][bit], draw(PL[n][bi], n).c_str());
    for (int it = 0; it < items; it++) printf(" %d:R%d/E%d", it + 1, Rv[bi][it], Ev[bi][it]); printf("\n");
    printf("best Q (cell at %d):\n%s", (int)Ex[bi][bit], draw(PL[m][Earg[bi][bit]], m).c_str());
  }
  if (getenv("WORSTP")) {
    // print a placement with the largest worst-leaf R
    int mx = 0; size_t bi = 0;
    for (size_t i = 0; i < NP; i++) { int w = 0; for (int it = 0; it < items; it++) w = max(w, (int)Rv[i][it]); if (w > mx) { mx = w; bi = i; } }
    printf("\nA placement with worst-leaf R=%d:\n%s", mx, draw(PL[n][bi], n).c_str());
    for (int it = 0; it < items; it++) printf("  item %d: R=%d E=%d\n", it + 1, Rv[bi][it], Ev[bi][it]);
    int it0 = 0; for (int it = 0; it < items; it++) if (Rv[bi][it] == mx) it0 = it;
    printf("best Q for item %d (s=%d):\n%s", it0 + 1, (int)Rs[bi][it0], draw(PL[m][Rarg[bi][it0]], m).c_str());
  }
}

// ---------- exp 3 ----------
// R keys: positions k=1..n-1 packed 4 bits each, wildcard 0; then *1024 + shape
// E keys: edge mask on n labels (<= 55 bits for n<=11) ; then *... we use pair<u64,int>
void modeChain(int N, int c, char D) {
  vector<vector<char>> reach(N + 1);
  reach[2].assign(PL[2].size(), 1);
  printf("chain: distance %c <= %d\n", D, c);
  for (int m = 3; m <= N; m++) {
    int n = m - 1;
    vector<pair<u64, int>> keys; // (key, shape)
    for (size_t i = 0; i < PL[n].size(); i++) if (reach[n][i]) {
      const Pl& P = PL[n][i]; int s = SH[n][i];
      if (D == 'R') {
        int L = n - 1, cc = min(c, L);
        // subsets of {1..L} of size cc
        vector<int> J(cc); for (int a = 0; a < cc; a++) J[a] = a + 1;
        while (true) {
          u64 key = 0; int ji = 0;
          for (int k = 1; k <= L; k++) { int v = P.p[k]; if (ji < cc && J[ji] == k) { v = 0; ji++; } key |= (u64)v << (4 * (k - 1)); }
          keys.push_back({key, s});
          int a = cc - 1; while (a >= 0 && J[a] == L - cc + a + 1) a--;
          if (a < 0) break; J[a]++; for (int b = a + 1; b < cc; b++) J[b] = J[b - 1] + 1;
        }
      } else {
        vector<int> e; for (int k = 1; k < n; k++) e.push_back(pidx(P.p[k], P.p[k] + k));
        int L = e.size(), cc = min(c, L);
        u64 full = 0; for (int x : e) full |= 1ULL << x;
        vector<int> J(cc); for (int a = 0; a < cc; a++) J[a] = a;
        while (true) {
          u64 key = full; for (int a = 0; a < cc; a++) key &= ~(1ULL << e[J[a]]);
          keys.push_back({key, s});
          int a = cc - 1; while (a >= 0 && J[a] == L - cc + a) a--;
          if (a < 0) break; J[a]++; for (int b = a + 1; b < cc; b++) J[b] = J[b - 1] + 1;
        }
      }
    }
    sort(keys.begin(), keys.end()); keys.erase(unique(keys.begin(), keys.end()), keys.end());
    auto has = [&](u64 key, const vector<int>& dn) {
      auto it = lower_bound(keys.begin(), keys.end(), make_pair(key, -1));
      for (; it != keys.end() && it->first == key; ++it) if (binary_search(dn.begin(), dn.end(), it->second)) return true;
      return false;
    };
    reach[m].assign(PL[m].size(), 0);
#pragma omp parallel for schedule(dynamic, 256)
    for (size_t j = 0; j < PL[m].size(); j++) {
      const Pl& Q = PL[m][j];
      vector<int> dn = downShapes(Q, m);
      bool ok = false;
      if (D == 'R') {
        int L = n - 1, cc = min(c, L);
        for (int s = 0; s <= 1 && !ok; s++) {
          int v[MAXM]; for (int k = 1; k <= L; k++) v[k] = Q.p[k] - s;
          vector<int> J(cc); for (int a = 0; a < cc; a++) J[a] = a + 1;
          while (!ok) {
            u64 key = 0; int ji = 0; bool valid = true;
            for (int k = 1; k <= L; k++) { int x = v[k]; if (ji < cc && J[ji] == k) { x = 0; ji++; } else if (x < 1 || x + k > n) valid = false; key |= (u64)x << (4 * (k - 1)); }
            if (valid && has(key, dn)) ok = true;
            int a = cc - 1; while (a >= 0 && J[a] == L - cc + a + 1) a--;
            if (a < 0) break; J[a]++; for (int b = a + 1; b < cc; b++) J[b] = J[b - 1] + 1;
          }
        }
      } else {
        int cc = min(c, n - 1);
        for (int x = 1; x <= m && !ok; x++) {
          vector<int> e; int deg = 0;
          for (int k = 1; k < m; k++) { int a = Q.p[k], b = a + k; if (a == x || b == x) { deg++; continue; } if (a > x) a--; if (b > x) b--; e.push_back(pidx(a, b)); }
          int r = cc + 1 - deg; if (r < 0) continue;
          u64 full = 0; for (int y : e) full |= 1ULL << y;
          int L = e.size();
          vector<int> J(r); for (int a = 0; a < r; a++) J[a] = a;
          while (!ok) {
            u64 key = full; for (int a = 0; a < r; a++) key &= ~(1ULL << e[J[a]]);
            if (has(key, dn)) ok = true;
            int a = r - 1; while (a >= 0 && J[a] == L - r + a) a--;
            if (a < 0) break; J[a]++; for (int b = a + 1; b < r; b++) J[b] = J[b - 1] + 1;
          }
        }
      }
      reach[m][j] = ok;
    }
    long rp = 0; set<int> rs;
    for (size_t j = 0; j < PL[m].size(); j++) if (reach[m][j]) { rp++; rs.insert(SH[m][j]); }
    printf("  m=%d reachable placements %ld / %zu, trees %zu / %zu\n", m, rp, PL[m].size(), rs.size(), SHC[m].size());
    if (rs.size() < SHC[m].size() && getenv("MISSED")) {
      // print missed trees (one labelling each) if few
      int shown = 0;
      vector<char> seen(SHC[m].size());
      for (size_t j = 0; j < PL[m].size() && shown < 12; j++) { int s = SH[m][j]; if (!rs.count(s) && !seen[s]) { seen[s] = 1; shown++; printf("     missed: %s\n", edgesStr(PL[m][j], m).c_str()); } }
    }
    fflush(stdout);
  }
}

int main(int argc, char** argv) {
  string mode = argv[1];
  if (mode == "enum") { build(atoi(argv[2])); return 0; }
  if (mode == "rot") { int N = atoi(argv[2]); build(N); modeRot(N); return 0; }
  if (mode == "dist") { int n = atoi(argv[2]); build(n + 1); PURE = argc > 4; modeDist(n, argc > 3); return 0; }
  if (mode == "chain") { int N = atoi(argv[2]); build(N); modeChain(N, atoi(argv[3]), argv[4][0]); return 0; }
}
