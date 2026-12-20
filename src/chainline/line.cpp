// Policies that read the LINE. usage: ./line POLICY STARTMODE [BT] < trees   (trees: "tag n u v u v ...")
// STARTMODE: first | all | kN (N random edges, both orientations) ; BT = backtrack node cap (0 = none)
#include <bits/stdc++.h>
using namespace std;
typedef vector<int> VI;
int n; vector<VI> adj; VI sub;
struct Mv { char t; int g1, g2, w1, w2; };
struct St { VI line; vector<char> pl; };
void gen(const St& s, bool wantD, vector<Mv>& out) {
  int m = s.line.size(); VI pos(n, -1); for (int i = 0; i < m; i++) pos[s.line[i]] = i;
  vector<pair<int,int>> E; for (int i = 0; i < m; i++) for (int v : adj[s.line[i]]) if (pos[v] > i) E.push_back({i, pos[v]});
  vector<char> seen(m + 3);
  for (int g = 0; g <= m; g++) {
    fill(seen.begin(), seen.end(), 0); bool ok = true;
    for (auto& e : E) { int l = (e.second + (e.second >= g)) - (e.first + (e.first >= g)); if (seen[l]) { ok = false; break; } seen[l] = 1; }
    if (!ok) continue; int d = 0; for (int x = 1; x <= m; x++) if (!seen[x]) { d = x; break; }
    if (!d) continue;
    for (int q : {g - d, g + d}) { if (q < 0 || q > m || q == g) continue; int o = q - (q > g); int u = s.line[o];
      for (int w : adj[u]) if (!s.pl[w]) out.push_back({'L', g, g, w, -1}); }
  }
  if (!wantD || m < 2) return;
  for (int g1 = 0; g1 <= m; g1++) for (int g2 = g1; g2 <= m; g2++) {
    fill(seen.begin(), seen.end(), 0); bool ok = true;
    for (auto& e : E) { int a = e.first + (g1 <= e.first) + (g2 <= e.first), b = e.second + (g1 <= e.second) + (g2 <= e.second); int l = b - a; if (seen[l]) { ok = false; break; } seen[l] = 1; }
    if (!ok) continue; int ms[2], c = 0; for (int x = 1; x <= m + 1; x++) if (!seen[x]) { if (c < 2) ms[c] = x; c++; }
    if (c != 2) continue;
    int X1 = g1, X2 = g2 + 1;
    for (int pr = 0; pr < 2; pr++) { int f1 = ms[pr], f2 = ms[1 - pr];
      for (int s1 = -1; s1 <= 1; s1 += 2) for (int s2 = -1; s2 <= 1; s2 += 2) {
        int q1 = X1 + s1 * f1, q2 = X2 + s2 * f2;
        auto old = [&](int q) { if (q < 0 || q > m + 1 || q == X1 || q == X2) return -1; return q - (X1 < q) - (X2 < q); };
        int o1 = old(q1), o2 = old(q2); if (o1 < 0 || o2 < 0 || o1 >= m || o2 >= m) continue;
        for (int w1 : adj[s.line[o1]]) if (!s.pl[w1]) for (int w2 : adj[s.line[o2]]) if (!s.pl[w2] && w2 != w1) out.push_back({'D', g1, g2, w1, w2});
      } }
  }
}
St applyMv(const St& s, const Mv& mv) { St r = s; if (mv.t == 'L') { r.line.insert(r.line.begin() + mv.g1, mv.w1); r.pl[mv.w1] = 1; }
  else { r.line.insert(r.line.begin() + mv.g1, mv.w1); r.line.insert(r.line.begin() + mv.g2 + 1, mv.w2); r.pl[mv.w1] = r.pl[mv.w2] = 1; } return r; }
bool check(const St& s) { int m = s.line.size(); VI pos(n, -1); for (int i = 0; i < m; i++) pos[s.line[i]] = i; vector<char> sn(m + 1);
  for (int i = 0; i < m; i++) for (int v : adj[s.line[i]]) if (pos[v] > i) { int l = pos[v] - i; if (sn[l]) return false; sn[l] = 1; } for (int l = 1; l < m; l++) if (!sn[l]) return false; return true; }
