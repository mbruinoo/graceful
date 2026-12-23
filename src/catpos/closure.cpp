// closure N1 N2 : exact sets M(w,v) = {(place of first spine node, place of v)} for all words w (at most 3 edges per node) to N1 nodes and every node v; then to N2 by joining along one spine edge only (lower bounds).
// Nodes of w: spine 0..L-1, then leaves in order.  Prints every (w,v) whose set of places is not the whole side.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef uint32_t U; typedef vector<int> V;
struct W { string s; int n, A, B; V cls, id; /* cls of nodes: 0 = class of first */ vector<U> M; /* M[v*A+p] bitmask of places of v */ 
  void init(const string& t) { s = t; int L = s.size(); cls.clear(); id.assign(L, -1); for (int i = 0; i < L; i++) cls.push_back(i & 1); for (int i = 0; i < L; i++) if (s[i] == '1') { id[i] = cls.size(); cls.push_back(!(i & 1)); } n = cls.size(); A = count(cls.begin(), cls.end(), 0); B = n - A; M.assign(n * A, 0); } };
vector<vector<W>> G; map<string, int> dummy; vector<unordered_map<string, int>> ix; vector<vector<string>> words; int KL = 99; /* env KL: only words with at most KL leaf letters */
struct Run { int n, f; int fa[40], deg[40], d3 = 0; V ad[40]; vector<mutex>* mu;
  int find(int x) { while (fa[x] != x) x = fa[x]; return x; }
  void leaf() { auto ends = V(); if (n <= 3) { for (int a = 0; a < n; a++) for (int b = 0; b < n; b++) tryp(a, b); return; }
    for (int x = 0; x < n; x++) if (deg[x] > 1) { int k = 0; for (int y : ad[x]) k += deg[y] > 1; if (k > 2) return; if (k <= 1) ends.push_back(x); } if (ends.size() == 1) ends.push_back(ends[0]);
    auto cd = [&](int e) { V r{e}; for (int y : ad[e]) if (deg[y] == 1) r.push_back(y); return r; }; V X = cd(ends[0]), Y = cd(ends[1]); bool one = ends[0] == ends[1]; for (int a : X) for (int b : Y) { tryp(a, b); if (!one && a != b) tryp(b, a); } }
  bool go(int x, int pr, int b, V& p) { p.push_back(x); if (x == b) return true; for (int y : ad[x]) if (y != pr && go(y, x, b, p)) return true; p.pop_back(); return false; }
  void tryp(int a, int b) { V p; go(a, -1, b, p); char on[40] = {0}; for (int x : p) on[x] = 1; string w; V lf; for (int x : p) { int l = 0; for (int y : ad[x]) if (!on[y]) { l++; if (deg[y] > 1) return; lf.push_back(y); } if (l > 1) return; w += char('0' + l); } if ((int)(p.size() + lf.size()) != n) return;
    auto it = ix[n].find(w); if (it == ix[n].end()) return; int i = it->second; W& q = G[n][i]; int pa = a < f ? a : a - f; p.insert(p.end(), lf.begin(), lf.end()); lock_guard<mutex> g((*mu)[i & 1023]); for (int v = 0; v < n; v++) q.M[v * q.A + pa] |= 1u << (p[v] < f ? p[v] : p[v] - f); }
  void rec(int s) { int g = n - f; if (s == n - 1) { leaf(); return; } for (int i = max(0, s - g + 1); i <= min(s, f - 1); i++) { int j = f + s - i; if (deg[i] >= 3 || deg[j] >= 3) continue; int h = (deg[i] == 2) + (deg[j] == 2); if (d3 + h > KL) continue; int x = find(i), y = find(j); if (x == y) continue; fa[x] = y; d3 += h; deg[i]++; deg[j]++; ad[i].push_back(j); ad[j].push_back(i); rec(s + 1); ad[i].pop_back(); ad[j].pop_back(); d3 -= h; deg[i]--; deg[j]--; fa[x] = x; } } };
