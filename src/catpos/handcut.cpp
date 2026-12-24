// handcut LO HI [SAMPLES seed] : the case analysis of LEMMA2.md, made into a program.  choose() follows the text literally (one cut per branch, no trying);
// check() tests U1-U5 of WIDE.md from their wording on the letters.  All words of class U with LO..HI letters, or SAMPLES random words per length.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef vector<int> V; static int BE = getenv("BETA") ? atoi(getenv("BETA")) : 1; // BETA=2: surplus 2 (LEMMA2.md section 7)
struct Q { V w; int L, s; bool leaf; int R, E; }; // w[1..L], v at step s (leaf or spine node); E = parity of the E-steps; R = 0: v on E, 1: v on O
static Q mir(const Q& q) { Q r = q; for (int i = 1; i <= q.L; i++) r.w[i] = q.w[q.L + 1 - i]; r.s = q.L + 1 - q.s; r.E = (q.L + 1 - q.E) & 1; return r; }
static bool isE(const Q& q, int i) { return (i & 1) == q.E; }
static int inc(const Q& q, int i) { return (isE(q, i) == (q.R == 0)) ? 1 : q.w[i]; }
static int gg(const Q& q, int c) { int g = 0; for (int i = 1; i <= q.L; i++) g += i <= c ? inc(q, i) : -inc(q, i); return g; }
// ---- check: left cut c|c+1, v at a step >= c+2 ----
// tight(p, s, leaf): word p[1..l], v at step s: shapes A-D at the left end
static bool tightL(const V& p, int s, bool leaf, bool& B0) { int l = p.size() - 1; B0 = false; int from = leaf ? s + 1 : s == 1 ? 2 : s; if (s > 2) return false; if (!leaf && p[s]) return false; int r = 0; while (from + r < l && !p[from + r]) r++; for (int i = 2; i < l; i++) if (!p[i] && (i < from || i >= from + r)) return false;
  if (r > 2) return false; if (leaf && s == 1) return true; if (!leaf && s == 1) { B0 = r >= 1 && !p[l]; return r >= 1; } if (leaf) return r >= 1; return r == 2; }
static bool check(const Q& q, int c) { if (c < 4 || c > q.L - 4 || q.s < c + 2) return false; V x(1, 9), y(1, 9); for (int i = 1; i <= c; i++) x.push_back(q.w[i]); for (int i = c + 1; i <= q.L; i++) y.push_back(q.w[i]); int s = q.s - c, l = q.L - c; bool B0;
  int n[2][2] = {{0, 0}, {0, 0}}; for (int i = 1; i <= q.L; i++) { int a = isE(q, i) ? 0 : 1; n[i > c][a]++; if (q.w[i]) n[i > c][1 - a]++; } int P = isE(q, c) ? 0 : 1, O = 1 - P;
  if (n[0][q.R] > n[1][q.R]) return false; bool xf = false, yf = false; for (int i = 2; i < c; i++) xf |= !x[i]; for (int i = 2; i < l; i++) yf |= !y[i] && (q.leaf || i != s); 
  V xr = x, yr = y; reverse(xr.begin() + 1, xr.end()); reverse(yr.begin() + 1, yr.end()); bool tn = tightL(y, s, q.leaf, B0), tf = tightL(yr, l + 1 - s, q.leaf, B0); int d = n[1][O] - n[0][P]; if (d > 6 || (d == 6 && !(xf && yf && !tn && !tf))) return false;
  if (!(xf || x[c] || !x[1])) return false; if (!(yf || y[1] || (!y[l] && (q.leaf || q.w[q.s])))) return false; if (tightL(xr, 1, false, B0) && !B0) return false; if (tn) return false; if (tf && !(y[1] && (xf || n[1][q.R] >= n[0][q.R] + 2))) return false; return true; }