// features of a state
enum { F1, F2, SG, SUML, SUMLD, NSTR, UNI, LFIRST, DFIRST, CENT, ENDP, BIG, ALLS, NLZ, NF };
struct Ev { bool done; double f[NF]; };
Ev evalState(const St& s) {
  Ev e; e.done = (int)s.line.size() == n; for (double& x : e.f) x = 0; if (e.done) return e;
  vector<Mv> mv; gen(s, true, mv); VI Lc(n, 0), Dc(n, 0);
  for (auto& x : mv) { if (x.t == 'L') Lc[x.w1]++; else { Dc[x.w1]++; Dc[x.w2]++; } }
  int nW = 0, f1 = 0, f2 = 0, nlz = 0; double sl = 0, sld = 0;
  for (int w = 0; w < n; w++) if (!s.pl[w]) { bool wt = false; for (int u : adj[w]) if (s.pl[u]) wt = true; if (!wt) continue; nW++; if (Lc[w] > 0) f1++; else nlz++; if (Lc[w] + Dc[w] > 0) f2++; sl += Lc[w]; sld += Lc[w] + Dc[w]; }
  int m = s.line.size(); VI pos(n, -1); for (int i = 0; i < m; i++) pos[s.line[i]] = i;
  VI cross(m + 2, 0), minlen(m + 2, 1 << 20);
  for (int i = 0; i < m; i++) for (int v : adj[s.line[i]]) if (pos[v] > i) { int j = pos[v]; for (int g = i + 1; g <= j; g++) { cross[g]++; minlen[g] = min(minlen[g], j - i); } }
  int sg = 0; for (int g = 0; g <= m; g++) if (cross[g] == 0 || minlen[g] == m - cross[g]) sg++;
  bool up = true, dn = false; for (int g = 1; g <= m; g++) { if (cross[g] < cross[g - 1]) dn = true; else if (cross[g] > cross[g - 1] && dn) up = false; }
  e.f[F1] = f1; e.f[F2] = f2; e.f[SG] = sg; e.f[SUML] = sl; e.f[SUMLD] = sld; e.f[NSTR] = -(nW - f2); e.f[UNI] = up; e.f[ALLS] = (sg == m + 1); e.f[NLZ] = -nlz;
  return e;
}
double mvFeat(int id, const St& s, const Mv& mv) { int m = s.line.size();
  switch (id) { case LFIRST: return mv.t == 'L'; case DFIRST: return mv.t == 'D'; case CENT: return -(abs(2 * mv.g1 - m) + (mv.t == 'D' ? abs(2 * mv.g2 - m) : 0));
    case ENDP: return abs(2 * mv.g1 - m) + (mv.t == 'D' ? abs(2 * mv.g2 - m) : 0); case BIG: return sub[mv.w1] + (mv.t == 'D' ? sub[mv.w2] : 0); } return 0; }
