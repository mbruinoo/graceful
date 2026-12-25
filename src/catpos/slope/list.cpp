// list TABLES GEN TYPEFILE N0 N1 [cap]: for the A' demands that the walk leaves, every free word that no single cut settles. Output: LEFT word p q.
#include "gen.h"
struct Lister { const Know& K; Walk w; unordered_map<u64, char> memo; long nodes = 0, cap; vector<W> out; Lister(const Know& k) : K(k), w(k) {}
  // shut: every completion of this merged beginning is settled by a cut from here on, whatever the beginning was
  bool shut(int c0, int c1, int len, int tail) { int m = w.t.n - c0 - c1, *S = w.S, a = w.t.a; if (m == 0) return ((len - 1) & 1) != w.g || c0 != S[0] || (tail >> 1) != w.t.b; if (!w.fits(S[0] - c0, S[1] - c1)) return true;
    u64 h = (((u64)(c0 + c1) * 256 + c0) * 4 + tail) * 2 + (len & 1); auto it = memo.find(h); if (it != memo.end()) return it->second; Ty x{c0 + c1, c0, (len - 1) & 1, a, tail >> 1}; M xo = K.g(x, w.p), xi = K.g(x, w.p - (S[0] - c0)); bool r = true;
    for (int l = 0; l < 2 && r; l++) { if (!l && tail == 0) continue; if ((xo || xi) && w.cutOK(xo, xi, c0, c1, len, l) && w.restsOK(nullptr, c0, c1, len, tail, a, l)) continue; int d[2] = {c0, c1}; d[len & 1]++; if (l) d[!(len & 1)]++; r = shut(d[0], d[1], len + 1, (tail >> 1) | l << 1); }
    return memo[h] = r; }
  bool go(W k, int c0, int c1) { if (++nodes > cap) return false; int *S = w.S, len = k.L, m = w.t.n - c0 - c1; if (m == 0) { if (((len - 1) & 1) == w.g && c0 == S[0] && k.at(len - 1) == (w.t.b == 1) && isFree(k) && !K.onecut(k, w.p, w.q)) out.push_back(k); return true; } if (!w.fits(S[0] - c0, S[1] - c1)) return true;
    int tail = len >= 2 ? (int)(u64)(k.b >> (len - 2)) & 3 : (int)(k.b & 1) << 1; if (c0 + c1 > K.T.N && isFree(k) && shut(c0, c1, len, tail)) return true; M xo = K.row(k, w.p), xi = K.row(k, w.p - (S[0] - c0));
    for (int l = 0; l < 2; l++) { if (!l && len >= 2 && tail == 0) continue; 
      if ((xo || xi) && w.cutOK(xo, xi, c0, c1, len, l)) { // only the rests that are not free remain
        for (W r : K.forms[m]) { if (r.at(0) != l || r.at(r.L - 1) != w.t.b || ((len + r.L - 1) & 1) != w.g) continue; W z = k.cat(r); int A[2]; z.sides(A); if (A[0] != S[0] || !ok000(z) || !isFree(z)) continue; if (!K.onecut(z, w.p, w.q)) out.push_back(z); } continue; }
      int d[2] = {c0, c1}; d[len & 1]++; if (l) d[!(len & 1)]++; if (!go(k.add(l), d[0], d[1])) return false; }
    return true; }
  bool run(Ty t, int p, int q, long c) { w.set(t, p, q, 1L << 60); memo.clear(); nodes = 0; cap = c; out.clear(); W k{1, (M)t.a}; return go(k, 1, t.a); } };
int main(int c, char** v) { Know K; if (!K.T.load(v[1]) || !K.load(v[2])) return 1; int n0 = atoi(v[4]), n1 = atoi(v[5]); long cap = c > 6 ? atol(v[6]) : 100000000; K.nonfree(n1); struct D { Ty t; int p, q; }; vector<D> ds; ifstream f(v[3]); string l; while (getline(f, l)) { if (l.rfind("TYPE ", 0)) continue; istringstream i(l.substr(5)); D d; i >> d.t.n >> d.t.s >> d.t.par >> d.t.a >> d.t.b >> d.p >> d.q; if (d.t.n >= n0 && d.t.n <= n1) ds.push_back(d); }
  sort(ds.begin(), ds.end(), [](const D& a, const D& b) { return a.t.n < b.t.n; }); map<int, array<long,4>> st; double t0 = omp_get_wtime(); bool quiet = getenv("QUIET");
  #pragma omp parallel
  { Lister L(K);
    #pragma omp for schedule(dynamic, 1)
    for (size_t i = 0; i < ds.size(); i++) { auto& d = ds[i]; bool ok = L.run(d.t, d.p, d.q, cap); size_t b = L.out.size(); vector<W> o = L.out; bool rv_ = false; if (!ok || b > 2000) { bool ok2 = L.run(d.t.rev(), d.q, d.p, cap); if (ok2 && (!ok || L.out.size() < b)) { o = L.out; rv_ = true; ok = true; } }
      #pragma omp critical
      { auto& s = st[d.t.n]; s[0]++; s[1] += o.size(); s[2] += !ok; s[3] += L.nodes; if (!ok) printf("CAPPED %d %d %d %d %d %d %d so far %zu\n", d.t.n, d.t.s, d.t.par, d.t.a, d.t.b, d.p, d.q, o.size()); else if (!quiet) for (W w : o) printf("LEFT %s %d %d\n", (rv_ ? w.rev() : w).str().c_str(), d.p, d.q); } } }
  for (auto& [n, s] : st) printf("n %d types %ld words %ld capped %ld nodes %ld\n", n, s[0], s[1], s[2], s[3]); printf("time %.1f\n", omp_get_wtime() - t0); }
