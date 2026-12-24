// margincut LO HI PM (env BETA) : words of surplus <= BETA; for every pair (word, v) the least miss Q_y - P_x over all cuts meeting U1, U3-U5 with |R_x - R_y| <= 12.
// Printed as m (both pieces free and none tight, so a margin m - 1 is enough by the parity choice) or m* (not so).
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef vector<int> V;
struct Q { V w; int L, s; bool leaf; int R, E; }; // w[1..L], v at step s (leaf or spine node); E = parity of the E-steps; R = 0: v on E, 1: v on O
static Q mir(const Q& q) { Q r = q; for (int i = 1; i <= q.L; i++) r.w[i] = q.w[q.L + 1 - i]; r.s = q.L + 1 - q.s; r.E = (q.L + 1 - q.E) & 1; return r; }
static bool isE(const Q& q, int i) { return (i & 1) == q.E; }
static int inc(const Q& q, int i) { return (isE(q, i) == (q.R == 0)) ? 1 : q.w[i]; }
static int gg(const Q& q, int c) { int g = 0; for (int i = 1; i <= q.L; i++) g += i <= c ? inc(q, i) : -inc(q, i); return g; }
// ---- check: left cut c|c+1, v at a step >= c+2 ----
// tight(p, s, leaf): word p[1..l], v at step s: shapes A-D at the left end
static bool tightL(const V& p, int s, bool leaf, bool& B0) { int l = p.size() - 1; B0 = false; int from = leaf ? s + 1 : s == 1 ? 2 : s; if (s > 2) return false; if (!leaf && p[s]) return false; int r = 0; while (from + r < l && !p[from + r]) r++; for (int i = 2; i < l; i++) if (!p[i] && (i < from || i >= from + r)) return false;
  if (r > 2) return false; if (leaf && s == 1) return true; if (!leaf && s == 1) { B0 = r >= 1 && !p[l]; return r >= 1; } if (leaf) return r >= 1; return r == 2; }
static int need(const Q& q, int c, int PM) { const int NO = 99; if (c < 4 || c > q.L - 4 || q.s < c + 2) return NO; V x(1, 9), y(1, 9); for (int i = 1; i <= c; i++) x.push_back(q.w[i]); for (int i = c + 1; i <= q.L; i++) y.push_back(q.w[i]); int s = q.s - c, l = q.L - c; bool B0;
  int n[2][2] = {{0, 0}, {0, 0}}; for (int i = 1; i <= q.L; i++) { int a = isE(q, i) ? 0 : 1; n[i > c][a]++; if (q.w[i]) n[i > c][1 - a]++; } int P = isE(q, c) ? 0 : 1, O = 1 - P;
  if (n[0][q.R] > n[1][q.R]) return NO; bool xf = false, yf = false; for (int i = 2; i < c; i++) xf |= !x[i]; for (int i = 2; i < l; i++) yf |= !y[i] && (q.leaf || i != s); 
  V xr = x, yr = y; reverse(xr.begin() + 1, xr.end()); reverse(yr.begin() + 1, yr.end()); bool tn = tightL(y, s, q.leaf, B0), tf = tightL(yr, l + 1 - s, q.leaf, B0); if (n[0][0] + n[0][1] < PM || n[1][0] + n[1][1] < PM) return NO; int d = n[1][O] - n[0][P]; if (d < 0) d = 0; if (abs(n[1][q.R] - n[0][q.R]) > 12) return NO; d = 2 * d + !(xf && yf && !tn && !tf); if (!(xf || x[c] || !x[1])) return NO; if (!(yf || y[1] || (!y[l] && (q.leaf || q.w[q.s])))) return NO; if (tightL(xr, 1, false, B0) && !B0) return NO; if (tn) return NO; if (tf && !(y[1] && (xf || n[1][q.R] >= n[0][q.R] + 2))) return NO; return d; }

static bool inUb(const V& w, int L, int be) { for (int E = 0; E < 2; E++) { int d = 0; bool ok = true; for (int i = 2; i < L && ok; i++) if (!w[i]) { d = max(0, d + ((i & 1) == E ? -1 : 1)); if (d > be) ok = false; } if (ok) return true; } return false; }
int main(int c, char** a) { int be = atoi(getenv("BETA")); int lo = atoi(a[1]), hi = atoi(a[2]), PM = atoi(a[3]); long N = c > 4 ? atol(a[4]) : 0;
  for (int L = lo; L <= hi; L++) { vector<V> ws; if (!N) { V w(L + 1, 9); function<void(int)> go = [&](int i) { if (i > L) { if (inUb(w, L, be)) ws.push_back(w); return; } for (int b = 1; b >= 0; b--) { w[i] = b; if (!b && i > 2 && !w[i - 1] && !w[i - 2]) continue; go(i + 1); } }; go(1); }
    else { mt19937 r(L * 7 + be); while ((long)ws.size() < N) { V w(L + 1, 1); int E = r() & 1, d = 0, m = L / 2 + (int)(r() % 7) - 3, kind = r() % 3; int pa = r() % 4 ? 90 + r() % 11 : r() % 100, pb = r() % 4 ? r() % 6 : r() % 100; bool sw = false; // kind 0: E-heavy left, O-heavy right as far as beta allows; 1: other mixtures; 2: few zeros
          for (int i = 1; i <= L; i++) { bool e = (i & 1) == E; int p = kind == 2 ? 4 : (i <= m) == e ? pa : pb; if (kind == 1 && r() % 15 == 0) p = 100 - p; (void)sw; if ((int)(r() % 100) >= p || (i > 2 && !w[i - 1] && !w[i - 2])) continue; if (i > 1 && i < L) { int D = max(0, d + (e ? -1 : 1)); if (D > be) continue; d = D; } w[i] = 0; } ws.push_back(w); } }
    map<int, long> h; map<int, string> ex;
#pragma omp parallel for schedule(dynamic, 64)
    for (size_t k = 0; k < ws.size(); k++) { map<int, long> g; map<int, string> e; for (int s = 1; s <= L; s++) for (int lf = 0; lf <= ws[k][s]; lf++) { Q q{ws[k], L, s, (bool)lf, 0, 1}; q.R = (isE(q, s) != (bool)lf) ? 0 : 1; Q m = mir(q); int b = 99; for (int c = 4; c <= L - 4; c++) b = min(b, min(need(q, c, PM), need(m, c, PM)));  g[b]++; if (!e.count(b)) { string t; for (int i = 1; i <= L; i++) t += char('0' + ws[k][i]); e[b] = t + " s=" + to_string(s) + (lf ? "leaf" : "node"); } }
#pragma omp critical
      for (auto& x : g) { h[x.first] += x.second; if (!ex.count(x.first)) ex[x.first] = e[x.first]; } }
    printf("L=%d words %zu:", L, ws.size()); for (auto& x : h) printf("  %d%s: %ld", x.first / 2, x.first & 1 ? "*" : "", x.second); puts(""); int t = 0; for (auto it = h.rbegin(); it != h.rend() && t < 3; ++it, ++t) printf("      %d%s %s\n", it->first / 2, it->first & 1 ? "*" : "", ex[it->first].c_str()); fflush(stdout); } }
