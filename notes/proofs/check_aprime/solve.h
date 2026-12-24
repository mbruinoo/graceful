// Builds one labelling for a demand from pieces (cuts, both ways of joining), then it is tested from the definition by the caller.
#pragma once
#include "tab.h"
struct Solver { const Tables& T; map<array<u64,4>, bool> dead; Srch s; long budget = 0; Solver(const Tables& t) : T(t) {}
  static Lab glue(W x, W y, const Lab& a, const Lab& b, bool xout) { int A[2], B[2]; x.sides(A); y.sides(B); int o = x.L & 1; if (o) swap(B[0], B[1]); // B by the sides of w
    Lab r; r.s.resize(x.L + y.L); r.l.assign(x.L + y.L, -1);
    for (int i = 0; i < x.L; i++) { r.s[i] = a.s[i] + (xout ? 0 : B[i & 1]); if (x.at(i)) r.l[i] = a.l[i] + (xout ? 0 : B[!(i & 1)]); }
    for (int i = 0; i < y.L; i++) { int j = i + x.L; r.s[j] = b.s[i] + (xout ? A[j & 1] : 0); if (y.at(i)) r.l[j] = b.l[i] + (xout ? A[!(j & 1)] : 0); } return r; }
  bool one(W w, int p, int q, Lab& a) { if (w.L > 1) return false; if (p || q) return false; a.s = {0}; a.l = {w.at(0) ? 0 : -1}; return true; }
  bool can(W w, int p, int q) { return w.n() > T.N || T.has(w, p, q); }
  bool solve(W w, int p, int q, Lab& a) { if (w.L == 1) return one(w, p, q, a); if (w.L % 2 && p == q) return false; if (excluded(w, p, q)) return false; int n = w.n();
    if (n <= T.N) { if (!T.has(w, p, q)) return false; for (int t = 0; t < 4; t++) if (s.run(w, p, q, 3000, t > 0, t + 1) == 1) { a = s.a; return true; } }
    array<u64,4> key{(u64)w.L, w.b, (u64)p, (u64)q}; if (dead.count(key)) return false; if (--budget < 0) return false;
    int S[2]; w.sides(S); int L = w.L, Gs = (L - 1) & 1; vector<pair<int,int>> cs; for (int c = 1; c < L; c++) cs.push_back({abs(2 * w.sub(0, c).n() - n), c}); sort(cs.begin(), cs.end());
    for (auto& cc : cs) { int c = cc.second; W x = w.sub(0, c), y = w.sub(c, L); int A[2]; x.sides(A); int zs = (c - 1) & 1, P = A[zs], Q = S[!zs] - A[!zs], Fy = S[0] - A[0], Gx = A[Gs], Gy = S[Gs] - Gx;
      for (int o = 0; o < 2; o++) { int px = o ? p : p - Fy, qy = o ? q - Gx : q; if (px < 0 || px >= A[0] || qy < 0 || qy >= Gy) continue;
        for (int d = 0; d < min(P, Q); d++) { int e = o ? P - 1 - d : d, u = o ? d : Q - 1 - d; if (!can(x, px, e) || !can(y, u, qy)) continue; Lab b, g; bool xb = x.n() > y.n();
          if (xb ? !(solve(y, u, qy, g) && solve(x, px, e, b)) : !(solve(x, px, e, b) && solve(y, u, qy, g))) continue; a = glue(x, y, b, g, o); return true; } } }
    if (budget > 0) dead[key] = true; return false; }
  // restarts on w and on w read backwards
  bool tries(W w, int p, int q, long lim, int k, int seed, Lab& a) { for (int t = 0; t < k; t++) { bool r = t & 1; W z = r ? w.rev() : w; if (s.run(z, r ? q : p, r ? p : q, lim, true, seed + t) != 1) continue;
      a = s.a; if (r) reverse(a.s.begin(), a.s.end()), reverse(a.l.begin(), a.l.end()); return true; } return false; }
  // 1 = built and right by the definition, 0 = not built
  int demand(W w, int p, int q, Lab& a) { budget = 40; dead.clear();
    bool f = solve(w, p, q, a) || tries(w, p, q, 5000, 20, 1, a) || tries(w, p, q, 100000, 60, 101, a) || tries(w, p, q, 1000000, 300, 1001, a);
    if (!f) return 0; if (!verify(w, a, p, q)) { printf("WRONG %s %d %d\n", w.str().c_str(), p, q); exit(1); } return 1; } };
