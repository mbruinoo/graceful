// exact N WORDS LIMIT MODE [seed] : exact demands. Random words of N nodes (runs of at most 2 bare nodes; WORDS=0: all words up to mirroring).
// MODE 0: all pairs (p,q) of places of the first and last spine node. MODE k>0: k random triples per word (v,t,p,q).
// Each demand: met / impossible (search complete) / open; and whether a filling with exact sum Delta = 0 exists ("sum-possible").
// Prints unmet demands: "BAD word p q" or "BAD word v t p q", then a summary by leaves on the spine.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef uint64_t U;
struct W { int L, n; int s[2]; bool o[64]; bool one(int i) const { return o[i]; } bool isnode(int v) const { return v < L || o[v - L]; } int side(int v) const { return v < L ? (v & 1) : !((v - L) & 1); } };
#include "../../notes/proofs/check_sameside/search.h"
static W mk(const string& s) { W w; w.L = s.size(); w.n = 0; w.s[0] = w.s[1] = 0; for (int i = 0; i < w.L; i++) w.o[i] = s[i] == '1'; for (int v = 0; v < 2 * w.L; v++) if (w.isnode(v)) w.s[w.side(v)]++, w.n++; return w; }
// is there a filling with the pins and Delta = 0 ?
static bool sumok(const Mrv& M, const int* pin) { int n = M.n; vector<int> a[2]; long base = 0; int k3[2] = {0, 0}, k1[2] = {0, 0}; U used[2] = {0, 0};
  for (int i = 0; i < M.m; i++) { int s = M.sd[i]; if (pin[i] >= 0) { if (used[s] >> pin[i] & 1) return false; used[s] |= 1ull << pin[i]; base += (M.dg[i] - 2) * pin[i]; } else if (M.dg[i] == 3) k3[s]++; else if (M.dg[i] == 1) k1[s]++; }
  long C = (long)(n - 1) * (n - 2) / 2 - (long)M.sz[0] * (M.sz[0] - 1) - (long)M.sz[1] * (M.sz[1] - 1) - base;
  static thread_local vector<bitset<2048>> R[2]; const int Z = 1024;
  for (int s = 0; s < 2; s++) { int A = k3[s] + 1, B = k1[s] + 1; vector<bitset<2048>> d(A * B); d[0][Z] = 1; for (int p = 0; p < M.sz[s]; p++) if (!(used[s] >> p & 1)) for (int i = A - 1; i >= 0; i--) for (int j = B - 1; j >= 0; j--) { bitset<2048> x = d[i * B + j]; if (i) x |= d[(i - 1) * B + j] << p; if (j) x |= d[i * B + j - 1] >> p; d[i * B + j] = x; } R[s] = {d[A * B - 1]}; }
  for (int x = 0; x < 2048; x++) if (R[0][0][x]) { long y = C - (x - Z) + Z; if (y >= 0 && y < 2048 && R[1][0][y]) return true; } return false; }
int main(int c, char** a) { int N = atoi(a[1]), K = atoi(a[2]); long LIM = atol(a[3]); int MODE = atoi(a[4]); int seed = c > 5 ? atoi(a[5]) : 1; vector<string> ws;
  if (!K) { function<void(string, int)> g = [&](string s, int l) { if (!l) { string r(s.rbegin(), s.rend()); if (s <= r) ws.push_back(s); return; } int k = s.size(); if (!(k > 1 && s[k - 1] == '0' && s[k - 2] == '0')) g(s + '0', l - 1); if (l > 1) g(s + '1', l - 2); }; g("", N); }
  else { mt19937 r(seed); set<string> S; int tr = 0; while ((int)S.size() < K && tr++ < 100 * K) { int p0 = r() % 100, p1 = r() % 100; bool two = r() % 2; int q0 = two ? r() % 100 : p0, q1 = two ? r() % 100 : p1, cut = 5 + r() % 20; string s; int l = N; while (l) { int i = s.size(); int p = i < cut ? (i & 1 ? p1 : p0) : (i & 1 ? q1 : q0); bool z = (int)(r() % 100) < p; int k = i; bool two0 = k > 1 && s[k - 1] == '0' && s[k - 2] == '0'; if (two0) z = false; if (l == 1) { if (two0) break; z = true; } s += z ? '0' : '1'; l -= z ? 1 : 2; } if (!l && s.size() < 60) { string t(s.rbegin(), s.rend()); S.insert(min(s, t)); } } ws.assign(S.begin(), S.end()); }
  map<int, array<long, 6>> T; // by number of leaves: met, imp&sumno, imp&sumyes, open&no, open&yes, met&no(!)
#pragma omp parallel for schedule(dynamic, 1)
  for (size_t q = 0; q < ws.size(); q++) { W w = mk(ws[q]); Mrv S; S.init(w); S.rng.seed(q + 1); mt19937 r(q * 31 + seed); int F = w.s[0], G = w.s[(w.L - 1) & 1]; bool same = w.L & 1; array<long, 6> t{}; string bad; int J = MODE ? MODE : F * G;
    for (int d = 0; d < J; d++) { int p, z, v = -1, tt = -1; if (!MODE) p = d / G, z = d % G; else { p = r() % F, z = r() % G; do v = r() % (2 * w.L); while (!w.isnode(v) || v == 0 || v == w.L - 1); tt = r() % w.s[w.side(v)]; int sv = w.side(v); if ((sv == 0 && tt == p) || (sv == ((w.L - 1) & 1) && tt == z)) continue; } if (same && p == z) continue;
      int pin[64]; fill(pin, pin + 64, -1); pin[S.pos[0]] = p; pin[S.pos[w.L - 1]] = z; if (v >= 0) pin[S.pos[v]] = tt; bool sp = sumok(S, pin); int out[128]; bool g = false, full = false; for (long lim = 200; !g && !full && lim <= LIM; lim *= 4) for (int y = 0; y < 4 && !g; y++) { g = S.run(v >= 0 ? v : 0, tt, 1ull << p, 1ull << z, lim, out); if (!g && S.nodes <= lim) { full = true; break; } }
      if (g) t[sp ? 0 : 5]++; else { t[(full ? 1 : 3) + sp]++; char b[160]; sprintf(b, "BAD %s %d %d %d %d %s %s\n", ws[q].c_str(), v, tt, p, z, full ? "impossible" : "open", sp ? "sumyes" : "sumno"); bad += b; } }
#pragma omp critical
    { auto& x = T[(int)w.n - w.L]; for (int i = 0; i < 6; i++) x[i] += t[i]; if (getenv("V")) fputs(bad.c_str(), stdout); } }
  long s[6] = {}; printf("n=%d words %zu mode %d\nleaves: met | impossible sumno, sumyes | open sumno, sumyes | met though sumno\n", N, ws.size(), MODE); for (auto& x : T) { printf("%3d: %ld | %ld %ld | %ld %ld | %ld\n", x.first, x.second[0], x.second[1], x.second[2], x.second[3], x.second[4], x.second[5]); for (int i = 0; i < 6; i++) s[i] += x.second[i]; } printf("all: %ld | %ld %ld | %ld %ld | %ld\n", s[0], s[1], s[2], s[3], s[4], s[5]); }
