// cpb.cpp: CP(b) for b = 3..7 at once.  Reads "TREE x FOUND slots" for ALL P lines of each tree (or some: then "miss" only means not found).  hub = node (v included) with at least b leaf neighbours.
// A line serves CP(b) if one can pick for every hub a clean D of 1 or 2 of its own leaves so that the line with all D's doubled at once is a P line, classes taken under symmetries that fix v and every hub.
// Prints: TREE lines then for b = 3..7 the number of lines that serve (counting stops at 1).
#include <cstdio>
#include <iostream>
#include <sstream>
#include <string>
#include <cstring>
#include <map>
#include <unordered_map>
#include <vector>
#include <algorithm>
using namespace std;
typedef vector<int> V;
struct T { int m; V par, s, cls, in; };                    // cls: class of a leaf, -1 for others; copies inherit it
static T parse(const string& t) { T r; V st; r.m = 0; for (char c : t) if (c == '(') { r.par.push_back(st.empty() ? -1 : st.back()); st.push_back(r.m++); } else st.pop_back(); return r; }
static bool rest(const T& t, int y, int z) { unsigned long b = 0; int sy = t.s[y], sz = z >= 0 ? t.s[z] : 99; for (int u = 1; u < t.m; u++) if (u != y && u != z) { int p = t.s[u], q = t.s[t.par[u]]; p -= (sy < p) + (sz < p); q -= (sy < q) + (sz < q); unsigned long B = 1ul << abs(p - q); if (b & B) return false; b |= B; } return true; }
static string can(const vector<V>& K, int u, int mark, const V& hub) { if (u == mark) return "*"; vector<string> c; for (int k : K[u]) c.push_back(can(K, k, mark, hub)); sort(c.begin(), c.end()); string r = hub[u] ? "[" + to_string(u) : "("; for (auto& x : c) r += x; return r + ")"; }
// in[y]: y is in a doubled set D.  Such a leaf serves its own class (D stays clean) and is not used in any other pair.
static bool isP(const T& t, int nc) { V ok(nc), one(t.m); int left = nc; for (int y = 1; y < t.m; y++) if (t.cls[y] >= 0) { one[y] = rest(t, y, -1); if ((one[y] || t.in[y]) && !ok[t.cls[y]]) ok[t.cls[y]] = 1, left--; } if (!left) return true;
  for (int y = 1; y < t.m; y++) if (t.cls[y] >= 0 && !one[y] && !ok[t.cls[y]]) { for (int z = 1; z < t.m; z++) if (z != y && t.cls[z] >= 0 && !t.in[z] && !one[z] && rest(t, y, z)) { left--; ok[t.cls[y]] = 1; break; } } return !left; }
static bool clean(const T& t, const V& e, int a, int b) { int r = 0; for (int L = 1; L < t.m; L++) { int u = e[L], x = min(t.s[u], t.s[t.par[u]]), c = (t.s[a] > x && t.s[a] < x + L) + (b >= 0 && t.s[b] > x && t.s[b] < x + L); if (c != r) return false; r += u == a || u == b; } return true; }
static T twice(const T& t, const V& D) { T r = t; for (int u = 0; u < t.m; u++) for (int d : D) r.s[u] += t.s[d] < t.s[u]; for (int d : D) { r.par.push_back(t.par[d]); r.s.push_back(r.s[d] + 1); r.cls.push_back(t.cls[d]); r.in.push_back(1); r.in[d] = 1; r.m++; } return r; }
struct I { T t; vector<V> K; V hub[8], cls[8]; int nc[8]; long n; bool got[8]; };
static bool pick(const T& t, const vector<vector<V>>& opt, size_t i, V& D, int nc) { if (i == opt.size()) return isP(twice(t, D), nc); for (auto& o : opt[i]) { size_t k = D.size(); D.insert(D.end(), o.begin(), o.end()); if (pick(t, opt, i + 1, D, nc)) return true; D.resize(k); } return false; }
int main() { static char l[4096]; unordered_map<string, I> Q; while (fgets(l, sizeof l, stdin)) { char* f = strstr(l, "FOUND"); if (!f) continue; string s(l, strchr(l, ' ') - l); auto it = Q.find(s); if (it == Q.end()) { I x; x.n = 0; x.t = parse(s); int m = x.t.m; x.K.resize(m); V nl(m); for (int u = 1; u < m; u++) x.K[x.t.par[u]].push_back(u); for (int u = 1; u < m; u++) if (x.K[u].empty()) nl[x.t.par[u]]++;
        for (int b = 3; b < 8; b++) { x.got[b] = false; x.hub[b].assign(m, 0); for (int u = 0; u < m; u++) x.hub[b][u] = nl[u] >= b; map<string, int> id; x.cls[b].assign(m, -1); for (int u = 1; u < m; u++) if (x.K[u].empty()) x.cls[b][u] = id.insert({can(x.K, 0, u, x.hub[b]), (int)id.size()}).first->second; x.nc[b] = id.size(); } it = Q.insert({s, x}).first; }
    I& x = it->second; x.n++; bool all = true; for (int b = 3; b < 8; b++) all &= x.got[b]; if (all) continue; T t = x.t; t.s.resize(t.m); char* p = f + 5; for (int& a : t.s) a = strtol(p, &p, 10); V e(t.m); for (int u = 1; u < t.m; u++) e[abs(t.s[u] - t.s[t.par[u]])] = u;
    for (int b = 3; b < 8; b++) if (!x.got[b]) { vector<vector<V>> opt; bool dead = false; for (int w = 0; w < t.m && !dead; w++) if (x.hub[b][w]) { vector<V> o; V L; for (int k : x.K[w]) if (x.K[k].empty()) L.push_back(k); for (int a : L) if (clean(t, e, a, -1)) o.push_back({a}); for (int a : L) for (int c : L) if (c < a && clean(t, e, a, c)) o.push_back({a, c}); dead = o.empty(); opt.push_back(o); } if (dead) continue; t.cls = x.cls[b]; t.in.assign(t.m, 0); V D; x.got[b] = pick(t, opt, 0, D, x.nc[b]); } }
  for (auto& q : Q) { printf("%s %ld ", q.first.c_str(), q.second.n); for (int b = 3; b < 8; b++) printf(" %d", q.second.got[b]); puts(""); } }
