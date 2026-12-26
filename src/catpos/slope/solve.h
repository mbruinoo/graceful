// Labels one demand from pieces of at most T.N nodes (first a chain of pieces, then nested cuts, then search). The caller gets it only after verify().
#pragma once
#include "tab.h"
struct Solver { const Tables& T; Srch s; long how[4] = {0, 0, 0, 0}; map<array<u64,4>, bool> dead; long budget = 0; Solver(const Tables& t) : T(t) {}
  // y after x. xout: x keeps its places, those of y grow; otherwise the other way round
  static Lab glue(W x, W y, const Lab& a, const Lab& b, bool xout) { int A[2], B[2]; x.sides(A); y.sides(B); if (x.L & 1) swap(B[0], B[1]); Lab r; r.s.resize(x.L + y.L); r.l.assign(x.L + y.L, -1);
    for (int i = 0; i < x.L; i++) { r.s[i] = a.s[i] + (xout ? 0 : B[i & 1]); if (x.at(i)) r.l[i] = a.l[i] + (xout ? 0 : B[!(i & 1)]); }
    for (int i = 0; i < y.L; i++) { int j = i + x.L; r.s[j] = b.s[i] + (xout ? A[j & 1] : 0); if (y.at(i)) r.l[j] = b.l[i] + (xout ? A[!(j & 1)] : 0); } return r; }
  bool piece(W w, int p, int q, Lab& a) { if (w.L == 1) { a.s = {0}; a.l = {w.at(0) ? 0 : -1}; return !p && !q; }
    for (int t = 0; t < 40; t++) { bool r = t & 1; if (s.run(r ? w.rev() : w, r ? q : p, r ? p : q, t < 8 ? 2000 : 100000, t > 1, t + 1) == 1) { a = s.a; if (r) reverse(a.s.begin(), a.s.end()), reverse(a.l.begin(), a.l.end()); return true; } } return false; }
  // chain x1 | x2 | ... , each piece above the ones before it; A[i] = places reached by step i-1 as last step of the beginning of length i
  bool chain(W w, int p, int q, Lab& a) { int L = w.L; static thread_local int pre[130][2]; static thread_local M A[130]; static thread_local vector<array<short,3>> from[130]; pre[0][0] = pre[0][1] = 0;
    for (int i = 0; i < L; i++) { pre[i + 1][0] = pre[i][0]; pre[i + 1][1] = pre[i][1]; pre[i + 1][i & 1]++; if (w.at(i)) pre[i + 1][!(i & 1)]++; }
    for (int i = 1; i <= L; i++) { int n = pre[i][0] + pre[i][1], S = pre[i][(i - 1) & 1]; A[i] = 0; if (n <= T.N) { if (p < pre[i][0]) A[i] = T.row(w.sub(0, i), n)[p]; continue; } from[i].assign(S, {0, 0, 0}); int es = (i - 1) & 1;
      for (int c = i - 1; c > 0; c--) { int m = n - pre[c][0] - pre[c][1]; if (m > T.N) break; if (!A[c]) continue; int zs = (c - 1) & 1, P = pre[c][zs], Q = pre[i][!zs] - pre[c][!zs], G = pre[c][es]; const u32* Y = T.row(w.sub(c, i), m);
        for (M z = A[c]; z; z &= z - 1) { int d = P - 1 - ctz(z); if (d >= Q) continue; M nw = (M(Y[d]) << G) & ~A[i]; A[i] |= nw; for (; nw; nw &= nw - 1) from[i][ctz(nw)] = {(short)c, (short)d, 0}; } if (i == L && A[i] >> q & 1) break; } }
    if (!(A[L] >> q & 1)) return false; vector<array<int,4>> ps; int i = L, e = q; while (pre[i][0] + pre[i][1] > T.N) { auto f = from[i][e]; int c = f[0], d = f[1]; ps.push_back({c, i, d, e - pre[c][(i - 1) & 1]}); e = pre[c][(c - 1) & 1] - 1 - d; i = c; }
    if (!piece(w.sub(0, i), p, e, a)) return false; for (int k = ps.size() - 1; k >= 0; k--) { Lab b; W y = w.sub(ps[k][0], ps[k][1]); if (!piece(y, ps[k][2], ps[k][3], b)) return false; a = glue(w.sub(0, ps[k][0]), y, a, b, true); } return true; }
  bool nested(W w, int p, int q, Lab& a) { int S[2]; w.sides(S); int L = w.L, gs = (L - 1) & 1, n = S[0] + S[1]; if (p < 0 || q < 0 || p >= S[0] || q >= S[gs]) return false; if (n <= T.N) return T.has(w, p, q) && piece(w, p, q, a); if ((L % 2 && p == q) || excluded(w, p, q)) return false;
    array<u64,4> key{(u64)w.L, (u64)w.b, (u64)(w.b >> 64), (u64)(p * 1000 + q)}; if (dead.count(key)) return false; if (--budget < 0) return false; vector<pair<int,int>> cs; for (int c = 1; c < L; c++) cs.push_back({abs(2 * w.sub(0, c).n() - n), c}); sort(cs.begin(), cs.end());
    for (auto& cc : cs) { int c = cc.second; W x = w.sub(0, c), y = w.sub(c, L); int A[2]; x.sides(A); int zs = (c - 1) & 1, P = A[zs], Q = S[!zs] - A[!zs], Fy = S[0] - A[0], Gx = A[gs]; bool xs = x.n() <= T.N, ys = y.n() <= T.N;
      for (int o = 1; o >= 0; o--) { int px = o ? p : p - Fy, qy = o ? q - Gx : q; if (px < 0 || px >= A[0] || qy < 0 || qy >= S[gs] - Gx) continue; for (int d = 0; d < min(P, Q); d++) { int e = o ? P - 1 - d : d, u = o ? d : Q - 1 - d; if ((xs && !T.has(x, px, e)) || (ys && !T.has(y, u, qy))) continue; Lab b, g; if (ys ? !(nested(x, px, e, b) && nested(y, u, qy, g)) : !(nested(y, u, qy, g) && nested(x, px, e, b))) { if (budget < 0) return false; continue; } a = glue(x, y, b, g, o); return true; } } }
    dead[key] = true; return false; }
  bool search(W w, int p, int q, long lim, int k, int seed, Lab& a) { for (int t = 0; t < k; t++) { bool r = t & 1; if (s.run(r ? w.rev() : w, r ? q : p, r ? p : q, lim, true, seed + t) != 1) continue; a = s.a; if (r) reverse(a.s.begin(), a.s.end()), reverse(a.l.begin(), a.l.end()); return true; } return false; }
  bool demand(W w, int p, int q, Lab& a, int hard = 3) { int k = 0; bool f = chain(w, p, q, a); if (!f) { k = 1; Lab b; f = chain(w.rev(), q, p, b); if (f) { reverse(b.s.begin(), b.s.end()); reverse(b.l.begin(), b.l.end()); a = b; } }
    if (!f) { k = 2; budget = 300; dead.clear(); f = nested(w, p, q, a); } if (!f && hard >= 0) { k = 3; f = search(w, p, q, 5000, 20, 1, a) || (hard > 0 && search(w, p, q, 100000, 60, 101, a)) || (hard > 1 && search(w, p, q, 2000000, 200, 1001, a)); } if (!f) return false; how[k]++;
    if (!verify(w, a, p, q)) { printf("WRONG %s %d %d\n", w.str().c_str(), p, q); exit(1); } return true; } };
