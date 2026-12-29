#include "../solve.h"
// block of front word x and back word y (tool 1 of lobster_deg3): k nodes, k-2 edges with sums 0..k-3, lowest places.
// pi: colour of y's last spine node (x's first has colour 0).
struct Block { Tree t; int xf, xl, yf, yl;
  Block(const string &x, const string &y, int pi) : t(x, false) { xf = t.first; xl = t.last; Tree u(y, false);
    int off = t.n; int flip = u.col[u.last] ^ pi;
    for (int v = 0; v < u.n; v++) { t.a.push_back({}); for (int w : u.a[v]) t.a.back().push_back(w + off); t.col.push_back(u.col[v] ^ flip); t.par.push_back(u.par[v] < 0 ? -1 : u.par[v] + off); t.hs.push_back(u.hs[v]); t.N[u.col[v] ^ flip]++; t.n++; }
    yf = off + u.first; yl = off + u.last; }
  // first of x on P, last of y on Q, last of x a below the top of its colour, first of y b below
  int solve(int P, int Q, int a, int b, long lim, int tries, vector<int> *out = 0) {
    int za = t.N[t.col[xl]] - 1 - a, zb = t.N[t.col[yf]] - 1 - b;
    if (za < 0 || zb < 0 || P >= t.N[t.col[xf]] || Q >= t.N[t.col[yl]]) return 0;
    if (xf == xl && za != P) return 0; if (yf == yl && zb != Q) return 0;
    Search s(t);
    for (int k = 0; k < tries; k++) { s.rnd = k > 0; s.r.seed(k); s.lim = lim; s.nd = 0; s.f.assign(t.n, -1); s.cnt.assign(t.n, 0); s.at[0].assign(t.N[0], -1); s.at[1].assign(t.N[1], -1);
      s.left = t.n > 2 ? ((U)1 << (t.n - 2)) - 1 : 0; s.fix1 = xf; s.fix2 = yl; bool ok = true;
      auto fix = [&](int v, int z) { if (s.f[v] >= 0) return s.f[v] == z; return s.set(v, z); };
      ok = fix(xf, P) && fix(yl, Q) && fix(xl, za) && fix(yf, zb);
      if (!ok) return 0;
      if (!s.left || s.rec()) { for (int v = 0; v < t.n; v++) if (s.f[v] < 0) for (int z = 0; z < t.N[t.col[v]]; z++) if (s.at[t.col[v]][z] < 0) { s.set(v, z); break; } if (out) *out = s.f; return 1; }
      if (s.nd <= lim) return 0; }
    return -1; }
};
