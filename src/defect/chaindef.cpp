// Least defect of a completion of a partial line from a build chain (insert semantics: the missing dots go into any
// gaps, the old dots keep their order). Reads the tree list (one "a-b a-b ..." per line, tag tI = line I) and the
// rows printed by ../endgame/eg.cpp --classify (fields r=, live=, line=).
// usage: ./chaindef trees.txt RMAX < rows
#include <bits/stdc++.h>
using namespace std;
int n; vector<vector<int>> adj; int pos[40], cnt[40];
int budget, best;
vector<int> oldv, miss;
void rec(int s, int oi, int mi, int placedEdges, vector<char>& usedMiss) {
  if (best <= budget) return;
  int present = 0; for (int d = 1; d < n; d++) if (cnt[d]) present++;
  int lb = (n - 1 - present) - (n - 1 - placedEdges); if (lb > budget) return;
  if (s == n) { int def = n - 1 - present; if (def < best) best = def; return; }
  auto put = [&](int v) { int add = 0; for (int w : adj[v]) if (pos[w] >= 0) { cnt[s - pos[w]]++; add++; } pos[v] = s; return add; };
  auto unput = [&](int v) { pos[v] = -1; for (int w : adj[v]) if (pos[w] >= 0) cnt[s - pos[w]]--; };
  int remOld = oldv.size() - oi, remMiss = miss.size() - mi;
  if (remOld > 0) { int v = oldv[oi]; int a = put(v); rec(s + 1, oi + 1, mi, placedEdges + a, usedMiss); unput(v); }
  if (remMiss > 0) for (size_t k = 0; k < miss.size(); k++) if (!usedMiss[k]) {
    usedMiss[k] = 1; int v = miss[k]; int a = put(v); rec(s + 1, oi, mi + 1, placedEdges + a, usedMiss); unput(v); usedMiss[k] = 0; if (best <= budget) return; }
}
int main(int argc, char** argv) {
  vector<vector<pair<int,int>>> trees; { ifstream f(argv[1]); string l; while (getline(f, l)) { vector<pair<int,int>> E; stringstream ss(l); string t;
      while (ss >> t) { auto p = t.find('-'); E.push_back({stoi(t.substr(0, p)), stoi(t.substr(p + 1))}); } trees.push_back(E); } }
  int RMAX = atoi(argv[2]);
  map<tuple<int,int,int>, long long> H;   // (r, live, d) -> lines
  string l; long long done = 0;
  while (getline(cin, l)) {
    if (l.rfind("tag=t", 0) != 0) continue;
    int tag = stoi(l.substr(5, l.find('\t') - 5));
    auto field = [&](const string& k) { auto p = l.find("\t" + k + "="); auto q = l.find('\t', p + 1); return l.substr(p + k.size() + 2, q == string::npos ? string::npos : q - p - k.size() - 2); };
    int r = stoi(field("r")), live = stoi(field("live")); if (r > RMAX || r < 1) continue;
    auto& E = trees[tag]; n = E.size() + 1; adj.assign(n, {}); for (auto& e : E) { adj[e.first].push_back(e.second); adj[e.second].push_back(e.first); }
    oldv.clear(); { stringstream ss(field("line")); int v; while (ss >> v) oldv.push_back(v); }
    vector<char> in(n, 0); for (int v : oldv) in[v] = 1; miss.clear(); for (int v = 0; v < n; v++) if (!in[v]) miss.push_back(v);
    for (int v = 0; v < n; v++) pos[v] = -1; for (int d = 0; d < 40; d++) cnt[d] = 0;
    int d; for (budget = 0; ; budget++) { best = 1 << 20; vector<char> um(miss.size(), 0); rec(0, 0, 0, 0, um); if (best <= budget) { d = best; break; } }
    H[{r, live, d}]++; done++;
    if (d >= 2) { printf("defect-%d completion only: tree", d); for (auto& e : E) printf(" %d-%d", e.first, e.second); printf(" | line (dots by slot)"); for (int v : oldv) printf(" %d", v); printf(" | r=%d live=%d\n", r, live); }
  }
  printf("rows %lld\n r | live | least defect of a completion : lines\n", done);
  for (auto& kv : H) printf(" %d | %d | %d : %lld\n", get<0>(kv.first), get<1>(kv.first), get<2>(kv.first), kv.second);
}
