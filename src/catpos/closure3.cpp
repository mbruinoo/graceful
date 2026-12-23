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
int main(int c, char** a) { int N1 = atoi(a[1]), N2 = atoi(a[2]); a_ = atoi(a[3]); b_ = atoi(a[4]); be = atoi(a[5]); j_ = atoi(a[6]); int keep = c > 7 ? atoi(a[7]) : 0; FILE* dumpf = getenv("DUMP") ? fopen(getenv("DUMP"), "w") : 0; int d0 = getenv("D0") ? atoi(getenv("D0")) : 0; G.resize(N2 + 1); ix.resize(N2 + 1); vector<vector<string>> words(N2 + 1); words[1] = {"0"}; words[2] = {"1"}; if (good("00")) words[2].push_back("00");
  for (int n = 3; n <= N2; n++) { for (auto& w : words[n - 1]) if (good(w + "0")) words[n].push_back(w + "0"); for (auto& w : words[n - 2]) if (good(w + "1")) words[n].push_back(w + "1"); }
  
  auto fill_ = [&](W& w) { int nx = 0; for (int i = 1; i < w.L; i++) { nx += 1 + (w.s[i - 1] == '1'); if (nx > N2 || w.n - nx > N2) continue; const W& x = G[nx][ix[nx].at(w.s.substr(0, i))]; const W& y = G[w.n - nx][ix[w.n - nx].at(w.s.substr(i))]; int cl = (i - 1) & 1, P = x.f(cl), nlx = nx - i, m = min(P, y.A), lcw = w.lc(), Lw = w.f(lcw);
          int sh[2]; /* shift of class c of w */ sh[0] = x.A; sh[1] = x.B; auto yc = [&](int cy) { return cy ^ (1 - cl); }; // class of y -> class of w: y's class 0 is class !cl of w
          // columns of E(x): for depth d the set of p
          vector<U> Ex(P, 0); for (int p = 0; p < x.A; p++) for (int r = 0; r < P; r++) { bool h = x.at(x.L - 1, r, p) >> r & 1; if (h) Ex[P - 1 - r] |= 1u << p; } vector<U> Ey(y.A, 0); for (int d = 0; d < y.A; d++) Ey[d] = y.at(0, d, d);
          int shl = sh[lcw]; auto add = [&](int v, int t, int p, U q) { if (!q) return; int fv = w.f(w.cls[v]); w.at(v, t, p) |= q; w.at(v, fv - 1 - t, w.A - 1 - p) |= rev(q, Lw); };
          for (int v = 0; v < y.n; v++) { int u = v < y.L ? v + i : w.L + nlx + (v - y.L); int s = sh[yc(y.cls[v])], fy = y.f(y.cls[v]); for (int t = 0; t < fy; t++) for (int d = 0; d < m; d++) { U q = y.at(v, t, d); if (q) for (U z = Ex[d]; z; z &= z - 1) add(u, t + s, __builtin_ctz(z), q << shl); } }
          for (int v = 0; v < x.n; v++) { int u = v < x.L ? v : w.L + (v - x.L); int fx = x.f(x.cls[v]); for (int t = 0; t < fx; t++) for (int p = 0; p < x.A; p++) { U o = 0; for (U z = x.at(v, t, p); z; z &= z - 1) { int d = P - 1 - __builtin_ctz(z); if (d < m) o |= Ey[d]; } add(u, t, p, o << shl); } } } };
  auto test = [&](const W& w, int v) { string e; int J = j_, i = v; if (v >= w.L) { int k = v - w.L; for (i = 0; ; i++) if (w.s[i] == '1' && k-- == 0) break; } bool l = i >= 1, r = i <= w.L - 2; int fv = w.f(w.cls[v]), Lw = w.f(w.lc()); for (int t = 0; t < fv; t++) for (int P = l ? 1 : 0; P <= (l ? 2 : 0); P++) for (int Q = r ? 1 : 0; Q <= (r ? 2 : 0); Q++) { bool g = false; for (int p = 0; p < w.A && !g; p++) { if ((P == 1 && p < J) || (P == 2 && p >= w.A - J)) continue; U q = w.at(v, t, p); if (Q == 1) q &= ~((1u << J) - 1); if (Q == 2) q &= Lw > J ? (1u << (Lw - J)) - 1 : 0; g = q; } if (!g) e += w.s + " " + to_string(v) + " " + to_string(t) + " " + to_string(P) + " " + to_string(Q) + " " + to_string(J) + "\n"; } return e; };
  int N3 = getenv("N3") ? atoi(getenv("N3")) : N2, n0 = getenv("N0") ? atoi(getenv("N0")) : 0;
  auto nocut = [&](const W& w) { vector<char> bad(w.n, 1); int px[2] = {0, 0}; V sp; for (int i = 0; i < w.L; i++) sp.push_back(i); for (int i = 0; i < w.L; i++) if (w.s[i] == '1') sp.push_back(i); int T[2] = {w.A, w.B}; for (int c = 1; c < w.L; c++) { px[(c - 1) & 1]++; if (w.s[c - 1] == '1') px[c & 1]++; int nx = px[0] + px[1]; if (c < 2 || c > w.L - 2 || nx < n0 || w.n - nx < n0) continue; int P = (c - 1) & 1, Q = 1 - P; for (int v = 0; v < w.n; v++) { int R = w.cls[v], i = sp[v], Rx = px[R], Ry = T[R] - Rx, Px = px[P], Qy = T[Q] - px[Q]; if ((c <= i - 1 && Rx <= Ry && Qy - Px <= j_) || (c >= i + 2 && Rx >= Ry && Px - Qy <= j_)) bad[v] = 0; } } return bad; };
  for (int n = 1; n <= N3; n++) { bool big = n > N2; if (big) { words.resize(n + 1); if (words[n].empty()) { for (auto& w : words[n - 1]) if (good(w + "0")) words[n].push_back(w + "0"); for (auto& w : words[n - 2]) if (good(w + "1")) words[n].push_back(w + "1"); } G.resize(n + 1); ix.resize(n + 1); vector<string> keepw; long np = 0;
      vector<char> kk(words[n].size(), 0);
#pragma omp parallel for reduction(+ : np)
      for (size_t i = 0; i < words[n].size(); i++) { W w; w.s = words[n][i]; w.L = w.s.size(); for (int q = 0; q < w.L; q++) w.cls.push_back(q & 1); for (int q = 0; q < w.L; q++) if (w.s[q] == '1') w.cls.push_back(!(q & 1)); w.n = w.cls.size(); w.A = count(w.cls.begin(), w.cls.end(), 0); w.B = w.n - w.A; auto b = nocut(w); int k = count(b.begin(), b.end(), 1); np += k; kk[i] = k > 0; }
      for (size_t i = 0; i < kk.size(); i++) if (kk[i]) keepw.push_back(words[n][i]); printf("n=%d words %zu: pairs without a usable cut (pieces >= %d) %ld, in %zu words\n", n, words[n].size(), n0, np, keepw.size()); fflush(stdout);
      long miss = 0; vector<string> ex;
#pragma omp parallel for schedule(dynamic, 8) reduction(+ : miss)
      for (size_t k = 0; k < keepw.size(); k++) { W w; w.init(keepw[k]); auto b = nocut(w); fill_(w); for (int v = 0; v < n; v++) if (b[v]) { string e = test(w, v); if (!e.empty()) { miss++;
#pragma omp critical
            { if (dumpf) fputs(e.c_str(), dumpf); } } } }
      printf("   of these without J_%d from the table: %ld\n", j_, miss); fflush(stdout); G[n].clear(); continue; }
    G[n].resize(words[n].size()); for (size_t i = 0; i < words[n].size(); i++) { G[n][i].init(words[n][i]); ix[n][words[n][i]] = i; }
    if (n == 1) G[1][0].at(0, 0, 0) = 1; else if (n <= N1) { vector<mutex> mu(1024);
#pragma omp parallel for schedule(dynamic)
      for (int f = 1; f < n; f++) { if (abs(n - 2 * f) > be) continue; Run r; r.n = n; r.f = f; r.mu = &mu; for (int i = 0; i < n; i++) r.fa[i] = i, r.deg[i] = 0; r.rec(0); } }
    else {
#pragma omp parallel for schedule(dynamic, 16)
      for (size_t k = 0; k < words[n].size(); k++) { W& w = G[n][k]; fill_(w); } }
    FILE* dump = n >= d0 ? dumpf : 0; long bad = 0, notfull = 0, pr = 0; vector<string> ex; int J = j_, m_ = getenv("DIST") ? atoi(getenv("DIST")) : 1; for (auto& w : G[n]) { V sp; for (int i = 0; i < w.L; i++) sp.push_back(i); for (int i = 0; i < w.L; i++) if (w.s[i] == '1') sp.push_back(i);
      for (int v = 0; v < n; v++) { pr++; int fv = w.f(w.cls[v]), Lw = w.f(w.lc()); bool l = sp[v] >= m_, r = w.L - 1 - sp[v] >= m_, ok = true, full = true; U all = Lw >= 32 ? ~0u : (1u << Lw) - 1, hi = J < Lw ? all & ~((1u << J) - 1) : 0, lo = J < Lw ? (1u << (Lw - J)) - 1 : 0; for (int t = 0; t < fv; t++) { bool c[3][3] = {}; for (int p = 0; p < w.A; p++) { U q = w.at(v, t, p); if (!q) continue; bool P[3] = {true, p >= J, p < w.A - J}, Q[3] = {true, (q & hi) != 0, (q & lo) != 0}; for (int i = 0; i < 3; i++) for (int k = 0; k < 3; k++) c[i][k] |= P[i] && Q[k]; }
        if (dump) { auto miss = [&](int i, int k) { if (!c[i][k]) fprintf(dump, "%s %d %d %d %d %d\n", w.s.c_str(), v, t, i, k, J); }; if (l && r) { miss(1, 1); miss(1, 2); miss(2, 1); miss(2, 2); } else if (l) { miss(1, 0); miss(2, 0); } else if (r) { miss(0, 1); miss(0, 2); } else miss(0, 0); } full &= c[0][0]; if (l) ok &= c[1][0] && c[2][0]; if (r) ok &= c[0][1] && c[0][2]; if (l && r) ok &= c[1][1] && c[1][2] && c[2][1] && c[2][2]; } ok &= full;
      if (!ok) { bad++; if (ex.size() < (size_t)keep) ex.push_back(w.s + ":" + to_string(v) + (full ? "" : "(not full)")); } if (!full) notfull++; } }
    printf("n=%d words %zu pairs %ld without J_%d: %ld, not full: %ld", n, G[n].size(), pr, J, bad, notfull); for (auto& e : ex) printf(" %s", e.c_str()); puts(""); fflush(stdout); } }
