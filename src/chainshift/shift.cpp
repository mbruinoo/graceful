// chainshift: two_sumLD greedy build plus repair moves when stranded. Derived from ../chainline/line.cpp (move generator, features, policy unchanged).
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
// ---------- repair moves on the current partial line ----------
// types: shift (one dot out, reinsert elsewhere), block (exchange two adjacent blocks), swap (two dots), flip (reverse a stretch), peel (own idea: remove one placed leaf, line stays graceful)
struct Rep { VI line; int removed = -1; };
bool gracefulLine(const VI& L) { int m = L.size(); VI pos(n, -1); for (int i = 0; i < m; i++) pos[L[i]] = i; vector<char> sn(m + 1, 0);
  for (int i = 0; i < m; i++) for (int v : adj[L[i]]) if (pos[v] > i) { int l = pos[v] - i; if (sn[l]) return false; sn[l] = 1; } for (int l = 1; l < m; l++) if (!sn[l]) return false; return true; }
void repCands(const string& ty, const St& s, vector<Rep>& out) {
  const VI& L = s.line; int m = L.size();
  if (ty == "shift") { for (int i = 0; i < m; i++) for (int j = 0; j < m; j++) if (i != j) { VI r = L; int x = r[i]; r.erase(r.begin() + i); r.insert(r.begin() + j, x); if (gracefulLine(r)) out.push_back({r}); } }
  else if (ty == "block") { for (int i = 0; i < m; i++) for (int j = i + 1; j < m; j++) for (int k = j + 1; k <= m; k++) { if (i == 0 && k == m) continue; VI r(L.begin(), L.begin() + i); r.insert(r.end(), L.begin() + j, L.begin() + k); r.insert(r.end(), L.begin() + i, L.begin() + j); r.insert(r.end(), L.begin() + k, L.end()); if (gracefulLine(r)) out.push_back({r}); } }
  else if (ty == "swap") { for (int i = 0; i < m; i++) for (int j = i + 1; j < m; j++) { VI r = L; swap(r[i], r[j]); if (gracefulLine(r)) out.push_back({r}); } }
  else if (ty == "flip") { for (int i = 0; i < m; i++) for (int j = i + 1; j < m; j++) { if (i == 0 && j == m - 1) continue; VI r = L; reverse(r.begin() + i, r.begin() + j + 1); if (gracefulLine(r)) out.push_back({r}); } }
  else if (ty == "peel") { if (m <= 2) return; for (int i = 0; i < m; i++) { int w = L[i]; int d = 0; for (int u : adj[w]) if (s.pl[u]) d++; if (d != 1) continue; VI r = L; r.erase(r.begin() + i); if (gracefulLine(r)) out.push_back({r, w}); } }
}
St withLine(const St& s, const Rep& r) { St t = s; t.line = r.line; if (r.removed >= 0) t.pl[r.removed] = 0; return t; }
typedef pair<double,double> Sc;  // (NSTR, SUMLD); valid iff SUMLD > 0
Sc scoreOf(const St& s) { Ev e = evalState(s); return {e.f[NSTR], e.f[SUMLD]}; }
string RTYPE = "none"; int RDEPTH = 1; int RCAP = 1000; double ANY = 0; // ANY > 0: anytime shifts, accept if SUMLD >= (1+ANY)*current or NSTR better
int nRep, nStrand; set<VI> seenL; vector<string> repLog;
// one repair round from state s; returns true and sets s if a repair with a legal move afterwards (or better score when anytime) was found
bool repairRound(St& s, bool anytime) {
  vector<pair<St,int>> fr = {{s, 0}}; bool have = false; Sc best = {-1e18, 0}; St bs; int bd = 0; vector<string> bpath, curpath;
  Sc cur = anytime ? scoreOf(s) : Sc{-1e18, 0};
  vector<vector<string>> paths = {{}}; vector<St> frs = {s};
  set<VI> localSeen;
  for (int d = 1; d <= RDEPTH; d++) {
    vector<St> nf; vector<vector<string>> np;
    for (size_t fi = 0; fi < frs.size(); fi++) { vector<Rep> cs; repCands(RTYPE, frs[fi], cs);
      for (auto& c : cs) { if (seenL.count(c.line) || localSeen.count(c.line)) continue; localSeen.insert(c.line);
        St t = withLine(frs[fi], c); Sc sc = scoreOf(t); string lg = "R " + RTYPE; for (int x : c.line) lg += " " + to_string(x);
        vector<string> pth = paths[fi]; pth.push_back(lg);
        if (sc.second > 0 && (!have || sc > best || (sc == best && (int)pth.size() < bd))) { have = true; best = sc; bs = t; bd = pth.size(); bpath = pth; }
        if ((int)nf.size() < 150 && d < RDEPTH) { nf.push_back(t); np.push_back(pth); } } }
    frs.swap(nf); paths.swap(np); if (frs.empty()) break; }
  if (!have) return false;
  if (anytime) { bool ok = best.first > cur.first || (best.first == cur.first && best.second >= (1 + ANY) * cur.second); if (!ok) return false; }
  s = bs; nRep += bd; for (auto& l : bpath) repLog.push_back(l); seenL.insert(s.line); return true; }
