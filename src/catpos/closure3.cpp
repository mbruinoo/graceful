// closure3 N1 N2 a b beta j : words with runs of 0 at most a, runs of 1 at most b, and |alternating count of 0's| <= beta in every stretch.
// T(w,v,t) = {(place of first, place of last)}: exact to N1 nodes, then by joining inside the class.  Prints for each size how many (w,v) lack J_j.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef uint32_t U; typedef vector<int> V;
int a_, b_, be, j_;
bool good(const string& s) { int r = 0; for (size_t i = 0; i < s.size(); i++) { r = i && s[i] == s[i - 1] ? r + 1 : 1; if (r > (s[i] == '0' ? a_ : b_)) return false; } int c = 0, lo = 0, hi = 0; for (size_t i = 0; i < s.size(); i++) { if (s[i] == '0') c += i & 1 ? -1 : 1; lo = min(lo, c); hi = max(hi, c); } return hi - lo <= be; }
struct W { string s; int n, A, B, L; V cls; vector<U> M; int f(int c) const { return c ? B : A; } int F() const { return A; } int lc() const { return (L - 1) & 1; }
  U& at(int v, int t, int p) { return M[(v * 24 + t) * A + p]; } const U& at(int v, int t, int p) const { return M[(v * 24 + t) * A + p]; }
  void init(const string& t) { s = t; L = s.size(); for (int i = 0; i < L; i++) cls.push_back(i & 1); for (int i = 0; i < L; i++) if (s[i] == '1') cls.push_back(!(i & 1)); n = cls.size(); A = count(cls.begin(), cls.end(), 0); B = n - A; M.assign(n * 24 * A, 0); } };
vector<vector<W>> G; vector<unordered_map<string, int>> ix;
struct Run { int n, f; int fa[40], deg[40]; V ad[40]; vector<mutex>* mu; int find(int x) { while (fa[x] != x) x = fa[x]; return x; }
  void leaf() { V ends; if (n <= 3) { for (int a = 0; a < n; a++) for (int b = 0; b < n; b++) tryp(a, b); return; }
    for (int x = 0; x < n; x++) if (deg[x] > 1) { int k = 0; for (int y : ad[x]) k += deg[y] > 1; if (k > 2) return; if (k <= 1) ends.push_back(x); } if (ends.size() == 1) ends.push_back(ends[0]);
    auto cd = [&](int e) { V r{e}; for (int y : ad[e]) if (deg[y] == 1) r.push_back(y); return r; }; V X = cd(ends[0]), Y = cd(ends[1]); bool one = ends[0] == ends[1]; for (int a : X) for (int b : Y) { tryp(a, b); if (!one && a != b) tryp(b, a); } }
  bool go(int x, int pr, int b, V& p) { p.push_back(x); if (x == b) return true; for (int y : ad[x]) if (y != pr && go(y, x, b, p)) return true; p.pop_back(); return false; }
  void tryp(int a, int b) { V p; go(a, -1, b, p); char on[40] = {0}; for (int x : p) on[x] = 1; string w; V lf; for (int x : p) { int l = 0; for (int y : ad[x]) if (!on[y]) { l++; if (deg[y] > 1) return; lf.push_back(y); } if (l > 1) return; w += char('0' + l); } if ((int)(p.size() + lf.size()) != n) return;
    auto it = ix[n].find(w); if (it == ix[n].end()) return; W& q = G[n][it->second]; auto pl = [&](int x) { return x < f ? x : x - f; }; int pa = pl(a), pb = pl(b); p.insert(p.end(), lf.begin(), lf.end()); lock_guard<mutex> g((*mu)[it->second & 1023]); for (int v = 0; v < n; v++) q.at(v, pl(p[v]), pa) |= 1u << pb; }
  void rec(int s) { int g = n - f; if (s == n - 1) { leaf(); return; } for (int i = max(0, s - g + 1); i <= min(s, f - 1); i++) { int j = f + s - i; if (deg[i] >= 3 || deg[j] >= 3) continue; int x = find(i), y = find(j); if (x == y) continue; fa[x] = y; deg[i]++; deg[j]++; ad[i].push_back(j); ad[j].push_back(i); rec(s + 1); ad[i].pop_back(); ad[j].pop_back(); deg[i]--; deg[j]--; fa[x] = x; } } };