// ---- choose: returns c for a left cut, or -c for a right cut c|c+1 (v at a step <= c-1); br = name of the branch ----
struct C { int c; const char* br; };
static C choose(const Q& q) { const V& w = q.w; int L = q.L, s = q.s; auto z = [&](int i) { return w[i] == 0; }; auto con = [&](int i) { return z(i) ? (isE(q, i) ? -1 : 1) : 0; }; auto sur = [&](int a, int b) { int t = 0; for (int i = a; i <= b; i++) t += con(i); return t; };
  int c0 = 0, g = gg(q, 0); { int h = g; for (int c = 1; c <= L; c++) { h += 2 * inc(q, c); if (h <= 0) c0 = c, g = h; } } int s0 = -g; bool bareV = !q.leaf && z(s);
  auto K1 = [&](int c) { if (!w[1] || w[c]) return false; int i = c; while (i > 1 && z(i)) i--; for (; i >= 1; i--) if (z(i)) return false; return true; }; // x = 1 1..1 0^r
  auto K1r = [&](int c) { int f = c + 1; if (!w[L] || w[f]) return false; int i = f; while (i < L && z(i)) i++; for (; i <= L; i++) if (z(i)) return false; return true; };
  auto freeR = [&](int c) { for (int i = c + 2; i < L; i++) if (z(i) && !(bareV && i == s)) return true; return false; }; auto freeL = [&](int c) { for (int i = 2; i < c; i++) if (z(i) && !(bareV && i == s)) return true; return false; };
  auto far = [&](int c) { V y(1, 9); for (int i = L; i > c; i--) y.push_back(w[i]); bool b; return tightL(y, L + 1 - s, q.leaf, b); };
  auto K2 = [&](int c) { return z(c + 1) && !freeR(c) && (w[L] || bareV); }; auto K2r = [&](int c) { return z(c) && !freeL(c) && (w[1] || bareV); };
  auto K3 = [&](int c) { if (s != c + 2) return false; V y(1, 9); for (int i = c + 1; i <= L; i++) y.push_back(w[i]); bool b; return tightL(y, 2, q.leaf, b); }; auto K3r = [&](int c) { if (s != c - 1) return false; V y(1, 9); for (int i = c; i >= 1; i--) y.push_back(w[i]); bool b; return tightL(y, 2, q.leaf, b); };
  int e = isE(q, c0) ? c0 : c0 - 1;
  if (q.R == 0) {
    if (s >= c0 + 2 || isE(q, s)) { // E1, E2: left cut at e
      bool nearv = s < c0 + 2; int sg = -gg(q, e), m = sg + sur(e + 1, L);
      if (K1(e)) { bool r2 = z(e - 1); if (!r2) { if (!far(e) && (freeR(e - 1 + 0) || z(e + 1) || (z(L) && !bareV))) { bool other = false; for (int i = e + 1; i < L; i++) if (z(i) && !(bareV && i == s)) other = true; if (other || (z(L) && !bareV)) return {e - 1, "E K1 r=1: e-1"}; } if (m <= 2) return {e - 2, "E K1 r=1: e-2"}; if (!nearv) return {e + 1, "E K1 r=1: e+1"}; return {-(s + 1), "E K1 r=1: right s+1"}; }
        if (m <= 3) return {e - 2, "E K1 r=2: e-2"}; if (sg <= 1) return {e - 3, "+E K1 r=2: e-3"}; if (nearv) return {-(s + 1), "E K1 r=2: right s+1"}; if (s == e + 3 && K3(e + 1)) return {-(e + 5), "E K1 r=2: right e+5"}; return {e + 1, "E K1 r=2: e+1"}; }
      bool k2 = K2(e) || (z(e + 1) && far(e)), k3 = K3(e); if (k3 && nearv) { if (freeL(e + 1)) return {-(s + 1), "E K3 near: right s+1"}; return {-(s + 2), "E K3 near: right s+2"}; }
      if (k2 || k3) { int ms = m + 4 - z(e - 1) - z(e); if (!K1(e - 2) && (ms <= 5 || freeL(e - 2))) return {e - 2, "E K2/K3: e-2"}; if (!K1(e - 1)) return {e - 1, "E K2/K3: e-1"}; return {e - 3, "E K2/K3: e-3"}; }
      if (far(e) && !freeL(e) && sg <= 1) return {e - 2, "E K4: e-2"}; if (m == 6 && !freeL(e)) { if (!nearv) return {e + 1, "+E m=6: e+1"}; if (!K2r(s + 1)) return {-(s + 1), "+E m=6: right s+1"}; return {-(s + 2), "+E m=6: right s+2"}; } return {e, "E: e"}; }
    // E3: v the leaf at an O-step
    int X = sur(1, s - 1), Y = sur(s + 1, L), B = s0 + 2 - X - z(s - 1), Bp = 4 - s0 - Y - z(s + 1);
    if (B > 5) { if (!K1r(s + 2)) return {-(s + 2), "E3 ii: right s+2"}; if (!K1r(s + 1)) return {-(s + 1), "E3 ii: right s+1"}; return {-(s + 4), "E3 ii: right s+4"}; }
    if (Bp > 5) { if (!K1(s - 3)) return {s - 3, "E3 iii: s-3"}; if (!K1(s - 2)) return {s - 2, "E3 iii: s-2"}; return {s - 5, "E3 iii: s-5"}; }
    int a = K1(s - 2) ? 1 : K2(s - 2) ? 2 : K3(s - 2) ? 3 : 0, b = K1r(s + 1) ? 1 : K2r(s + 1) ? 2 : K3r(s + 1) ? 3 : 0; if (!a) return {s - 2, "E3 i: s-2"}; if (!b) return {-(s + 1), "E3 i: right s+1"};
    if (a == 1 && b == 1) { if (!z(s - 3)) return {s - 3, "E3 11: s-3"}; if (!z(s + 3)) return {-(s + 2), "E3 11: right s+2"}; return {s - 4, "E3 11: s-4"}; }
    if (a == 3 && b == 1) { if (X <= 1 + s0) return {-(s + 2), "E3 31: right s+2"}; return {s - 3, "E3 31: s-3"}; } if (a == 3 && b == 2) return {-(s + 2), "E3 32: right s+2"}; if (a == 1 && s0 + 2 + Y > 5) return {s - 4, "+E3 13: s-4"}; return {s - 3, "E3 13/23/33: s-3"}; }
  // R = 1: v on O
  if (s >= c0 + 2) { int sg = -gg(q, e); if (K1(e)) return {e - 2, "O K1: e-2"}; if (K2(e) || (z(e + 1) && far(e))) { if (!K1(e - 1)) return {e - 1, "O K2: e-1"}; if (sg >= 2) return {e + 1, "+O K2: e+1"}; if (!z(e - 2)) return {e - 2, "+O K2: e-2"}; return {e - 3, "+O K2: e-3"}; }
    if (K3(e)) { if (!K1(e - 1)) return {e - 1, "O K3: e-1"}; if (!z(e - 2)) return {e - 2, "+O K3: e-2"}; if (sg - sur(e + 1, L) <= 1) return {e - 3, "+O K3: e-3"}; return {-(e + 3), "+O K3: right e+3"}; }
    if (far(e) && !freeL(e) && sg <= 1) { if (z(e)) return {e - 2, "O K4: e-2"}; return {e - 1, "O K4: e-1"}; } if (sg + sur(1, e) == 6 && (!freeR(e) || far(e))) return {e + 1, "+O m=6: e+1"}; return {e, "O: e"}; }
  int X = sur(1, s - 1), Y = sur(s + 1, L), v = bareV;
  if (isE(q, s)) { // O2: v the leaf at an E-step
    if (K1(s - 2)) return {s - 4, "O2 K1: s-4"}; if (K2(s - 2)) { if (!K3r(s + 1)) return {-(s + 1), "O2 K2: right s+1"}; return {s - 3, "O2 K2: s-3"}; }
    if (K3(s - 2)) { if (K1r(s + 1)) { if (X >= -1 - s0) return {-(s + 2), "O2 K3: right s+2"}; return {s - 3, "O2 K3: s-3"}; } if (K2r(s + 1)) { if (s0 + 4 - Y <= 5) return {s - 3, "O2 K3 b: s-3"}; return {-(s + 2), "O2 K3 b: right s+2"}; } if (K3r(s + 1)) return {s - 3, "+O2 K3 K3': s-3"}; return {-(s + 1), "O2 K3: right s+1"}; }
    if (s0 + 2 + sur(1, s - 2) == 6 && !freeR(s - 2)) return {-(s + 2), "+O2 m=6: right s+2"}; return {s - 2, "O2: s-2"}; }
  // O3: v the spine node at an O-step
  int B = s0 + 2 - z(s - 1) - v - Y, Bp = 4 - s0 - z(s + 1) - v - X;
  if (B > 5) { if (K2r(s + 2)) return {-(s + 1), "O3 ii: right s+1"}; return {-(s + 2), "O3 ii: right s+2"}; }
  if (Bp > 5) { if (K1(s - 3)) return {s - 5, "O3 iii: s-5"}; if (K2(s - 3)) return {s - 2, "O3 iii: s-2"}; return {s - 3, "O3 iii: s-3"}; }
  bool a1 = K1(s - 2), a = a1 || K2(s - 2) || K3(s - 2), b1 = K1r(s + 1), b = b1 || K2r(s + 1) || K3r(s + 1); if (!a) return {s - 2, "O3 i: s-2"}; if (!b) return {-(s + 1), "O3 i: right s+1"};
  if (a1) { if (!z(s - 3)) return {s - 3, "O3 11: s-3"}; if (!z(s + 1)) return {s - 4, "+O3 11: s-4"}; return {-(s + 2), "O3 11: right s+2"}; } if (K2(s - 2)) return {s - 3, "O3 23: s-3"}; return {-(s + 2), "O3 32: right s+2"}; }