int runGreedy(const Pol& p, St s) { dumpL.clear(); repLog.clear(); seenL.clear(); nRep = 0; nStrand = 0; seenL.insert(s.line);
  dumpL.push_back("START " + to_string(s.line[0]) + " " + to_string(s.line[1]));
  while ((int)s.line.size() < n) {
    if (RTYPE != "none" && ANY > 0 && nRep < RCAP) { size_t before = repLog.size(); if (repairRound(s, true)) { for (size_t i = before; i < repLog.size(); i++) dumpL.push_back(repLog[i]); continue; } }
    vector<Mv> mv; gen(s, true, mv);
    if (mv.empty()) { nStrand++; if (RTYPE == "none" || nRep >= RCAP) return s.line.size(); size_t before = repLog.size(); if (!repairRound(s, false)) return s.line.size(); for (size_t i = before; i < repLog.size(); i++) dumpL.push_back(repLog[i]); continue; }
    VI r = rankMoves(p, s, mv); const Mv& b = mv[r[0]]; dumpL.push_back(b.t == 'L' ? "L " + to_string(b.g1) + ":" + to_string(b.w1) : "D " + to_string(b.g1) + ":" + to_string(b.w1) + " " + to_string(b.g2 + 1) + ":" + to_string(b.w2));
    s = applyMv(s, mv[r[0]]); seenL.insert(s.line); if (!check(s)) { fprintf(stderr, "BAD STEP\n"); exit(1); } }
  return n; }
// measurement: first strand of plain greedy, count graceful repair candidates of each type
int runMeasure(const Pol& p, St s, map<string,array<int,2>>& cnt) {
  while ((int)s.line.size() < n) { vector<Mv> mv; gen(s, true, mv);
    if (mv.empty()) { for (string ty : {"shift", "block", "swap", "flip", "peel"}) { vector<Rep> cs; repCands(ty, s, cs); int any = !cs.empty(), useful = 0; for (auto& c : cs) if (scoreOf(withLine(s, c)).second > 0) { useful = 1; break; } cnt[ty][0] += any; cnt[ty][1] += useful; } return s.line.size(); }
    VI r = rankMoves(p, s, mv); s = applyMv(s, mv[r[0]]); }
  return n; }
int main(int argc, char** argv) {
  // usage: ./shift TYPE DEPTH [ANYMARGIN] [RCAP] < trees ; TYPE none|shift|block|swap|flip|peel|measure ; DUMP=1 prints chains of the first K trees (env DUMPK)
  Pol p; p.name = "two_sumLD"; p.feats = {NSTR, SUMLD, CENT}; p.two = true; string ty = argc > 1 ? argv[1] : "none"; RDEPTH = argc > 2 ? atoi(argv[2]) : 1; ANY = argc > 3 ? atof(argv[3]) : 0; RCAP = argc > 4 ? atoi(argv[4]) : 1000;
  bool meas = ty == "measure"; RTYPE = meas ? "none" : ty; map<string,array<int,2>> cnt;
  int tot = 0, built = 0, strandedTot = 0; double shortSum = 0, repSum = 0, repBuilt = 0; int dumpK = getenv("DUMPK") ? atoi(getenv("DUMPK")) : 0, dumped = 0; string tag; int nn; int failBuilt0 = 0;
  while (cin >> tag >> nn) { n = nn; adj.assign(n, {}); for (int i = 0; i < n - 1; i++) { int a, b; cin >> a >> b; adj[a].push_back(b); adj[b].push_back(a); }
    int r = 0; for (int v = 0; v < n; v++) if (adj[v].size() > adj[r].size()) r = v; int s0 = adj[r][0]; for (int u : adj[r]) if (adj[u].size() > adj[s0].size()) s0 = u;
    sub.assign(n, 1); VI par(n, -2), ord; par[r] = -1; par[s0] = r; ord = {r, s0}; for (size_t i = 0; i < ord.size(); i++) for (int w : adj[ord[i]]) if (par[w] == -2) { par[w] = ord[i]; ord.push_back(w); }
    for (int i = n - 1; i >= 2; i--) sub[par[ord[i]]] += sub[ord[i]];
    St s; s.line = {r, s0}; s.pl.assign(n, 0); s.pl[r] = s.pl[s0] = 1;
    int len = meas ? runMeasure(p, s, cnt) : runGreedy(p, s); tot++; if (len == n) built++; else shortSum += n - len; repSum += nRep; if (len == n) repBuilt += nRep; if (nStrand) strandedTot++;
    if (!meas && getenv("DUMP") && dumped < dumpK) { dumped++; printf("TREE %s %d %d", tag.c_str(), n, r); for (int x = 0; x < n; x++) for (int y : adj[x]) if (x < y) printf(" %d %d", x, y); puts(""); for (auto& l : dumpL) puts(l.c_str()); printf("END %d\n", len); }
  }
  if (meas) { printf("measure: stranded trees (plain greedy) = %d of %d\n", tot - built, tot); for (auto& x : cnt) printf("  %-6s: stranded line has any graceful move %d, has one after which an insert is legal %d\n", x.first.c_str(), x.second[0], x.second[1]); return 0; }
  int fails = tot - built;
  printf("%-6s depth=%d any=%.2f cap=%d  built %d / %d  mean dots short (failures) %.2f  (all trees) %.2f  mean repairs per tree %.2f  per built tree %.2f\n", ty.c_str(), RDEPTH, ANY, RCAP, built, tot, fails ? shortSum / fails : 0.0, shortSum / tot, repSum / tot, built ? repBuilt / built : 0.0); }
