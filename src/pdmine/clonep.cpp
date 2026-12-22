// clonep.cpp [t]: reads "TREE x FOUND slots" (v outermost, slots in bracket order).  w = the node (not v) with most leaves.  For each P line and each clean set D of 1 to 4 leaves of w: is the line with D doubled again a P line?
// Prints per tree: TREE P-lines, number of lines with such a D of size 1, 2, 3, 4, and one line with its smallest D ("| nodes").  With an argument every success is doubled four more times and each result tested from the definition.
#include <cstdio>
#include <iostream>
#include <map>
#include <sstream>
#include <string>
#include <vector>
#include <algorithm>
using namespace std;
typedef vector<int> V;
struct T { int m; V par, s; };
static T parse(const string& t) { T r; V st; r.m = 0; for (char c : t) if (c == '(') { r.par.push_back(st.empty() ? -1 : st.back()); st.push_back(r.m++); } else st.pop_back(); return r; }
static bool rest(const T& t, int y, int z) { int m = t.m - 1 - (z >= 0); vector<char> a(t.m), b(t.m); for (int u = 0; u < t.m; u++) if (u != y && u != z) { auto f = [&](int k) { int p = t.s[k]; return p - (t.s[y] < p) - (z >= 0 && t.s[z] < p); }; int p = f(u); if (p >= m || a[p]++) return false; if (u) { int L = abs(p - f(t.par[u])); if (b[L]++) return false; } } return true; }
static string can(const T& t, const vector<V>& K, int u, int mark) { if (u == mark) return "*"; vector<string> c; for (int k : K[u]) c.push_back(can(t, K, k, mark)); sort(c.begin(), c.end()); string r = "("; for (auto& x : c) r += x; return r + ")"; }
static bool isP(const T& t) { vector<V> K(t.m); for (int u = 1; u < t.m; u++) K[t.par[u]].push_back(u); V lf; for (int u = 1; u < t.m; u++) if (K[u].empty()) lf.push_back(u); map<string, bool> ok; vector<string> c(t.m); vector<char> one(t.m); for (int y : lf) { c[y] = can(t, K, 0, y); one[y] = rest(t, y, -1); ok[c[y]] = ok[c[y]] || one[y]; }
  for (int y : lf) for (int z : lf) if (z < y && !one[y] && !one[z] && !(ok[c[y]] && ok[c[z]]) && rest(t, y, z)) ok[c[y]] = ok[c[z]] = true; for (auto& x : ok) if (!x.second) return false; return true; }
static bool graceful(const T& t) { V a(t.m), b(t.m); for (int u = 0; u < t.m; u++) { if (t.s[u] < 0 || t.s[u] >= t.m || a[t.s[u]]++) return false; if (u && b[abs(t.s[u] - t.s[t.par[u]])]++) return false; } return true; }
static bool clean(const T& t, const V& D) { V e(t.m); for (int u = 1; u < t.m; u++) e[abs(t.s[u] - t.s[t.par[u]])] = u; int r = 0; for (int L = 1; L < t.m; L++) { int u = e[L], x = min(t.s[u], t.s[t.par[u]]), c = 0; bool h = false; for (int d : D) { c += t.s[d] > x && t.s[d] < x + L; h |= d == u; } if (c != r) return false; r += h; } return true; }
static T twice(const T& t, const V& D) { T r = t; for (int u = 0; u < t.m; u++) for (int d : D) r.s[u] += t.s[d] < t.s[u]; for (int d : D) { r.par.push_back(t.par[d]); r.s.push_back(r.s[d] + 1); r.m++; } return r; }
struct R { long n, k[5]; string ex; int best; };
int main(int c, char**) { string l; map<string, R> q; long tested = 0, bad = 0; while (getline(cin, l)) { istringstream in(l); string s, x, f; in >> s >> x >> f; if (f != "FOUND") continue; T t = parse(s); t.s.resize(t.m); for (int& p : t.s) in >> p; if (!graceful(t) || t.s[0] || !isP(t)) { puts("BAD INPUT"); continue; } auto it = q.find(s); if (it == q.end()) it = q.insert({s, R{0, {0, 0, 0, 0, 0}, "", 9}}).first; R& r = it->second; r.n++;
    V kids(t.m), nl(t.m); for (int u = 1; u < t.m; u++) kids[t.par[u]]++; for (int u = 1; u < t.m; u++) if (!kids[u]) nl[t.par[u]]++; int w = 1; for (int u = 1; u < t.m; u++) if (nl[u] > nl[w]) w = u; V L; for (int u = 1; u < t.m; u++) if (!kids[u] && t.par[u] == w) L.push_back(u); bool got[5] = {0};
    for (int M = 1; M < 1 << L.size(); M++) { int k = __builtin_popcount(M); if (k > 4 || got[k]) continue; V D; for (size_t i = 0; i < L.size(); i++) if (M >> i & 1) D.push_back(L[i]); if (!clean(t, D)) continue; T a = twice(t, D); if (!graceful(a)) { bad++; continue; } if (!isP(a)) continue; got[k] = true; if (k < r.best) { r.best = k; ostringstream o; o << l.substr(l.find("FOUND") + 5) << " |"; for (int d : D) o << ' ' << d; r.ex = o.str(); }
      if (c > 1) for (int i = 0; i < 4; i++) { a = twice(a, D); tested++; if (!graceful(a) || !isP(a)) { bad++; break; } } } for (int k = 1; k < 5; k++) r.k[k] += got[k]; }
  for (auto& p : q) printf("%s %ld  %ld %ld %ld %ld %s\n", p.first.c_str(), p.second.n, p.second.k[1], p.second.k[2], p.second.k[3], p.second.k[4], p.second.ex.c_str()); if (c > 1) fprintf(stderr, "further doublings tested %ld, bad %ld\n", tested, bad); }
