// Section 8 of the text: can a caterpillar A (any node x), or a lobster A (x = its last spine node), hang by the edge xy in one of the trees
// Lapierre and McGuinness 2015 label outright? Every word of n nodes, every connected S of at most 4 nodes (also empty). Prints what is left.
// usage: common cat|lob N1 N2
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <set>
#include <string>
#include <vector>
using namespace std;
vector<vector<int>> g; vector<int> sp; long nw, kept; string first; bool lob;
bool level(const vector<int>& S, int x) {                      // all leaves of A outside S, x aside, equally far from S (from x if S is empty)
  int n = g.size(); vector<int> d(n, -1), q; for (int v : S) d[v] = 0, q.push_back(v); if (S.empty()) d[x] = 0, q.push_back(x);
  int D = -1; for (size_t i = 0; i < q.size(); i++) { int v = q[i]; if (g[v].size() == 1 && v != x && d[v] > 0) { if (D >= 0 && D != d[v]) return false; D = d[v]; }
    for (int u : g[v]) if (d[u] < 0) d[u] = d[v] + 1, q.push_back(u); }
  return true; }
bool fits(const vector<int>& S, int x) {                       // edges at S inside and outside H; y in H (ext = 1) or not
  bool in = false; for (int v : S) in |= v == x;
  for (int ext = 0; ext <= in; ext++) { bool a = true, b = true; int one = 0;
    for (int v : S) { int h = v == x ? ext : 0, all = g[v].size() + (v == x); for (int u : g[v]) for (int t : S) h += u == t; int o = all - h;
      if (o < 1) a = false; if (o == 1) one++; if (h >= 2 && o < 2 * (h - 1)) b = false; }
    if ((a && one <= 1) || b) return true; }
  return false; }
void test(const vector<int>& w) {
  g.clear(); sp.clear(); auto add = [&](int p) { g.push_back({}); int v = g.size() - 1; if (p >= 0) g[p].push_back(v), g[v].push_back(p); return v; };
  for (int c : w) { int s = add(sp.empty() ? -1 : sp.back()); sp.push_back(s); for (int j = 0; j < c; j++) s = add(s); }
  nw++; set<vector<int>> all{{}}, cur; int n = g.size(); for (int v = 0; v < n; v++) cur.insert({v});
  for (int k = 1; k <= 4; k++) { all.insert(cur.begin(), cur.end()); set<vector<int>> nx; if (k < 4) for (auto& S : cur) for (int v : S) for (int u : g[v]) { set<int> T(S.begin(), S.end()); if (T.insert(u).second) nx.insert(vector<int>(T.begin(), T.end())); } cur = nx; }
  for (int x = lob ? sp.back() : 0; x < (lob ? sp.back() + 1 : n); x++) for (auto& S : all) if (level(S, x) && fits(S, x)) { kept++; string t; for (int c : w) t += char('0' + c); if (first.find(t) == string::npos) first += " " + t; break; } }
void rec(vector<int>& w, int m, int n) { if (m == n) { test(w); return; } int k = w.size();
  for (int c = 0; c < (lob ? 3 : 2); c++) if (m + c < n && !(c == 0 && k > 1 && !w[k - 1] && !w[k - 2])) { w.push_back(c); rec(w, m + c + 1, n); w.pop_back(); } }
int main(int, char** v) { lob = !strcmp(v[1], "lob"); for (int n = atoi(v[2]); n <= atoi(v[3]); n++) { nw = kept = 0; first = ""; vector<int> w; rec(w, 0, n);
  printf("%s %d nodes: %ld words, (word, x) not excluded: %ld%s\n", v[1], n, nw, kept, first.substr(0, 90).c_str()); fflush(stdout); } }
