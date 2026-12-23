// request LIMIT TRIES < "w v t P Q J" : an alpha-labelling of the caterpillar w with node v on place t, first spine node on a place >= J (P=1) or < side-J (P=2), last spine node likewise (Q).
// Answer: the request, then the places of all nodes (spine, then leaves), or "none" (search complete) / "open".
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef vector<int> V;
struct S { int n, L, f[2]; vector<V> ad; V cls, pos, lo, hi, un, par; V row[2]; vector<char> used; long lim, nodes; bool cut; mt19937 r;
  bool ok(int u, int p, int extra) { int T[4], k = 0; for (int x : ad[u]) if (pos[x] >= 0) { int q = pos[x] + p; if (used[q]) return false; for (int i = 0; i < k; i++) if (T[i] == q) return false; T[k++] = q; } return true; }
  bool put(int u, int p) { if (p < lo[u] || p > hi[u] || (par[u] >= 0 && (p & 1) != par[u]) || !ok(u, p, 0)) return false; pos[u] = p; row[cls[u]][p] = u; for (int x : ad[u]) { un[x]--; if (pos[x] >= 0) used[pos[x] + p] = 1; } return true; }
  void rem(int u) { int p = pos[u]; pos[u] = -1; row[cls[u]][p] = -1; for (int x : ad[u]) { un[x]++; if (pos[x] >= 0) used[pos[x] + p] = 0; } }
  bool rec(int s) { if (++nodes > lim) { cut = true; return false; } while (s < n - 1 && used[s]) s++; if (s == n - 1) return true;
    struct C { int u, p, z, q, k; }; vector<C> c; for (int i = max(0, s - f[1] + 1); i <= min(s, f[0] - 1); i++) { int j = s - i, x = row[0][i], y = row[1][j]; if (x >= 0 && y >= 0) continue; if (x >= 0 || y >= 0) { int a = x >= 0 ? x : y, p = x >= 0 ? j : i; if (un[a]) for (int u : ad[a]) if (pos[u] < 0) c.push_back({u, p, -1, 0, (int)(r() % 64)}); }
      else for (int u = 0; u < n; u++) if (!cls[u] && pos[u] < 0) for (int z : ad[u]) if (pos[z] < 0) c.push_back({u, i, z, j, (int)(r() % 64) + 40}); }
    sort(c.begin(), c.end(), [](const C& a, const C& b) { return a.k < b.k; });
    for (auto& e : c) { if (!put(e.u, e.p)) continue; if (e.z < 0) { if (rec(s + 1)) return true; } else if (put(e.z, e.q)) { if (rec(s + 1)) return true; rem(e.z); } rem(e.u); if (cut) return false; } return false; }
  int run(const string& w, int v, int t, int P, int Q, int J, long limit, int tries, unsigned seed, int pl = -1, int pr = -1) { L = w.size(); ad.assign(L, {}); cls.clear(); for (int i = 0; i < L; i++) cls.push_back(i & 1); for (int i = 0; i + 1 < L; i++) ad[i].push_back(i + 1), ad[i + 1].push_back(i); for (int i = 0; i < L; i++) if (w[i] == '1') { int k = ad.size(); ad.push_back({i}); ad[i].push_back(k); cls.push_back(!(i & 1)); }
    n = ad.size(); f[0] = count(cls.begin(), cls.end(), 0); f[1] = n - f[0]; r.seed(seed); for (int T = 0; T < tries; T++) { pos.assign(n, -1); row[0].assign(f[0], -1); row[1].assign(f[1], -1); used.assign(2 * n, 0); un.resize(n); for (int i = 0; i < n; i++) un[i] = ad[i].size(); lo.assign(n, 0); par.assign(n, -1); par[0] = pl; if (pr >= 0) par[L - 1] = pr; hi.resize(n); for (int i = 0; i < n; i++) hi[i] = f[cls[i]] - 1;
      auto win = [&](int u, int c) { if (c == 1) lo[u] = J; if (c == 2) hi[u] -= J; }; win(0, P); win(L - 1, Q); lim = limit; nodes = 0; cut = false; if (!put(v, t)) return 0; if (rec(0)) return 1; if (!cut) return 0; } return -1; } };
int main(int c, char** a) { long lim = atol(a[1]); int tries = atoi(a[2]); vector<string> Q; string l; while (getline(cin, l)) Q.push_back(l); vector<string> R(Q.size()); long A[3] = {0, 0, 0};
#pragma omp parallel for schedule(dynamic)
  for (size_t i = 0; i < Q.size(); i++) { istringstream is(Q[i]); string w; int v, t, P, q, J; is >> w >> v >> t >> P >> q >> J; int pl = -1, pr = -1; is >> pl; is >> pr; if (Q[i].find_first_of(" ") == string::npos) continue; if (!is) { istringstream i2(Q[i]); vector<string> F; string z; while (i2 >> z) F.push_back(z); if (F.size() < 8) pl = pr = -1; } S s; int k = s.run(w, v, t, P, q, J, lim, tries, i + 1, pl, pr);
#pragma omp atomic
    A[k + 1]++;
    R[i] = Q[i] + " :"; if (k == 1) for (int p : s.pos) R[i] += " " + to_string(p); else R[i] += k ? " open" : " none"; }
  for (auto& x : R) puts(x.c_str()); fprintf(stderr, "found %ld, impossible %ld, open %ld\n", A[2], A[1], A[0]); }