struct Pol { string name; VI feats; bool ff = false, two = false; };
typedef vector<double> Tup;
Tup tupleOf(const Pol& p, const Ev& e, const St& s, const Mv& mv) { Tup t; for (int f : p.feats) t.push_back(f >= F1 && f < LFIRST || f == ALLS || f == NLZ ? (e.done ? 1e9 : e.f[f]) : mvFeat(f, s, mv)); return t; }
const double NEG = -1e18;
// choose candidate order: returns indices sorted best first
vector<int> rankMoves(const Pol& p, const St& s, const vector<Mv>& mv) {
  VI cand; if (p.ff) { VI cnt(n, 0); for (auto& x : mv) { cnt[x.w1]++; if (x.t == 'D') cnt[x.w2]++; } int best = -1; for (int w = 0; w < n; w++) if (cnt[w] && (best < 0 || cnt[w] < cnt[best])) best = w;
    for (int i = 0; i < (int)mv.size(); i++) if (mv[i].w1 == best || (mv[i].t == 'D' && mv[i].w2 == best)) cand.push_back(i); }
  else for (int i = 0; i < (int)mv.size(); i++) cand.push_back(i);
  vector<pair<Tup,int>> sc; for (int i : cand) { St ns = applyMv(s, mv[i]); Ev e = evalState(ns); sc.push_back({tupleOf(p, e, s, mv[i]), i}); }
  auto cmp = [](const pair<Tup,int>& a, const pair<Tup,int>& b) { if (a.first != b.first) return a.first > b.first; return a.second < b.second; };
  sort(sc.begin(), sc.end(), cmp);
  if (p.two) { int K = min<int>(sc.size(), 8); vector<pair<Tup,int>> sc2;
    for (int k = 0; k < K; k++) { int i = sc[k].second; St ns = applyMv(s, mv[i]); Tup best = {NEG};
      if (ns.line.size() == (size_t)n) best = {1e18}; else { vector<Mv> m2; gen(ns, true, m2); for (auto& y : m2) { St n2 = applyMv(ns, y); Ev e2 = evalState(n2); Tup t = tupleOf(p, e2, ns, y); if (t > best) best = t; } }
      Tup full = best; for (double x : sc[k].first) full.push_back(x); sc2.push_back({full, i}); }
    sort(sc2.begin(), sc2.end(), cmp); sc.swap(sc2); }
  VI r; for (auto& x : sc) r.push_back(x.second);
  // for backtracking: append non-candidates (filtered out by ff) afterwards
  if (p.ff) { vector<char> in(mv.size(), 0); for (int i : r) in[i] = 1; for (int i = 0; i < (int)mv.size(); i++) if (!in[i]) r.push_back(i); }
  return r;
}
long long nodes, cap; 
bool dfs(const Pol& p, const St& s, long long& bt) {
  if ((int)s.line.size() == n) return true; if (nodes++ > cap) return false;
  vector<Mv> mv; gen(s, true, mv); VI r = rankMoves(p, s, mv);
  for (int i : r) { if (dfs(p, applyMv(s, mv[i]), bt)) return true; if (nodes > cap) return false; bt++; }
  return false;
}
vector<string> dumpL;
int runGreedy(const Pol& p, St s) { dumpL.clear(); dumpL.push_back("START "+to_string(s.line[0])+" "+to_string(s.line[1])); while ((int)s.line.size() < n) { vector<Mv> mv; gen(s, true, mv); if (mv.empty()) return s.line.size(); VI r = rankMoves(p, s, mv); { const Mv& b = mv[r[0]]; dumpL.push_back(b.t=='L' ? "L "+to_string(b.g1)+":"+to_string(b.w1) : "D "+to_string(b.g1)+":"+to_string(b.w1)+" "+to_string(b.g2+1)+":"+to_string(b.w2)); } s = applyMv(s, mv[r[0]]); if (!check(s)) { fprintf(stderr, "BAD STEP\n"); exit(1); } } return n; }
map<string, Pol> pols() { map<string, Pol> P; auto add = [&](string nm, VI f, bool ff = false, bool two = false) { Pol p; p.name = nm; p.feats = f; p.ff = ff; p.two = two; P[nm] = p; };
  add("base_nextL", {SUML, LFIRST, CENT});
  add("p1_waitL", {F1, LFIRST, CENT}); add("p2_waitLD", {F2, LFIRST, CENT}); add("p3_sorted", {SG, F2, CENT}); add("p4_sumL", {SUML, F2, CENT}); add("p5_sumLD", {SUMLD, F2, CENT});
  add("p6_nostrand_waitLD", {NSTR, F2, SG, CENT}); add("p7_nostrand_sumLD", {NSTR, SUMLD, CENT}); add("p8_nostrand_waitL_sumLD", {NSTR, F1, SUMLD, CENT});
  add("ff_waitLD", {F2, SG, CENT}, true); add("ff_sumLD", {NSTR, SUMLD, CENT}, true); add("ff_sorted", {NSTR, SG, F1, CENT}, true);
  add("u_allsorted", {ALLS, NSTR, F2, CENT}); add("u_unimodal", {UNI, NSTR, F2, SG, CENT}); add("u_endp", {NSTR, F2, ENDP}); add("u_big", {NSTR, F2, BIG, CENT}); add("u_Lfirst_nostrand", {NSTR, LFIRST, F2, SG, CENT});
  add("u_lowD", {NSTR, F1, SUMLD, LFIRST, CENT});
  add("two_waitLD", {NSTR, F2, SG, CENT}, false, true); add("two_sumLD", {NSTR, SUMLD, CENT}, false, true); add("two_ff", {NSTR, SUMLD, CENT}, true, true);
  return P; }
