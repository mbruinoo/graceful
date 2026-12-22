// cleanp.cpp [J]: reads lines "TREE x FOUND slots" (nested brackets, v outermost, slots in bracket order).  A line is CLEAN P for the hub w = the node (not v) with most leaves if
//  every leaf class (symmetries fixing v) has a clean single, or a clean pair {y, z} neither of which is a clean single, with y in the class, and w has such a set made of its own leaves.
// Prints per tree: TREE lines clean-P-lines and one clean P line.  With an argument: checks the claim by brute force too: each clean P line is cloned at w three times and every blow-up is tested graceful and clean P again.
#include <cstdio>
#include <iostream>
#include <map>
#include <sstream>
#include <string>
#include <vector>
#include <algorithm>
using namespace std;
struct T { int m; vector<int> par, s; };                    // node -> parent, node -> slot
static T parse(const string& t) { T r; vector<int> st; r.m = 0; for (char c : t) if (c == '(') { r.par.push_back(st.empty() ? -1 : st.back()); st.push_back(r.m++); } else st.pop_back(); return r; }
static string can(const T& t, const vector<vector<int>>& K, int u, int mark) { if (u == mark) return "*"; vector<string> c; for (int k : K[u]) c.push_back(can(t, K, k, mark)); sort(c.begin(), c.end()); string r = "("; for (auto& x : c) r += x; return r + ")"; }
static bool graceful(const T& t) { vector<int> a(t.m), b(t.m); for (int u = 0; u < t.m; u++) { if (t.s[u] < 0 || t.s[u] >= t.m || a[t.s[u]]++) return false; if (u && b[abs(t.s[u] - t.s[t.par[u]])]++) return false; } return true; }
static bool clean(const T& t, const vector<int>& len2, const vector<int>& D) { int r = 0; for (int L = 1; L < t.m; L++) { int e = len2[L], x = min(t.s[e], t.s[t.par[e]]), y = x + L, c = 0; bool hit = false; for (int d : D) { c += t.s[d] > x && t.s[d] < y; hit |= d == e || d == t.par[e]; } if (c != r) return false; r += hit; } return true; }
static bool cp(const T& t, vector<int>& own) { vector<vector<int>> K(t.m); for (int u = 1; u < t.m; u++) K[t.par[u]].push_back(u); vector<int> lf, len2(t.m); for (int u = 1; u < t.m; u++) { if (K[u].empty()) lf.push_back(u); len2[abs(t.s[u] - t.s[t.par[u]])] = u; }
  vector<int> nl(t.m); int w = 1; for (int y : lf) nl[t.par[y]]++; for (int u = 1; u < t.m; u++) if (nl[u] > nl[w]) w = u;
  map<string, bool> ok; vector<string> cls(t.m); vector<char> one(t.m); for (int y : lf) { cls[y] = can(t, K, 0, y); if ((one[y] = clean(t, len2, {y}))) ok[cls[y]] = true; else ok[cls[y]]; } own.clear();
  for (int y : lf) if (one[y] && t.par[y] == w) own = {y};
  for (size_t i = 0; i < lf.size(); i++) for (size_t j = 0; j < i; j++) { int y = lf[i], z = lf[j]; if (one[y] || one[z]) continue; bool o = t.par[y] == w && t.par[z] == w; if (ok[cls[y]] && ok[cls[z]] && !(o && own.empty())) continue; if (clean(t, len2, {y, z})) { ok[cls[y]] = ok[cls[z]] = true; if (o && own.empty()) own = {y, z}; } }
  if (own.empty()) return false; for (auto& c : ok) if (!c.second) return false; return true; }
static T twice(const T& t, const vector<int>& D) { T r = t; for (int u = 0; u < t.m; u++) for (int d : D) r.s[u] += t.s[d] < t.s[u]; for (int d : D) { r.par.push_back(t.par[d]); r.s.push_back(r.s[d] + 1); r.m++; } return r; }
int main(int c, char**) { string l; map<string, pair<long, long>> n; map<string, string> ex; long bad = 0, tested = 0; while (getline(cin, l)) { istringstream in(l); string t, x, f; in >> t >> x >> f; if (f != "FOUND") continue; T a = parse(t); a.s.resize(a.m); for (int& v : a.s) in >> v; auto& q = n[t]; q.first++; vector<int> o; if (!graceful(a) || a.s[0]) { puts("BAD INPUT"); continue; } if (!cp(a, o)) continue; q.second++; if (ex[t].empty()) ex[t] = l.substr(l.find("FOUND") + 5);
    if (c > 1) for (int k = 0; k < 3; k++) { a = twice(a, o); tested++; if (!graceful(a) || !cp(a, o)) { bad++; break; } } }
  for (auto& p : n) printf("%s %ld %ld%s\n", p.first.c_str(), p.second.first, p.second.second, ex[p.first].c_str()); if (c > 1) fprintf(stderr, "clonings tested %ld, bad %ld\n", tested, bad); }
