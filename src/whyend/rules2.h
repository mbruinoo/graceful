// rules2.h: state rules built on demand and ports, on top of the endgame tool's rule hook (../endgame/rules.h).
// Include before ../endgame/eg.cpp. Rule names (comma-separated, may be mixed with the old ones):
//   M        an end dot attains the largest demand                                (the early-game worker's rule)
//   P1       some dot of largest demand has a port (a gap where a leaf on it goes in by a sorted-gap insert)
//   Pall     every dot of largest demand has a port
//   Pge=t    every dot with demand >= t has a port      (Pge=1: every waiting dot)
//   Pfrac=p  every dot with demand >= p percent of the largest demand has a port
//   any      some waiting dot has a port
//   Msmall   M, and every interior dot has demand <= the smaller ... (see code)
// demand(v) = number of unplaced vertices whose path to the line enters it at v.
#pragma once
#define makeRule makeRule0
#include "../endgame/rules.h"
#undef makeRule
struct LineInfo { int m; vector<int> at, dem; vector<char> port; int mx; vector<int> k; vector<char> sg; const RuleCtx* C; };
static vector<vector<int>> SUBSZ;   // SUBSZ[v][i]: size of the branch at v through its i-th neighbour
static void buildSub(const RuleCtx& C) { SUBSZ.assign(C.n, {}); 
  function<int(int,int)> f = [&](int c, int p) { int s = 1; for (int y : (*C.A)[c]) if (y != p) s += f(y, c); return s; };
  for (int v = 0; v < C.n; v++) for (int y : (*C.A)[v]) SUBSZ[v].push_back(f(y, v)); }
static void lineInfo(const RuleCtx& C, const vector<int>& pos, int m, LineInfo& I, bool ports) {
  I.m = m; I.C = &C; I.at.assign(m, -1); for (int v = 0; v < C.n; v++) if (pos[v] >= 0) I.at[pos[v]] = v;
  I.dem.assign(m, 0); I.mx = 0;
  for (int s = 0; s < m; s++) { int v = I.at[s]; auto& N = (*C.A)[v]; for (size_t i = 0; i < N.size(); i++) if (pos[N[i]] < 0) I.dem[s] += SUBSZ[v][i]; I.mx = max(I.mx, I.dem[s]); }
  if (!ports) return;
  vector<pair<int,int>> by(m + 1, {-1, -1}); I.k.assign(m + 2, 0);
  for (int s = 0; s < m; s++) for (int y : (*C.A)[I.at[s]]) if (pos[y] > s) { by[pos[y] - s] = {s, pos[y]}; I.k[s + 1]++; I.k[pos[y] + 1]--; }
  for (int g = 1; g <= m; g++) I.k[g] += I.k[g - 1];
  vector<int> lo(m + 1, 0), hi(m + 1, m); for (int j = 1; j < m; j++) { lo[j] = max(lo[j - 1], by[m - j].first + 1); hi[j] = min(hi[j - 1], by[m - j].second); }
  I.port.assign(m, 0); I.sg.assign(m + 1, 0);
  for (int g = 0; g <= m; g++) { int kk = I.k[g]; if (kk >= m || g < lo[kk] || g > hi[kk]) continue; I.sg[g] = 1; int d = m - kk;
    if (g - d >= 0) I.port[g - d] = 1; if (g + d - 1 < m) I.port[g + d - 1] = 1; } }
static bool stateRule(const string& key, int val, const LineInfo& I);
static bool isStateRule(const string& k) { static set<string> S = {"M","P1","Pall","Pge","Pfrac","any","W","E","BIG","BIGM"}; return S.count(k); }
#include "staterules.h"
static Rule makeRule(const string& spec, const RuleCtx& C) {
  string rest; vector<pair<string,int>> st; stringstream ss(spec); string it; bool lastSingle = false; vector<string> mvr;
  while (getline(ss, it, ',')) { string key = it; int val = 0; size_t eq = it.find('='); if (eq != string::npos) { key = it.substr(0, eq); if (isStateRule(key)) val = stoi(it.substr(eq + 1)); }
    if (key == "lastsingle") { lastSingle = true; continue; }   // the last move is a single insert
    if (key == "asc" || key == "desc" || key == "clean" || key == "startcen" || key == "startleaf" || key == "startinner") { mvr.push_back(key); continue; }
    if (isStateRule(key)) st.push_back({key, val}); else rest += (rest.empty() ? "" : ",") + it; }
  Rule R = makeRule0(rest, C); if (lastSingle) { int nn = C.n; R.preds.push_back([nn](const MoveInfo& m) { return m.mAfter < nn || m.nv == 1; }); }
  for (auto& q : mvr) { static RuleCtx D; D = C; buildSub(D); R.names.push_back(q); auto br = [](int p, int c) { auto& N = (*D.A)[p]; for (size_t i = 0; i < N.size(); i++) if (N[i] == c) return SUBSZ[p][i]; return -1; };
    if (q == "asc" || q == "desc") { bool up = q == "asc"; R.preds.push_back([up, br](const MoveInfo& m) { const vector<int>& P = *m.posAfter; for (int t = 0; t < m.nv; t++) { int b = br(m.par[t], m.v[t]); auto& N = (*D.A)[m.par[t]]; for (size_t i = 0; i < N.size(); i++) if (P[N[i]] < 0 && (up ? SUBSZ[m.par[t]][i] < b : SUBSZ[m.par[t]][i] > b)) return false; } return true; }); }
    else if (q == "clean") R.preds.push_back([](const MoveInfo& m) { const vector<int>& P = *m.posAfter; int M = m.mAfter; auto dem = [&](int v) { int d = 0; auto& N = (*D.A)[v]; for (size_t i = 0; i < N.size(); i++) if (P[N[i]] < 0) d += SUBSZ[v][i]; return d; };
        for (int t = 0; t < m.nv; t++) if (P[m.v[t]] == 0 || P[m.v[t]] == M - 1) { int a = dem(m.v[t]), b = dem(m.par[t]); if (a > b && b > 0) return false; } return true; });
    else R.startPreds.push_back([q](int u, int v) { if (D.n < 4) return true; bool lf = (*D.A)[u].size() == 1 || (*D.A)[v].size() == 1; if (q == "startleaf") return lf; if (q == "startinner") return !lf || true;
        for (int x : {u, v}) { int mx = 0; for (int s : SUBSZ[x]) mx = max(mx, s); if (2 * mx <= D.n) return true; } return false; }); }
  if (st.empty()) return R;
  static RuleCtx CC; CC = C; buildSub(CC); for (auto& x : st) R.names.push_back(x.first);
  auto test = [st](const vector<int>& pos, int m) { if (m == CC.n) return true; static LineInfo I; lineInfo(CC, pos, m, I, true); for (auto& x : st) if (!stateRule(x.first, x.second, I)) return false; return true; };
  R.preds.push_back([test](const MoveInfo& mi) { return test(*mi.posAfter, mi.mAfter); });
  R.startPreds.push_back([test](int u, int v) { vector<int> pos(CC.n, -1); pos[u] = 0; pos[v] = 1; return test(pos, 2); });
  return R; }
