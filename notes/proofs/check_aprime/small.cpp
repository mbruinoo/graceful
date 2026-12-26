// All words with n nodes, all allowed demands p in {0,1}, q >= mu(n): is there ONE cut whose pieces are settled (table, or A' for fewer nodes)?
// What is left is labelled directly. Pieces with more than T nodes: A' is assumed (it has been settled for smaller sizes by the same run).
#include "solve.h"
int main(int c, char** v) { Tables T; if (!T.load(v[1])) return 1; int n0 = atoi(v[2]), n1 = atoi(v[3]);
  for (int n = n0; n <= n1; n++) { vector<W> pre; vector<W> all; gen(min(n, 12), pre); // split the enumeration by the first steps
    // starts: all words with 12 nodes, and with 11 nodes followed by a leafed step
    { vector<W> t; gen(11, t); for (W w : t) pre.push_back({w.L + 1, w.b | 1ull << w.L}); }
    long words = 0, dem = 0, ex = 0, lowest = 0; vector<array<u64,4>> left; int m0 = mu(n);
    #pragma omp parallel
    { vector<array<u64,4>> my; 
      #pragma omp for schedule(dynamic, 1) reduction(+:words,dem,ex)
      for (size_t i = 0; i < pre.size(); i++) { function<void(W, int)> go = [&](W w, int m) { if (m > n) return; if (m < n) { W a{w.L + 1, w.b}; if (ok000(a)) go(a, m + 1); go({w.L + 1, w.b | 1ull << w.L}, m + 2); return; }
          words++; int S[2]; w.sides(S); int L = w.L, Gs = (L - 1) & 1, G = S[Gs]; u64 need[2];
          for (int p = 0; p < 2; p++) { need[p] = 0; for (int q = m0; q < G; q++) if (excluded(w, p, q)) ex++; else need[p] |= 1ull << q, dem++; }
          int A[2] = {0, 0};
          for (int k = 1; k < L && (need[0] | need[1]); k++) { A[(k - 1) & 1]++; if (w.at(k - 1)) A[k & 1]++; int nx = A[0] + A[1], ny = n - nx; if (nx > T.N && nx < 18) continue; W x = w.sub(0, k), y = w.sub(k, L);
            int zs = (k - 1) & 1, P = A[zs], Q = S[!zs] - A[!zs], Gx = A[Gs], Gy = G - Gx; 
            for (int p = 0; p < 2 && p < A[0]; p++) if (need[p]) { u64 got = 0; for (int d = 0; d < min(P, Q); d++) { int e = P - 1 - d; bool okx = nx <= T.N ? T.has(x, p, e) : (e >= mu(nx) && !excluded(x, p, e)); if (!okx) continue;
                if (ny <= T.N) got |= (u64)T.row(y)[d] << Gx; else { if (d < 2) { for (int t = mu(ny); t < Gy; t++) if (!excluded(y, d, t)) got |= 1ull << (t + Gx); }
                  if (d >= mu(ny)) for (int t = 0; t < 2 && t < Gy; t++) if (!excluded(y.rev(), t, d)) got |= 1ull << (t + Gx); } }
              need[p] &= ~got; } }
          for (int p = 0; p < 2; p++) for (u64 q = need[p]; q; q &= q - 1) my.push_back({(u64)w.L, w.b, (u64)p, (u64)__builtin_ctzll(q)}); };
        go(pre[i], pre[i].n()); }
      #pragma omp critical
      left.insert(left.end(), my.begin(), my.end()); }
    size_t nleft = left.size(); long fail = 0; if (getenv("LIST")) { for (auto& z : left) printf("LEFT %s %d %d\n", W{(int)z[0], z[1]}.str().c_str(), (int)z[2], (int)z[3]); fflush(stdout); left.clear(); }
    #pragma omp parallel reduction(+:fail,lowest)
    { Solver s(T); Lab a;
      #pragma omp for schedule(dynamic, 4)
      for (size_t i = 0; i < left.size(); i++) { auto& z = left[i]; W w{(int)z[0], z[1]}; if ((int)z[3] == m0) lowest++; if (!s.demand(w, z[2], z[3], a)) { fail++; 
          #pragma omp critical
          printf("OPEN %s %d %d\n", w.str().c_str(), (int)z[2], (int)z[3]); } } }
    printf("n %d words %ld allowed %ld excluded %ld left after one cut %zu (at the lowest q: %ld) labelled %ld open %ld\n", n, words, dem, ex, nleft, lowest, (long)left.size() - fail, fail); fflush(stdout); } }
