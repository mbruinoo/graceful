// rules.h: restriction hooks for bigbuild. A rule is a predicate on one move (and on the start edge).
// To plug in a new candidate rule: write a function with the MoveInfo signature below and register it in
// makeRule() under a name; then run  ./bigbuild ... --rule name[=value][,name2...]
// Moves are always described forwards (from the smaller line to the bigger one), whichever direction the
// search runs in, so a rule written once works for forward, beam and backward (peel) search.
#pragma once
#include <bits/stdc++.h>
using namespace std;

struct MoveInfo {
  int mBefore, mAfter;      // dots before / after the move (mAfter == n means this is the last move)
  int nv;                   // 1 = single insert (T2), 2 = two-leaf insert
  int v[2];                 // the new vertices (tree ids)
  int par[2];               // their parents (tree ids)
  int flags;                // two-leaf: bit0 = near-miss N (some order), bit1 = one-band intermediate (some order),
                            //           bit2 = intermediate graceful in some order (two T2 inserts)
  int nTwoBefore;           // number of two-leaf moves already used below this move (forward count)
  const vector<int>* posAfter; // slot of every tree vertex in the bigger line, -1 if not placed
};

struct RuleCtx { int n; const vector<vector<int>>* A; const vector<vector<short>>* dist; };

struct Rule {
  vector<string> names;
  bool usesCount = false;   // the predicate depends on nTwoBefore: the count is then part of the memo key
  vector<int> marked;       // vertices the rule names: the search must not treat them as interchangeable with
                            // isomorphic siblings (the automorphism reduction is switched off for them)
  vector<function<bool(const MoveInfo&)>> preds;
  vector<function<bool(int, int)>> startPreds;   // start edge (u, v)
  bool ok(const MoveInfo& mi) const { for (auto& p : preds) if (!p(mi)) return false; return true; }
  bool startOk(int u, int v) const { for (auto& p : startPreds) if (!p(u, v)) return false; return true; }
};

// diameter of the placed subtree (pos >= 0), and whether a, b are at distance = diameter
static bool diametralPair(const RuleCtx& C, const vector<int>& pos, int a, int b) {
  auto bfs = [&](int s) { vector<int> d(C.n, -1); d[s] = 0; vector<int> q = {s};
    for (size_t i = 0; i < q.size(); i++) for (int y : (*C.A)[q[i]]) if (pos[y] >= 0 && d[y] < 0) { d[y] = d[q[i]] + 1; q.push_back(y); }
    return d; };
  auto d0 = bfs(a); int far = a; for (int v = 0; v < C.n; v++) if (d0[v] > d0[far]) far = v;
  auto d1 = bfs(far); int diam = *max_element(d1.begin(), d1.end());
  return d0[b] == diam;
}

