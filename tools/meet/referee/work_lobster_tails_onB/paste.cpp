// Referee on reader B, Pasting Lemma. Reads "C word p q t places" (referee A's labellings), takes EVERY sum t, not only the marked one, and pastes
// two DIFFERENT labellings: states equal (must succeed), or equal in all items but one (does it fail?). Written from section 4 only.
//   paste FILE PART PARTS     uses every PARTS-th line starting at PART; states of these lines are compared with each other
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <map>
#include <sstream>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
struct Tree { string w; int n = 0; vector<int> st, sd, first; vector<pair<int,int>> e; int sz[2] = {0, 0};
  Tree(const string& s) : w(s) { for (int i = 0; i < (int)w.size(); i++) { first.push_back(n); for (int j = 0; j <= w[i] - '0'; j++) { st.push_back(i); sd.push_back((i + j) % 2); sz[(i + j) % 2]++; if (j) e.push_back({n - 1, n}); else if (i) e.push_back({first[i - 1], n}); n++; } } first.push_back(n); } };
static bool good(const Tree& T, const vector<int>& f) { // places fill both sides, sums 0..n-2 once each
  if ((int)f.size() != T.n) return false; vector<char> o[2] = {vector<char>(T.sz[0]), vector<char>(T.sz[1])}, u(T.n);
  for (int v = 0; v < T.n; v++) { int s = T.sd[v]; if (f[v] < 0 || f[v] >= T.sz[s] || o[s][f[v]]++) return false; }
  for (auto& x : T.e) { int z = f[x.first] + f[x.second]; if (z > T.n - 2 || u[z]++) return false; } return true; }
struct Lab { Tree T; vector<int> f; };
struct St { int lab, t, i, j, a[2], m, K; bool alt, sep; bool interior; string c[6]; };  // c: 0 pattern, 1 t-a-b, 2 letters and sides, 3 who is placed, 4 their places
static bool state(const vector<Lab>& L, int lab, int t, int K, St& s) { // K = 0: take the least K for which nothing is placed outside the first K and last K
  const Tree& T = L[lab].T; const vector<int>& f = L[lab].f; int n = T.n, m = T.w.size(); vector<char> pl(n), op(m), has(m); pl[0] = pl[T.first[m - 1]] = 1;
  for (auto& x : T.e) if (f[x.first] + f[x.second] < t) pl[x.first] = pl[x.second] = 1; else op[T.st[x.first]] = op[T.st[x.second]] = 1;
  int i = 0, j = m - 1; while (i < m && !op[i]) i++; if (i == m) return false; while (!op[j]) j--;
  s.lab = lab; s.t = t; s.i = i; s.j = j; s.m = j - i + 1; s.interior = false; for (int x = i; x <= j; x++) if (!op[x]) s.interior = true;
  vector<char> o[2] = {vector<char>(n + 1), vector<char>(n + 1)}; for (int v = 0; v < n; v++) if (pl[v]) o[T.sd[v]][f[v]] = 1, has[T.st[v]] = 1;
  for (int z = 0; z < 2; z++) { s.a[z] = 0; while (o[z][s.a[z]]) s.a[z]++; }
  if (!K) { for (K = 1; K <= s.m; K++) { bool ok = true; for (int x = i + K; x <= j - K; x++) ok &= !has[x]; if (ok) break; } } s.K = K;
  s.sep = s.m > 2 * K; for (int x = i + K; x <= j - K; x++) if (has[x]) s.sep = false;
  s.alt = true; for (int x = i; x < j; x++) if (T.w[x] + T.w[x + 1] != '0' + '2') s.alt = false; if (T.w[i] == '1') s.alt = false;
  auto num = [](string& c, int x) { c += to_string(x); c += ','; }; for (auto& c : s.c) c.clear();
  for (int z = 0; z < 2; z++) { for (int x = s.a[z]; x <= n; x++) if (o[z][x]) num(s.c[0], x - s.a[z]); s.c[0] += '|'; }
  num(s.c[1], t - s.a[0] - s.a[1]); num(s.c[2], T.w[i]); num(s.c[2], i & 1); num(s.c[2], T.w[j]); num(s.c[2], j & 1); num(s.c[3], K);
  for (int e = 0; e < 2; e++) for (int d = 0; d < K; d++) { int x = e ? j - d : i + d; if (x < i || x > j) return false; s.c[3] += '/'; s.c[4] += '/'; for (int v = T.first[x]; v < T.first[x + 1]; v++) { s.c[3] += pl[v] ? 'x' : '.'; if (pl[v]) num(s.c[4], f[v] - s.a[T.sd[v]]); } }
  return true; }