static inline U rev(U m, int f) { U r = 0; for (int i = 0; i < f; i++) if (m >> i & 1) r |= 1u << (f - 1 - i); return r; }
int main(int c, char** a) { int N1 = atoi(a[1]), N2 = atoi(a[2]); a_ = atoi(a[3]); b_ = atoi(a[4]); be = atoi(a[5]); j_ = atoi(a[6]); int keep = c > 7 ? atoi(a[7]) : 0; G.resize(N2 + 1); ix.resize(N2 + 1); vector<vector<string>> words(N2 + 1); words[1] = {"0"}; words[2] = {"1"}; if (good("00")) words[2].push_back("00");
  for (int n = 3; n <= N2; n++) { for (auto& w : words[n - 1]) if (good(w + "0")) words[n].push_back(w + "0"); for (auto& w : words[n - 2]) if (good(w + "1")) words[n].push_back(w + "1"); }
  for (int n = 1; n <= N2; n++) { G[n].resize(words[n].size()); for (size_t i = 0; i < words[n].size(); i++) { G[n][i].init(words[n][i]); ix[n][words[n][i]] = i; }
    if (n == 1) G[1][0].at(0, 0, 0) = 1; else if (n <= N1) { vector<mutex> mu(1024);
#pragma omp parallel for schedule(dynamic)
      for (int f = 1; f < n; f++) { if (abs(n - 2 * f) > be) continue; Run r; r.n = n; r.f = f; r.mu = &mu; for (int i = 0; i < n; i++) r.fa[i] = i, r.deg[i] = 0; r.rec(0); } }
    else {
#pragma omp parallel for schedule(dynamic, 16)
      for (size_t k = 0; k < words[n].size(); k++) { W& w = G[n][k]; int nx = 0; for (int i = 1; i < w.L; i++) { nx += 1 + (w.s[i - 1] == '1'); const W& x = G[nx][ix[nx].at(w.s.substr(0, i))]; const W& y = G[n - nx][ix[n - nx].at(w.s.substr(i))]; int cl = (i - 1) & 1, P = x.f(cl), nlx = nx - i, m = min(P, y.A), lcw = w.lc(), Lw = w.f(lcw);
          int sh[2]; /* shift of class c of w */ sh[0] = x.A; sh[1] = x.B; auto yc = [&](int cy) { return cy ^ (1 - cl); }; // class of y -> class of w: y's class 0 is class !cl of w
          // columns of E(x): for depth d the set of p
          vector<U> Ex(P, 0); for (int p = 0; p < x.A; p++) for (int r = 0; r < P; r++) { bool h = x.at(x.L - 1, r, p) >> r & 1; if (h) Ex[P - 1 - r] |= 1u << p; } vector<U> Ey(y.A, 0); for (int d = 0; d < y.A; d++) Ey[d] = y.at(0, d, d);
          int shl = sh[lcw]; auto add = [&](int v, int t, int p, U q) { if (!q) return; int fv = w.f(w.cls[v]); w.at(v, t, p) |= q; w.at(v, fv - 1 - t, w.A - 1 - p) |= rev(q, Lw); };
          for (int v = 0; v < y.n; v++) { int u = v < y.L ? v + i : w.L + nlx + (v - y.L); int s = sh[yc(y.cls[v])], fy = y.f(y.cls[v]); for (int t = 0; t < fy; t++) for (int d = 0; d < m; d++) { U q = y.at(v, t, d); if (q) for (U z = Ex[d]; z; z &= z - 1) add(u, t + s, __builtin_ctz(z), q << shl); } }
          for (int v = 0; v < x.n; v++) { int u = v < x.L ? v : w.L + (v - x.L); int fx = x.f(x.cls[v]); for (int t = 0; t < fx; t++) for (int p = 0; p < x.A; p++) { U o = 0; for (U z = x.at(v, t, p); z; z &= z - 1) { int d = P - 1 - __builtin_ctz(z); if (d < m) o |= Ey[d]; } add(u, t, p, o << shl); } } } } }
    long bad = 0, notfull = 0, pr = 0; vector<string> ex; int J = j_, m_ = getenv("DIST") ? atoi(getenv("DIST")) : 1; for (auto& w : G[n]) { V sp; for (int i = 0; i < w.L; i++) sp.push_back(i); for (int i = 0; i < w.L; i++) if (w.s[i] == '1') sp.push_back(i);
      for (int v = 0; v < n; v++) { pr++; int fv = w.f(w.cls[v]), Lw = w.f(w.lc()); bool l = sp[v] >= m_, r = w.L - 1 - sp[v] >= m_, ok = true, full = true; U all = Lw >= 32 ? ~0u : (1u << Lw) - 1, hi = J < Lw ? all & ~((1u << J) - 1) : 0, lo = J < Lw ? (1u << (Lw - J)) - 1 : 0; for (int t = 0; t < fv; t++) { bool c[3][3] = {}; for (int p = 0; p < w.A; p++) { U q = w.at(v, t, p); if (!q) continue; bool P[3] = {true, p >= J, p < w.A - J}, Q[3] = {true, (q & hi) != 0, (q & lo) != 0}; for (int i = 0; i < 3; i++) for (int k = 0; k < 3; k++) c[i][k] |= P[i] && Q[k]; }
        full &= c[0][0]; if (l) ok &= c[1][0] && c[2][0]; if (r) ok &= c[0][1] && c[0][2]; if (l && r) ok &= c[1][1] && c[1][2] && c[2][1] && c[2][2]; } ok &= full;
      if (!ok) { bad++; if (ex.size() < (size_t)keep) ex.push_back(w.s + ":" + to_string(v) + (full ? "" : "(not full)")); } if (!full) notfull++; } }
    printf("n=%d words %zu pairs %ld without J_%d: %ld, not full: %ld", n, G[n].size(), pr, J, bad, notfull); for (auto& e : ex) printf(" %s", e.c_str()); puts(""); fflush(stdout); } }
