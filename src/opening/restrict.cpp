// restrict.cpp: for every opening row (subtree S, line L) of an op output file, is L (up to mirror) the order-restriction
// to S of (a) some graceful labelling of T ("ext"), (b) some growth placement of T ("grow", README §3/§8: edges of
// length >= k connected for every k), (c) some growth placement whose unused labels never form more than R runs
// (README §11), R = 1, 2, 3 ("run1", "run2", "run3")?  Also, per vertex: anchor (label 0 or n-1 at the root of a growth
// placement, README §8) -- printed on the T line.
// usage: ./restrict < opfile > rows   (prints the T line with "anchors v v ..." appended, and per O row: "R tag s live line ext grow run1 run2 run3")
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64;
int n; vector<vector<int>> adj; vector<pair<int,int>> E; int lab[40], at[40]; vector<vector<char>> isE;
vector<u64> masks; vector<unordered_map<u64,int>> seen; unordered_map<u64,int> maskIdx; u64 Z1[64][64];
long NL = 0; vector<char> anchor;
int flagsOf() {   // growth? max runs
  // growth: edges of length >= k form a connected set containing the top edge, for every k (Theorem 7: equivalent to a
  // heap form). Check incrementally: process lengths n-1..1; each new edge must touch an already-used vertex.
  vector<int> byLen(n, -1); for (int j = 0; j < (int)E.size(); j++) byLen[abs(lab[E[j].first] - lab[E[j].second])] = j;
  vector<char> used(n, 0); int a = E[byLen[n - 1]].first, b = E[byLen[n - 1]].second; used[a] = used[b] = 1; bool grow = true; int maxRuns = 0;
  vector<char> ul(n, 0); ul[lab[a]] = ul[lab[b]] = 1;
  auto runs = [&]() { int r = 0; for (int x = 0; x < n; x++) if (!ul[x] && (x == 0 || ul[x - 1])) r++; return r; };
  maxRuns = runs();
  for (int k = n - 2; k >= 1; k--) { auto& e = E[byLen[k]]; int u = e.first, w = e.second;
    if (used[u] == used[w]) { grow = false; break; } used[u] = used[w] = 1; ul[lab[u]] = ul[lab[w]] = 1; maxRuns = max(maxRuns, runs()); }
  if (!grow) return 1;
  int f = 1 | 2; if (maxRuns <= 1) f |= 4; if (maxRuns <= 2) f |= 8; if (maxRuns <= 3) f |= 16;
  return f; }
void record() { NL++; int f = flagsOf();
  if (f & 2) { for (int v = 0; v < n; v++) if (lab[v] == 0 || lab[v] == n - 1) { // root of a growth placement = an end of the top edge
      anchor[v] = 1; } }
  for (size_t i = 0; i < masks.size(); i++) { u64 m = masks[i]; u64 h1 = 0, h2 = 0; int s = __builtin_popcountll(m), c = 0;
    for (int x = 0; x < n; x++) { int v = at[x]; if (m >> v & 1) { h1 ^= Z1[c][v]; h2 ^= Z1[s - 1 - c][v]; c++; } }
    u64 h = min(h1, h2); seen[i][h] |= f; } }
// enumerate graceful labellings: lengths k = n-1 .. 1, choose label pair (a, a+k)
void dfs(int k) {
  if (k == 0) { record(); return; }
  for (int a = 0; a + k < n; a++) { int b = a + k; int u = at[a], w = at[b];
    if (u >= 0 && w >= 0) { if (isE[u][w]) dfs(k - 1); continue; }   // the edge u-w gets length k (unique: lengths distinct)
    if (u >= 0) { for (int y : adj[u]) if (lab[y] < 0) { lab[y] = b; at[b] = y; dfs(k - 1); lab[y] = -1; at[b] = -1; } continue; }
    if (w >= 0) { for (int y : adj[w]) if (lab[y] < 0) { lab[y] = a; at[a] = y; dfs(k - 1); lab[y] = -1; at[a] = -1; } continue; }
    for (auto& e : E) for (int o = 0; o < 2; o++) { int x = o ? e.second : e.first, y = o ? e.first : e.second; if (lab[x] >= 0 || lab[y] >= 0) continue;
      lab[x] = a; at[a] = x; lab[y] = b; at[b] = y; dfs(k - 1); lab[x] = lab[y] = -1; at[a] = at[b] = -1; } } }
// NOTE: a labelling is counted once per way the lengths are realised; lengths are distinct, so each labelling once.
int main() {
  mt19937_64 rng(7); for (auto& r : Z1) for (auto& x : r) x = rng();
  string line; string Tline; vector<pair<string, vector<int>>> rows; vector<string> rowhead;
  auto flush = [&]() {
    if (Tline.empty()) return;
    masks.clear(); maskIdx.clear();
    for (auto& r : rows) { u64 m = 0; for (int v : r.second) m |= 1ULL << v; if (!maskIdx.count(m)) { maskIdx[m] = masks.size(); masks.push_back(m); } }
    seen.assign(masks.size(), {}); anchor.assign(n, 0);
    for (int v = 0; v < n; v++) lab[v] = -1; for (int x = 0; x < n; x++) at[x] = -1; NL = 0;
    // top edge: labels 0 and n-1 on some edge; mirror symmetry: fix the orientation by labelling e.first 0 ... no, enumerate all
    dfs(n - 1);
    printf("%s labellings %ld anchors", Tline.c_str(), NL); for (int v = 0; v < n; v++) if (anchor[v]) printf(" %d", v); printf("\n");
    for (size_t i = 0; i < rows.size(); i++) { auto& r = rows[i]; u64 m = 0; for (int v : r.second) m |= 1ULL << v; int s = r.second.size();
      u64 h1 = 0, h2 = 0; for (int c = 0; c < s; c++) { h1 ^= Z1[c][r.second[c]]; h2 ^= Z1[s - 1 - c][r.second[c]]; }
      auto& S = seen[maskIdx[m]]; auto it = S.find(min(h1, h2)); int f = it == S.end() ? 0 : it->second;
      printf("R %s ext %d grow %d run1 %d run2 %d run3 %d\n", rowhead[i].c_str(), f & 1, (f >> 1) & 1, (f >> 2) & 1, (f >> 3) & 1, (f >> 4) & 1); }
    rows.clear(); rowhead.clear(); Tline.clear(); };
  while (getline(cin, line)) { stringstream ss(line); string k; ss >> k;
    if (k == "T") { flush(); Tline = line; string tag; ss >> tag >> n; adj.assign(n, {}); E.clear(); isE.assign(n, vector<char>(n, 0)); string e;
      while (ss >> e) { auto p = e.find('-'); if (p == string::npos) break; int a = stoi(e.substr(0, p)), b = stoi(e.substr(p + 1)); adj[a].push_back(b); adj[b].push_back(a); E.push_back({a, b}); isE[a][b] = isE[b][a] = 1; } }
    else if (k == "O") { string tag, sl; int s, live; ss >> tag >> s >> live >> sl; vector<int> L; for (char& c : sl) if (c == ',') c = ' '; stringstream q(sl); int v; while (q >> v) L.push_back(v);
      rows.push_back({tag, L}); rowhead.push_back(line.substr(2)); } }
  flush(); }