// Built-in rules (the four of src/pairrule plus helpers):
//   maxtwo=K   at most K two-leaf moves in the chain            (pairrule "at most one N": maxtwo=1)
//   mindist=d  the two leaves of every two-leaf move are at tree distance >= d   (pairrule item 4: mindist=5)
//   diam       the two leaves of every two-leaf move are the two ends of a longest path of the tree after it
//   lastleaf=x the last move adds vertex x (x is never placed earlier, and is not on the start edge)
//   diffpar    the two leaves of every two-leaf move have different parents
static Rule makeRule(const string& spec, const RuleCtx& C) {
  Rule R; if (spec.empty() || spec == "none") return R;
  stringstream ss(spec); string item;
  while (getline(ss, item, ',')) {
    string key = item, val; size_t eq = item.find('='); if (eq != string::npos) { key = item.substr(0, eq); val = item.substr(eq + 1); }
    R.names.push_back(item);
    if (key == "maxtwo") { int K = stoi(val); R.usesCount = true; R.preds.push_back([K](const MoveInfo& m) { return m.nv == 1 || m.nTwoBefore + 1 <= K; }); }
    else if (key == "mindist") { int d = stoi(val); RuleCtx c = C; R.preds.push_back([d, c](const MoveInfo& m) { return m.nv == 1 || (*c.dist)[m.v[0]][m.v[1]] >= d; }); }
    else if (key == "diam") { RuleCtx c = C; R.preds.push_back([c](const MoveInfo& m) { return m.nv == 1 || diametralPair(c, *m.posAfter, m.v[0], m.v[1]); }); }
    else if (key == "endport") { RuleCtx c = C;   // every line before the last keeps an end dot with an unplaced neighbour
      R.preds.push_back([c](const MoveInfo& m) { if (m.mAfter == c.n) return true; const vector<int>& P = *m.posAfter;
        for (int v = 0; v < c.n; v++) if (P[v] == 0 || P[v] == m.mAfter - 1) for (int y : (*c.A)[v]) if (P[y] < 0) return true; return false; });
      R.startPreds.push_back([c](int u, int v) { if (c.n == 2) return true; return (*c.A)[u].size() > 1 || (*c.A)[v].size() > 1; }); }
    else if (key == "opening") {   // opening=S:Q  -- every line with at most S dots satisfies Q (src/opening)
      // Q: mono (demands weakly monotone along the line), valley (non-increasing then non-decreasing), maxend (a vertex of
      //    largest demand on an end dot), endport (an end dot has demand), notboth (not both end dots saturated while some
      //    inner dot has demand) ; demand of a placed vertex = number of unplaced vertices hanging on it
      size_t c2 = val.find(':'); int S = stoi(val.substr(0, c2)); string Q = val.substr(c2 + 1); RuleCtx c = C;
      auto SUB = make_shared<map<pair<int,int>, int>>();
      function<int(int,int)> sub = [&](int y, int p) -> int { auto k = make_pair(y, p); auto it = SUB->find(k); if (it != SUB->end()) return it->second;
        int t = 1; for (int z : (*C.A)[y]) if (z != p) t += sub(z, y); (*SUB)[k] = t; return t; };
      for (int v = 0; v < C.n; v++) for (int y : (*C.A)[v]) sub(y, v);
      R.preds.push_back([S, Q, c, SUB](const MoveInfo& m) { if (m.mAfter > S) return true; const vector<int>& P = *m.posAfter; int M = m.mAfter;
        vector<int> at(M, -1); for (int v = 0; v < c.n; v++) if (P[v] >= 0) at[P[v]] = v;
        vector<int> d(M, 0); for (int i = 0; i < M; i++) for (int y : (*c.A)[at[i]]) if (P[y] < 0) d[i] += SUB->at({y, at[i]});
        int mx = *max_element(d.begin(), d.end());
        if (Q == "mono") { bool up = true, dn = true; for (int i = 0; i + 1 < M; i++) { if (d[i] > d[i + 1]) up = false; if (d[i] < d[i + 1]) dn = false; } return up || dn; }
        if (Q == "valley") { int k = min_element(d.begin(), d.end()) - d.begin(); for (int i = 0; i < k; i++) if (d[i] < d[i + 1]) return false; for (int i = k; i + 1 < M; i++) if (d[i] > d[i + 1]) return false; return true; }
        if (Q == "maxend") return mx == 0 || d[0] == mx || d[M - 1] == mx;
        if (Q == "ends2") { vector<int> e = d; sort(e.rbegin(), e.rend()); int a = min(d[0], d[M - 1]), b = max(d[0], d[M - 1]); return M < 2 || (b == e[0] && a == e[1]); }
        if (Q == "maxend_strict") { int c = 0; for (int x : d) c += x == mx; return mx == 0 || ((d[0] == mx || d[M - 1] == mx) && c == 1) || (d[0] == mx && d[M - 1] == mx); }
        if (Q == "endport") return d[0] > 0 || d[M - 1] > 0 || mx == 0;
        fprintf(stderr, "unknown opening property %s\n", Q.c_str()); exit(2); }); }
    else if (key == "diffpar") { R.preds.push_back([](const MoveInfo& m) { return m.nv == 1 || m.par[0] != m.par[1]; }); }
    else if (key == "lastleaf") { int x = stoi(val); int nn = C.n; R.marked.push_back(x);
      R.preds.push_back([x, nn](const MoveInfo& m) { bool adds = m.v[0] == x || (m.nv == 2 && m.v[1] == x); return !adds || m.mAfter == nn; });
      R.startPreds.push_back([x, nn](int u, int v) { return nn == 2 || (u != x && v != x); }); }
    else { fprintf(stderr, "unknown rule %s\n", key.c_str()); exit(2); }
  }
  return R;
}