static void glue(const Lab& A, const St& s, const Lab& B, const St& r, string& w, vector<int>& f) {
  w = A.T.w.substr(0, s.i) + B.T.w.substr(r.i, r.m) + A.T.w.substr(s.j + 1); f.assign(A.f.begin(), A.f.begin() + A.T.first[s.i]);
  for (int v = B.T.first[r.i]; v < B.T.first[r.j + 1]; v++) f.push_back(B.f[v] + s.a[B.T.sd[v]] - r.a[B.T.sd[v]]); f.insert(f.end(), A.f.begin() + A.T.first[s.j + 1], A.f.end()); }
int main(int c0, char** v) {
  if (c0 > 4) { int K = atoi(v[4]); ifstream in(v[1]); string s; long N = 0, eq = 0; while (getline(in, s)) { istringstream is(s); string c, w; int p, q, t; is >> c >> w >> p >> q >> t; vector<Lab> L(1, Lab{Tree(w), {}}); for (int x; is >> x;) L[0].f.push_back(x); St a, b; N++;
      bool ok = state(L, 0, t, K, a) && state(L, 0, t + 8, K, b) && a.sep && b.sep && a.alt && b.alt; for (int i = 0; i < 5 && ok; i++) ok = a.c[i] == b.c[i]; eq += ok; } printf("one K = %d for all: labellings %ld, states at t and t+8 equal %ld\n", K, N, eq); return 0; }
  ifstream in(v[1]); int part = atoi(v[2]), parts = atoi(v[3]); string s; vector<Lab> L; vector<vector<St>> own; vector<St> S, thin, mixed; map<int,long> hK, hM; long ln = 0, inter = 0; int over = 0; map<int,long> hm;
  while (getline(in, s)) { if (ln++ % parts != part) continue; istringstream is(s); string c, w; int p, q, t; is >> c >> w >> p >> q >> t; vector<int> f; for (int x; is >> x;) f.push_back(x); L.push_back({Tree(w), f}); int l = L.size() - 1; if (!good(L[l].T, f)) { puts("BAD INPUT"); return 1; }
    St a, b; if (state(L, l, t, 0, a) && state(L, l, t + 8, 0, b) && a.sep && b.sep && a.alt && b.alt && a.K == b.K) { hK[a.K]++; hM[b.m - 2 * b.K]++; hm[b.m]++; } else over++;
    for (int u = 0; u < L[l].T.n - 1; u++) { if (!state(L, l, u, 0, a)) continue; if (a.sep && a.alt) { S.push_back(a); inter += a.interior; } else if (a.sep) mixed.push_back(a); else if (a.alt) thin.push_back(a); } }
  printf("labellings %zu, states %zu (a finished step between i and j in %ld); marked block without a state %d; least K at the marked t:", L.size(), S.size(), inter, over); for (auto& x : hK) printf(" %d:%ld", x.first, x.second); printf("; steps to spare above 2K at t+8:"); for (auto& x : hM) printf(" %d:%ld", x.first, x.second); printf("; least number of unfinished steps at t+8: %d:%ld\n", hm.begin()->first, hm.begin()->second);
  auto key = [](const St& x, int skip) { string k; for (int c = 0; c < 5; c++) if (c != skip && !(skip == 3 && c == 4)) { k += x.c[c]; k += '#'; } return k; };
  string w; vector<int> f; const char* name[] = {"1 other places taken above the lowest empty one", "2 t - alpha - beta", "3 letters and sides", "4 which nodes are placed", "4 their places"};
  // equal states, different labellings
  { unordered_map<string, vector<int>> H; for (int x = 0; x < (int)S.size(); x++) H[key(S[x], -1)].push_back(x); long N = 0, bad = 0, ends = 0, endin = 0, l2 = 0, l2bad = 0, l2short = 0, words = 0;
    for (auto& h : H) { auto& g = h.second; int z = g.size(); for (int k = 0; k < min(z, 40); k++) { int x = g[k], y = g[(k * 7 + z / 2) % z]; if (S[x].lab == S[y].lab) continue; const Lab &A = L[S[x].lab], &B = L[S[y].lab]; glue(A, S[x], B, S[y], w, f); Tree W(w); N++; if (!good(W, f)) { bad++; continue; } words += w != A.T.w;
      if (f[0] != A.f[0] || f[W.first[w.size() - 1]] != A.f[A.T.first[A.T.w.size() - 1]]) ends++; endin += (S[x].i == 0) != (S[y].i == 0) || (S[x].j == (int)A.T.w.size() - 1) != (S[y].j == (int)B.T.w.size() - 1);
      if (N % 10 == 0) { vector<Lab> P{{W, f}}; for (int u = 0; u <= S[x].t; u++) { St a, b; if (!state(L, S[x].lab, u, S[x].K, a) || !a.sep || !a.alt) { if (state(L, S[x].lab, u, 0, a) && a.sep && a.alt && (!state(P, 0, u, a.K, b) || !b.sep)) l2short++; continue; } l2++; if (!state(P, 0, u, S[x].K, b) || !b.sep || !b.alt || key(a, -1) != key(b, -1)) l2bad++; } } } }
    printf("equal states, two labellings: pasted %ld (other word than the first: %ld), not an alpha-labelling %ld, a spine end moved %ld, a spine end unfinished in one only %ld; Lemma II: %ld earlier states compared, changed %ld; with another K at the earlier sum the state is lost %ld times\n", N, words, bad, ends, endin, l2, l2bad, l2short); }
  for (int c = 0; c < 5; c++) { unordered_map<string, vector<int>> H; for (int x = 0; x < (int)S.size(); x++) H[key(S[x], c)].push_back(x); long N = 0, ok = 0, moved = 0, same = 0, sh = 0, shok = 0; string ex;
    for (auto& h : H) { auto& g = h.second; int z = g.size(), done = 0; for (int k = 0; k < z && done < 40; k++) for (int d = 1; d < min(z, 30) && done < 40; d++) { const St &x = S[g[k]], &y = S[g[(k + d * 13) % z]]; if (x.c[c] == y.c[c]) continue; done++; N++; glue(L[x.lab], x, L[y.lab], y, w, f); Tree W(w); bool eq = c == 2 && x.a[0] == x.a[1]; sh += eq; if (good(W, f)) { shok += eq; const Lab& A = L[x.lab]; bool m = f[0] != A.f[0] || f[W.first[w.size() - 1]] != A.f[A.T.first[A.T.w.size() - 1]]; if (m) moved++; else { ok++; same += c == 2 && L[y.lab].T.w[y.i] == A.T.w[x.i] && L[y.lab].T.w[y.j] == A.T.w[x.j]; if (ex.empty()) ex = A.T.w + " t=" + to_string(x.t) + " with " + L[y.lab].T.w + " t=" + to_string(y.t); } } } }
    printf("only item %s differs: pasted %ld, alpha-labelling with the ends kept %ld, with an end moved %ld, first and last letter fitting (item three only) %ld, alpha = beta in the first %ld, of these good %ld; %s\n", name[c], N, ok, moved, same, sh, shok, ex.c_str()); }
  // item 5: the second labelling has at most 2K unfinished steps, items 1-4 agree (first K and last K overlap or touch), or its steps do not alternate
  { unordered_map<string, vector<int>> H; for (int x = 0; x < (int)S.size(); x++) H[key(S[x], -1)].push_back(x); long N[2] = {0, 0}, ok[2] = {0, 0}; string ex[2];
    for (auto& y0 : thin) for (int K = (y0.m + 1) / 2; K <= y0.m; K++) { St y; if (!state(L, y0.lab, y0.t, K, y)) continue; auto h = H.find(key(y, -1)); if (h == H.end()) continue; int over = y.m < 2 * K; for (int k = 0; k < min<int>(5, h->second.size()); k++) { const St& x = S[h->second[k]]; glue(L[x.lab], x, L[y.lab], y, w, f); Tree W(w); N[over]++; if (good(W, f)) ok[over]++; else if (ex[over].empty()) ex[over] = L[x.lab].T.w + " t=" + to_string(x.t) + " with " + L[y.lab].T.w + " t=" + to_string(y.t) + " K=" + to_string(K); } }
    for (int o = 0; o < 2; o++) printf("only item five fails, %s: pasted %ld, still an alpha-labelling %ld; first failure %s\n", o ? "fewer than twice K steps" : "exactly twice K steps", N[o], ok[o], ex[o].c_str());
    long M = 0, g = 0; for (auto& y : mixed) { auto h = H.find(key(y, -1)); if (h == H.end()) continue; for (int k = 0; k < min<int>(5, h->second.size()); k++) { const St& x = S[h->second[k]]; glue(L[x.lab], x, L[y.lab], y, w, f); Tree W(w); M++; g += good(W, f); } } printf("only 'steps alternate' fails in the second: pasted %ld, still an alpha-labelling (of a word that is no longer the lengthened one) %ld\n", M, g); }
}
