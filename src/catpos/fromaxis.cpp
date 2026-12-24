// fromaxis NB s k < words : every place t of every node v from (i) A(s,k) for one middle piece ending at v, (ii) "an end spine node takes every place, other end free" for the other pieces,
// (iii) one cut in which v's piece is asked for v only (P_x >= Q_y).  All pieces smaller than w and >= NB nodes (or absent).
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; int NB; double sg, kp; bool noK = getenv("NOK");
struct Wd { string w; int L; vector<int> pre[2], z; Wd(const string& x) : w(x), L(x.size()), z{0} { for (int c = 0; c < 2; c++) { pre[c] = {0}; for (int i = 0; i < L; i++) pre[c].push_back(pre[c][i] + ((i & 1) == c || w[i] == '1')); } for (char q : w) z.push_back(z.back() + (q == '0')); }
  int sz(int c, int i, int j) const { return i > j ? 0 : pre[c][j + 1] - pre[c][i]; } int n(int i, int j) const { return sz(0, i, j) + sz(1, i, j); } bool ones(int i, int j) const { return j - i < 2 || z[j] == z[i + 1]; } };
const int STEP = getenv("STEP") ? atoi(getenv("STEP")) : 0;
const int ZMAX = getenv("ZMAX") ? atoi(getenv("ZMAX")) : 60;
static bool e1(const Wd& W, int i, int j, bool left, int p) { int e = left ? i : j; if (p < 0 || p >= W.sz(e & 1, i, j)) return false; return !(W.ones(i, j) && W.w[left ? j : i] == '0' && W.w[e] == '1' && (p & 1)); }
int main(int c, char** a) { NB = atoi(a[1]); sg = atof(a[2]); kp = atof(a[3]); vector<string> ws; string l; while (cin >> l) ws.push_back(l); map<int, array<long, 3>> T; map<string, string> ex;
#pragma omp parallel for schedule(dynamic, 1)
  for (size_t h = 0; h < ws.size(); h++) { string w0 = ws[h]; int L = w0.size(); vector<vector<char>> ok(2 * L); long b = 0, m = 0;
    for (int r = 0; r < 2; r++) { string w = w0; if (r) reverse(w.begin(), w.end()); Wd W(w); int E = L - 1;
      for (int v = 0; v < 2 * L; v++) { int s = v % L; bool leaf = v >= L; if (leaf && w[s] == '0') continue; int sd = leaf ? !(s & 1) : s & 1, S = W.sz(sd, 0, E); auto& O = ok[(L - 1 - s) * r + s * (1 - r) + (leaf ? L : 0)]; O.resize(S, 0); auto hit = [&](int t) { if (t >= 0 && t < S) O[t] = 1, O[S - 1 - t] = 1; };
        // (iii) v right of the cut
        if (!noK) for (int k = 0; k < s; k++) { if (W.n(0, k) < NB || W.n(k + 1, E) < NB) continue; int P = W.sz(k & 1, 0, k), Q = W.sz((k + 1) & 1, k + 1, E); if (P < Q || (W.ones(0, k) && w[0] == '0' && w[k] == '1') || W.ones(k + 1, E)) continue; int Sx = W.sz(sd, 0, k); for (int t = 0; t < S - Sx; t++) hit(t), hit(t + Sx); }
        // (iv) B = [0..b] with v, labelled in zigzag with its last spine node at place 0 or at the top; then M = [b+1..e] by A, then Y1 free (or absent)
        for (int b0 = s; b0 < E; b0++) { if (W.n(0, b0) > ZMAX && b0 > s) break; int gv = W.sz(sd, s + 1, b0), Pb = W.sz(b0 & 1, 0, b0), Vb = W.sz(sd, 0, b0), uS = (b0 + 1) & 1;
          for (int e = b0 + 1; e < L; e++) { int nm = W.n(b0 + 1, e); if (nm < NB || (e < E && W.n(e + 1, E) < NB)) continue; double lo = STEP ? max(4, 7 * (nm / STEP) - 3) : sg * nm - kp; int U = W.sz(uS, b0 + 1, e), G = W.sz(e & 1, b0 + 1, e), Yn = W.sz((e + 1) & 1, e + 1, E);
            for (int top = 0; top < 2; top++) for (int bo = 0; bo < 2; bo++) for (int g = 0; g < G; g++) for (int ord = 0; ord < 2; ord++) for (int yo = 0; yo < 2; yo++) { if (e == E && (ord || yo)) continue; int gb = top ? Vb - 1 - gv : gv, zb = top ? Pb - 1 : 0; int dz = bo ? Pb - 1 - zb : zb; // B outer: place of u = depth of z; B inner: depth of u = place of z
              int uu = U, YU = W.sz(uS, e + 1, E); int u; // place of u inside M
              if (ord == 0) u = bo ? dz : U - 1 - dz; else { int T = U + YU, pl = bo ? dz : T - 1 - dz; u = yo ? pl - YU : pl; } (void)uu; if (u < 0 || u >= U || (uS == (e & 1) && u == g)) continue;
              if (!((u <= 1 && g >= lo) || (g <= 1 && u >= lo) || (u >= U - 2 && G - 1 - g >= lo) || (g >= G - 2 && U - 1 - u >= lo))) continue; if (W.ones(b0 + 1, e) && (((W.sz(0, b0 + 1, e) - 1) * (W.sz(1, b0 + 1, e) - 1) + (w[b0 + 1] == '1') * u + (w[e] == '1') * g) & 1)) continue;
              int t = gb + (bo ? 0 : W.sz(sd, b0 + 1, e)); if (e < E) { // g inside the rest that Y joins
                int Bz = W.sz(e & 1, 0, b0), H = G, gg = g; if (ord == 0) { H += Bz; if (bo) gg += Bz; } int d = yo ? gg : H - 1 - gg; if (d >= Yn || !e1(W, e + 1, E, true, yo ? Yn - 1 - d : d)) continue; if (ord == 0) t += yo ? W.sz(sd, e + 1, E) : 0; else t = gb + (bo ? 0 : W.sz(sd, b0 + 1, E)); }
              hit(t); } } }
        // (v) X0 | B | M | Y1 : B = [a0..b0] a short zigzag block with v, M by A, X0 and Y1 free or absent.  Only for places still missing.
        if (getenv("FIVE")) { auto full = [&] { for (char x : O) if (!x) return false; return true; }; 
          for (int a0 = s; a0 >= max(0, s - 14) && !full(); a0--) { if (a0 && W.n(0, a0 - 1) < NB) continue; for (int b0 = s; b0 < min(E, s + 15) && !full(); b0++) { int gv = W.sz(sd, s + 1, b0), Pb = W.sz(b0 & 1, a0, b0), Vb = W.sz(sd, a0, b0), Fb = W.sz(a0 & 1, a0, b0), f0 = W.sz(a0 & 1, a0 + 1, b0), uS = (b0 + 1) & 1;
            for (int e = b0 + 1; e < L; e++) { int nm = W.n(b0 + 1, e); if (nm < NB || (e < E && W.n(e + 1, E) < NB)) continue; double lo = STEP ? max(4, 7 * (nm / STEP) - 3) : sg * nm - kp; int U = W.sz(uS, b0 + 1, e), G = W.sz(e & 1, b0 + 1, e), yS = (e + 1) & 1, Yn = W.sz(yS, e + 1, E); bool on = W.ones(b0 + 1, e);
              for (int top = 0; top < 2; top++) for (int ord = 0; ord < 3; ord++) for (int fl = 0; fl < 8; fl++) { bool bo = fl & 1, yo = fl & 2, xo = fl & 4; if (e == E && (ord || yo)) continue; if (a0 == 0 && (ord == 1 || xo)) continue; // ord 0: B, X0, Y1; 1: B, Y1, X0; 2: Y1, B, X0
                int gb = top ? Vb - 1 - gv : gv, zb = top ? Pb - 1 : 0, fb = top ? Fb - 1 - f0 : f0; int YU = ord == 2 ? W.sz(uS, e + 1, E) : 0, T = U + YU, pl = bo ? Pb - 1 - zb : T - 1 - zb, u = pl - (ord == 2 && yo ? YU : 0); if (u < 0 || u >= U) continue;
                // layers: order of offsets
                auto szc = [&](int sdx, char pc) { return pc == 'B' ? W.sz(sdx, a0, b0) : pc == 'X' ? W.sz(sdx, 0, a0 - 1) : pc == 'Y' ? W.sz(sdx, e + 1, E) : W.sz(sdx, b0 + 1, e); }; string lay = "M"; const char* os = ord == 0 ? "BXY" : ord == 1 ? "BYX" : "YBX"; bool good = true; int gneed = -1; string at[3];
                for (int q = 0; q < 3; q++) { char pc = os[q]; if ((pc == 'X' && !a0) || (pc == 'Y' && e == E)) continue; bool out = pc == 'B' ? bo : pc == 'X' ? xo : yo; if (pc == 'X') { int Hh = 0, off = 0; bool bef = true; for (char y : lay) { int z = szc(a0 & 1, y); if (y == 'B') bef = false; else if (bef) off += z; Hh += z; } int pf = off + fb, d = xo ? pf : Hh - 1 - pf, Pn = W.sz((a0 - 1) & 1, 0, a0 - 1); if (d >= Pn || !e1(W, 0, a0 - 1, false, xo ? Pn - 1 - d : d)) { good = false; break; } } if (pc == 'Y') at[0] = lay; lay = out ? pc + lay : lay + pc; }
                if (!good) continue; int voff = 0; for (char y : lay) { if (y == 'B') break; voff += szc(sd, y); } int t = voff + gb; if (O[t]) continue;
                int Hh = 0, off = 0; if (e < E) { bool bef = true; for (char y : at[0]) { int z = szc(e & 1, y); if (y == 'M') bef = false; else if (bef) off += z; Hh += z; } } (void)gneed;
                for (int g = 0; g < G; g++) { if (uS == (e & 1) && u == g) continue; if (!((u <= 1 && g >= lo) || (g <= 1 && u >= lo) || (u >= U - 2 && G - 1 - g >= lo) || (g >= G - 2 && U - 1 - u >= lo))) continue; if (on && (((W.sz(0, b0 + 1, e) - 1) * (W.sz(1, b0 + 1, e) - 1) + (w[b0 + 1] == '1') * u + (w[e] == '1') * g) & 1)) continue; if (e < E) { int pg = off + g, d = yo ? pg : Hh - 1 - pg; if (d >= Yn || !e1(W, e + 1, E, true, yo ? Yn - 1 - d : d)) continue; } hit(t); break; } } } } } }
        // (i)+(ii) M = [i..s]; places relative to M: f of first, g of v, zz of spine node s
        if (W.n(0, s) >= NB) for (int i = 0; i <= s; i++) { if (W.n(i, s) < NB) break; if (i && W.n(0, i - 1) < NB) continue; if (s < E && W.n(s + 1, E) < NB) continue; int nm = W.n(i, s), F = W.sz(i & 1, i, s), V = W.sz(sd, i, s), Zs = W.sz(s & 1, i, s); double lo = STEP ? max(4, 7 * (nm / STEP) - 3) : sg * nm - kp;
          for (int f = 0; f < F; f++) for (int g = 0; g < V; g++) { if (sd == (i & 1) && f == g) continue; bool in = (g <= 1 && f >= lo) || (f <= 1 && g >= lo) || (g >= V - 2 && F - 1 - f >= lo) || (f >= F - 2 && V - 1 - g >= lo); if (!in) continue; if (leaf && s < E && g != 0 && g != V - 1) continue; int zz = !leaf ? g : g == 0 ? 0 : Zs - 1;
              if (W.ones(i, s)) { int D = (W.sz(0, i, s) - 1) * (W.sz(1, i, s) - 1) + (w[i] == '1') * f + (w[s] == '1' ? (s < E || !leaf ? zz : 1 << 20) : 0); if (leaf && s == E) D = 0; if (D & 1) continue; }
              // join order: Y first (or absent), then X; or X first, then Y
              int Xl = i - 1, uX = i & 1, zP = (i - 1) & 1, Yq = (s + 1) & 1, zS = s & 1;
              for (int yo = 0; yo < 2; yo++) for (int xo = 0; xo < 2; xo++) for (int ord = 0; ord < 2; ord++) { // yo: Y outer of the rest, xo: X outer
                int f1 = f, g1 = g, z1 = zz, loi = i, hii = s; bool good = true; for (int st = 0; st < 2 && good; st++) { bool doY = (st == 0) == (ord == 0); if (doY) { if (s == E) continue; int Zt = W.sz(zS, loi, hii); int d = yo ? z1 : Zt - 1 - z1; /* depth of Y's first if Y outer = place z1; place of Y's first if inner = depth of z */ int Yn = W.sz(Yq, s + 1, E); if (d >= Yn || !e1(W, s + 1, E, true, yo ? Yn - 1 - d : d)) { good = false; break; } if (yo) { f1 += W.sz(uX, s + 1, E); g1 += W.sz(sd, s + 1, E); } hii = E; }
                  else { if (i == 0) continue; int Ut = W.sz(uX, loi, hii); int d = xo ? f1 : Ut - 1 - f1; int Pn = W.sz(zP, 0, Xl); if (d >= Pn || !e1(W, 0, Xl, false, xo ? Pn - 1 - d : d)) { good = false; break; } if (xo) { g1 += W.sz(sd, 0, Xl); z1 += W.sz(zS, 0, Xl); f1 += W.sz(uX, 0, Xl); } loi = 0; } }
                if (good) hit(g1); } } } } }
    for (int v = 0; v < 2 * L; v++) if (!ok[v].empty()) { string o; int z = 0; for (char x : ok[v]) o += x ? '#' : '.', z += !x; b += z; m += o.size(); if (z)
#pragma omp critical
      if (ex.size() < 14) ex[w0 + " n=" + to_string(Wd(w0).n(0, L - 1)) + " v=" + to_string(v % L + 1) + (v >= L ? "l" : "s")] = o; }
#pragma omp critical
    { auto& t = T[Wd(w0).n(0, L - 1)]; t[0] += b; t[1] += m; t[2]++; } }
  for (auto& t : T) printf("n=%d words %ld: not reached %ld of %ld\n", t.first, t.second[2], t.second[0], t.second[1]); for (auto& e : ex) printf("%s\n   %s\n", e.first.c_str(), e.second.c_str()); }