int main(int argc, char** argv) {
  auto P = pols(); if (argc < 3) { for (auto& x : P) puts(x.first.c_str()); return 0; }
  Pol p = P.at(argv[1]); string sm = argv[2]; cap = argc > 3 ? atoll(argv[3]) : 0; mt19937 rng(7);
  int tot = 0, bFirst = 0, bSome = 0, bEvery = 0, bBT = 0; double shortSum = 0; string smallest = ""; int smallN = 1 << 30; int smallSomeN = 1 << 30; string smallSome = ""; int smallEveryN = 1 << 30; string smallEvery = "";
  vector<long long> btCounts; string tag; int nn;
  while (cin >> tag >> nn) { n = nn; adj.assign(n, {}); for (int i = 0; i < n - 1; i++) { int a, b; cin >> a >> b; adj[a].push_back(b); adj[b].push_back(a); }
    // default start: max degree vertex + its max degree neighbour
    int r = 0; for (int v = 0; v < n; v++) if (adj[v].size() > adj[r].size()) r = v; int s0 = adj[r][0]; for (int u : adj[r]) if (adj[u].size() > adj[s0].size()) s0 = u;
    vector<pair<int,int>> starts; starts.push_back({r, s0});
    vector<pair<int,int>> all; for (int a = 0; a < n; a++) for (int b : adj[a]) all.push_back({a, b});
    if (sm == "all") starts = all; else if (sm[0] == 'k') { int k = atoi(sm.c_str() + 1); shuffle(all.begin(), all.end(), rng); starts.assign(all.begin(), all.begin() + min<int>(k, all.size())); starts[0] = {r, s0}; }
    int succ = 0, bestLen = 0; bool firstOK = false;
    for (size_t si = 0; si < starts.size(); si++) { auto [a, b] = starts[si];
      // subtree sizes rooted at start edge
      sub.assign(n, 1); VI par(n, -2), ord; par[a] = -1; par[b] = a; ord = {a, b}; for (size_t i = 0; i < ord.size(); i++) for (int w : adj[ord[i]]) if (par[w] == -2) { par[w] = ord[i]; ord.push_back(w); }
      for (int i = n - 1; i >= 2; i--) sub[par[ord[i]]] += sub[ord[i]];
      St s; s.line = {a, b}; s.pl.assign(n, 0); s.pl[a] = s.pl[b] = 1; int len = runGreedy(p, s); if (len == n) succ++; if (len == n && getenv("DUMP") && si == 0) { printf("TREE %s %d %d", tag.c_str(), n, a); for (int x = 0; x < n; x++) for (int y : adj[x]) if (x < y) printf(" %d %d", x, y); puts(""); for (auto& l : dumpL) puts(l.c_str()); puts("END"); } if (si == 0) firstOK = (len == n); bestLen = max(bestLen, len);
      if (si == 0 && len < n && cap > 0) { nodes = 0; long long bt = 0; if (dfs(p, s, bt)) { bBT++; btCounts.push_back(bt); } else btCounts.push_back(-1); }
      if (si == 0) shortSum += (firstOK ? 0 : n - len); }
    tot++; if (firstOK) bFirst++; else if (n < smallN) { smallN = n; smallest = tag; }
    if (succ > 0) bSome++; else if (n < smallSomeN) { smallSomeN = n; smallSome = tag; }
    if (succ == (int)starts.size()) bEvery++; else if (n < smallEveryN) { smallEveryN = n; smallEvery = tag; }
  }
  int fails = tot - bFirst;
  printf("%-26s start=%s trees=%d  built(first)=%d  built(some)=%d built(every)=%d  smallest_fail(first)=%s(n=%d) some=%s every=%s meanshort=%.2f", argv[1], sm.c_str(), tot, bFirst, bSome, bEvery, smallest.c_str(), smallN, smallSome.c_str(), smallEvery.c_str(), fails ? shortSum / fails : 0.0);
  if (cap > 0) { sort(btCounts.begin(), btCounts.end()); printf("  BT(cap %lld nodes): fixed %d of %d failing; backtracks:", cap, bBT, fails); for (long long x : btCounts) printf(" %lld", x); }
  puts(""); }