static bool inU(const V& w, int L, int E) { int d = 0; for (int i = 1; i <= L; i++) { if (i > 2 && !w[i] && !w[i - 1] && !w[i - 2]) return false; if (i > 1 && i < L) { if (!w[i]) d = max(0, d + ((i & 1) == E ? -1 : 1)); if (d > BE) return false; } } return true; }
int main(int c, char** a) { int lo = atoi(a[1]), hi = atoi(a[2]); long N = c > 3 ? atol(a[3]) : 0; int seed = c > 4 ? atoi(a[4]) : 1; map<string, long> cnt; map<string, vector<string>> bad; long tot = 0, nb = 0, words = 0; int gm = 0;
  for (int L = lo; L <= hi; L++) { vector<V> ws; if (!N) { V w(L + 1, 9); function<void(int, int, int)> g2 = [&](int i, int x, int y) { if (i > L) { ws.push_back(w); return; } for (int b = 1; b >= 0; b--) { w[i] = b; int X = x, Y = y; if (!b) { if (i > 2 && !w[i - 1] && !w[i - 2]) continue; if (i > 1 && i < L) { int p = i & 1; X = x > 90 ? 99 : max(0, x + (p == 0 ? -1 : 1)); Y = y > 90 ? 99 : max(0, y + (p == 1 ? -1 : 1)); if (X > BE) X = 99; if (Y > BE) Y = 99; if (X > 90 && Y > 90) continue; } } g2(i + 1, X, Y); } }; g2(1, 0, 0); }
    else { mt19937 r(seed * 1000 + L); while ((long)ws.size() < N) { V w(L + 1, 1); int E = r() & 1, d = 0, p0 = 1 + r() % 60, p1 = 1 + r() % 100, cut1 = r() % (L + 1), cut2 = r() % (L + 1); if (cut1 > cut2) swap(cut1, cut2); bool hole = r() % 2; for (int i = 1; i <= L; i++) { int p = (i & 1) == E ? p1 : p0; bool zero = (int)(r() % 100) < p; if (hole && i > cut1 && i < cut2) zero = r() % 40 == 0; if (!zero) continue; if (i > 2 && !w[i - 1] && !w[i - 2]) continue; if (i > 1 && i < L) { int D = max(0, d + ((i & 1) == E ? -1 : 1)); if (D > BE) continue; d = D; } w[i] = 0; } ws.push_back(w); } }
    words += ws.size();
#pragma omp parallel for schedule(dynamic, 64)
    for (size_t k = 0; k < ws.size(); k++) { map<string, long> h; for (int E = 0; E < 2; E++) if (inU(ws[k], L, E)) for (int s = 1; s <= L; s++) for (int lf = 0; lf <= ws[k][s]; lf++) { Q q{ws[k], L, s, (bool)lf, 0, E}; q.R = (isE(q, s) != (bool)lf) ? 0 : 1; 
          // orientation: s >= c0 + 1 with c0 = last cut with g <= 0; else mirror
          int c0 = 0; { int g = gg(q, 0); for (int i = 1; i <= L; i++) { g += 2 * inc(q, i); if (g <= 0) c0 = i; } } Q p = s >= c0 + 1 ? q : mir(q); bool mirrored = s < c0 + 1; { int g = gg(p, 0), c1 = 0; for (int i = 1; i <= L; i++) { g += 2 * inc(p, i); if (g <= 0) c1 = i; } if (p.s < c1 + 1) { h["ORIENTATION"]++; continue; } }
          C x = choose(p); bool ok; int cc = abs(x.c), gv = abs(gg(p, cc)); if (x.c > 0) ok = check(p, x.c); else ok = check(mir(p), L + x.c); h[x.br]++;
#pragma omp critical
          { gm = max(gm, ok ? gv : 0); tot++; }
          if (!ok) {
#pragma omp critical
            { nb++; auto& B = bad[x.br]; if (B.size() < 4) { string t; for (int i = 1; i <= L; i++) t += char('0' + p.w[i]); int g = -gg(p, 0); (void)g; B.push_back(t + " s=" + to_string(p.s) + (lf ? "leaf" : "node") + " R=" + "EO"[p.R] + " Epar=" + to_string(p.E) + " c=" + to_string(x.c) + " c1=" + to_string(c0) + (mirrored ? " m" : "")); } } } }
#pragma omp critical
      for (auto& x : h) cnt[x.first] += x.second; } }
  printf("letters %d-%d words %ld pairs %ld: chosen cut not usable %ld; largest |R_x - R_y| %d\n", lo, hi, words, tot, nb, gm); for (auto& x : cnt) printf("  %-28s %12ld\n", x.first.c_str(), x.second); for (auto& x : bad) { printf("BAD %s\n", x.first.c_str()); for (auto& t : x.second) printf("   %s\n", t.c_str()); } }