static inline U rev(U m, int f) { U r = 0; for (int i = 0; i < f; i++) if (m >> i & 1) r |= 1u << (f - 1 - i); return r; }
int main(int c, char** a) { int N1 = atoi(a[1]), N2 = atoi(a[2]); if (getenv("KL")) KL = atoi(getenv("KL")); G.resize(N2 + 1); ix.resize(N2 + 1); words.resize(N2 + 1); words[1] = {"0"}; if (N2 > 1) words[2] = {"1", "00"};
  for (int n = 3; n <= N2; n++) { for (auto& w : words[n - 1]) words[n].push_back(w + "0"); for (auto& w : words[n - 2]) if (count(w.begin(), w.end(), '1') < KL) words[n].push_back(w + "1"); }
  for (int n = 1; n <= N2; n++) { G[n].resize(words[n].size()); for (size_t i = 0; i < words[n].size(); i++) { G[n][i].init(words[n][i]); ix[n][words[n][i]] = i; }
    if (n == 1) G[1][0].M[0] = 1; else if (n <= N1) { vector<mutex> mu(1024);
#pragma omp parallel for schedule(dynamic)
      for (int f = 1; f < n; f++) { Run r; r.n = n; r.f = f; r.mu = &mu; for (int i = 0; i < n; i++) r.fa[i] = i, r.deg[i] = 0; r.rec(0); } }
    else {
#pragma omp parallel for schedule(dynamic, 64)
      for (size_t k = 0; k < words[n].size(); k++) { W& w = G[n][k]; int L = w.s.size(), nx = 0; for (int i = 1; i < L; i++) { nx += 1 + (w.s[i - 1] == '1'); const W& x = G[nx][ix[nx].at(w.s.substr(0, i))]; const W& y = G[n - nx][ix[n - nx].at(w.s.substr(i))]; int lx = i - 1, cl = lx & 1, P = cl ? x.B : x.A; int nlx = nx - i, m = min(P, y.A);
          // x outside, y inside: last of x at depth d, first of y at place d.  y's class 0 = class !cl of w
          int sh[2] = {cl ? x.A : x.B, cl ? x.B : x.A}; // shift of y's class 0, class 1
          for (int p = 0; p < x.A; p++) { U r = rev(x.M[lx * x.A + p], P) & (m >= 32 ? ~0u : (1u << m) - 1); if (!r) continue;
            for (int v = 0; v < y.n; v++) { int t = v < L - i ? v + i : L + nlx + (v - (L - i)); U o = 0; for (U z = r; z; z &= z - 1) o |= y.M[v * y.A + __builtin_ctz(z)]; o <<= sh[y.cls[v]]; int fv = w.cls[t] ? w.B : w.A; w.M[t * w.A + p] |= o; w.M[t * w.A + w.A - 1 - p] |= rev(o, fv); }
            // v = last of x : place P-1-d for every usable d
            U o = 0; bool any = false; for (U z = r; z; z &= z - 1) { int d = __builtin_ctz(z); bool ok = false; for (int v = 0; v < y.n && !ok; v++) ok = y.M[v * y.A + d]; if (ok) o |= 1u << (P - 1 - d), any = true; }
            if (any) { int t = lx; int fv = w.cls[t] ? w.B : w.A; w.M[t * w.A + p] |= o; w.M[t * w.A + w.A - 1 - p] |= rev(o, fv); } } } } }
    long pairs = 0, bad = 0; vector<string> out; for (size_t k = 0; k < words[n].size(); k++) { W& w = G[n][k]; int L = w.s.size(); string rs(w.s.rbegin(), w.s.rend()); W& q = G[n][ix[n].at(rs)]; int nl = n - L; for (int v = 0; v < n; v++) { int u = v < L ? L - 1 - v : L + nl - 1 - (v - L); U D = 0; for (int p = 0; p < w.A; p++) D |= w.M[v * w.A + p]; for (int p = 0; p < q.A; p++) D |= q.M[u * q.A + p]; int f = w.cls[v] ? w.B : w.A; pairs++; if (D != (f >= 32 ? ~0u : (1u << f) - 1)) { bad++; string t = to_string(n) + " " + w.s + " "; if (v < L) t += "spine " + to_string(v); else { int i = 0; while (w.id[i] != v) i++; t += "leaf " + to_string(i); } t += " side " + to_string(f) + " missing"; for (int i = 0; i < f; i++) if (!(D >> i & 1)) t += " " + to_string(i); out.push_back(t); } } }
    printf("# n=%d words %zu pairs %ld not full %ld\n", n, words[n].size(), pairs, bad); for (auto& t : out) puts(t.c_str()); fflush(stdout); } }
