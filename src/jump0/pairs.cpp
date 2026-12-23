// Which one-edge moves S -> T (edge e out, edge f in) have a graceful labelling of S with e and f equally long? pairs n [show]
// U = S + f has one cycle; without e and f it is two pieces, each with two marked nodes. Key = that pair of pieces, up to swapping pieces and swapping e, f.
#include "core.h"
#include <omp.h>
static u64 mix(u64 x) { x ^= x >> 31; x *= 0x7fb5d329728ea185ull; x ^= x >> 27; x *= 0x81dadef4bc2dd44dull; return x ^ x >> 33; }
struct F { int ad[16]; int v;
  u64 h(int x, int p, int c) const { u64 s = 0x1234567 + (x == c) * 0x9e3779b97f4a7c15ull + (x == v) * 0xc2b2ae3d27d4eb4full; int a = ad[x]; if (p >= 0) a &= ~(1 << p); while (a) { int y = __builtin_ctz(a); a &= a - 1; s += mix(h(y, x, c) + 77); } return mix(s); }
  u64 key(int a1, int a2, int c1, int c2) const { // e = a1a2, f = c1c2 both absent from ad; a1, c1 in one piece
    auto pr = [](u64 x, u64 y) { if (x > y) swap(x, y); return mix(x * 3 + mix(y)); }; return min(pr(h(a1, -1, c1), h(a2, -1, c2)), pr(h(c1, -1, a1), h(c2, -1, a2))); } };
int main(int argc, char** argv) { int n = atoi(argv[1]), show = argc > 2 ? atoi(argv[2]) : 0; bool pin = argc > 3 ? atoi(argv[3]) : 1; // pin 0: skip the counts with v on 0
  Space s; s.build(n); int T = omp_get_max_threads(); size_t M = s.code.size();
  vector<unordered_map<u64,u32>> H0(T), H1(T); vector<unordered_map<u64,u32>> R(T); // moves v free, v on 0; labellings of (tree, v)
  #pragma omp parallel for schedule(dynamic, 256)
  for (size_t t = 0; t < M; t++) { int id = omp_get_thread_num(); u64 c = s.code[t]; Shape sh(s, c); if (pin) R[id][sh.rooted()]++; P q; s.dec(c, q);
    s.jumps(c, [&](int k, int i, u64) { F g; memcpy(g.ad, sh.ad, sizeof g.ad); int a = q.p[k], b = a + k; g.ad[a] ^= 1 << b; g.ad[b] ^= 1 << a; int S = 1 << a, fr = S; while (fr) { int w = 0; while (fr) { int x = __builtin_ctz(fr); fr &= fr - 1; w |= g.ad[x]; } fr = w & ~S; S |= fr; }
      int c1 = i, c2 = i + k; if (!(S >> c1 & 1)) swap(c1, c2); g.v = -1; H0[id][g.key(a, b, c1, c2)]++; if (pin) { g.v = 0; H1[id][g.key(a, b, c1, c2)]++; } }); }
  for (int i = 1; i < T; i++) { for (auto& x : H0[i]) H0[0][x.first] += x.second; for (auto& x : H1[i]) H1[0][x.first] += x.second; for (auto& x : R[i]) R[0][x.first] += x.second; }
  unordered_map<u64,u64> rep; for (u64 c : s.code) { Shape sh(s, c); if (!rep.count(sh.rooted())) { u64 f = sh.free(); if (!rep.count(f)) rep[f] = c; } }
  map<u64,u64> tr; for (auto& x : rep) { Shape sh(s, x.second); tr[sh.free()] = x.second; }
  auto str = [&](const Shape& A, int a, int b, int c1, int c2, int v) { string r; for (int x = 0; x < n; x++) for (int y = x + 1; y < n; y++) if (A.ad[x] >> y & 1) r += to_string(x) + "-" + to_string(y) + " "; return r + "| out " + to_string(a) + "-" + to_string(b) + " in " + to_string(c1) + "-" + to_string(c2) + (v >= 0 ? " v=" + to_string(v) : ""); };
  long tot0 = 0, bad0 = 0, tot1 = 0, bad1 = 0, badok = 0, sh0 = 0; unordered_set<u64> s0, s1; map<u64,int> perT; double share = 0; long ns = 0; vector<u32> cnt, cd; long totd = 0, badd = 0, t1d = 0, b1d = 0, b1dok = 0, bigd = 0; u32 best = ~0u; string bs;
  for (auto& x : tr) { Shape A(s, x.second); for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) if (A.ad[a] >> b & 1) { F g; memcpy(g.ad, A.ad, sizeof g.ad); g.ad[a] ^= 1 << b; g.ad[b] ^= 1 << a; int S = 1 << a, fr = S; while (fr) { int w = 0; while (fr) { int z = __builtin_ctz(fr); fr &= fr - 1; w |= g.ad[z]; } fr = w & ~S; S |= fr; }
      for (int c1 = 0; c1 < n; c1++) if (S >> c1 & 1) for (int c2 = 0; c2 < n; c2++) if (!(S >> c2 & 1) && !(c1 == a && c2 == b)) { g.v = -1; u64 k = g.key(a, b, c1, c2); bool dis = c1 != a && c2 != b; if (s0.insert(k).second) { tot0++; totd += dis; auto it = H0[0].find(k); if (it == H0[0].end()) { bad0++; badd += dis; if (show) printf("free %s %s\n", dis ? "disjoint" : "shared", str(A, a, b, c1, c2, -1).c_str()); } else { cnt.push_back(it->second / 2); if (dis) { cd.push_back(it->second / 2); if (it->second / 2 < best) best = it->second / 2, bs = str(A, a, b, c1, c2, -1); } } }
        if (!pin) continue;
        Shape B = A; B.ad[a] ^= 1 << b; B.ad[b] ^= 1 << a; B.ad[c1] |= 1 << c2; B.ad[c2] |= 1 << c1;
        for (int v = 0; v < n; v++) { g.v = v; u64 k1 = g.key(a, b, c1, c2); if (!s1.insert(k1).second) continue; tot1++; t1d += dis; if (H1[0].count(k1)) continue; bad1++; b1d += dis; bool ok = R[0].count(A.rooted(v)) && R[0].count(B.rooted(v)); if (ok) { badok++; b1dok += dis; if (show > 1) printf("fixed %s  (S %u, T %u labellings)\n", str(A, a, b, c1, c2, v).c_str(), R[0][A.rooted(v)], R[0][B.rooted(v)]); } } } } }
  sort(cnt.begin(), cnt.end()); printf("n=%d labellings %zu trees %zu | v free: moves %ld, never %ld, least count %u, median %u | v on 0: moves %ld, never %ld, of these with both ends labellable %ld\n", n, M, tr.size(), tot0, bad0, cnt[0], cnt[cnt.size() / 2], tot1, bad1, badok); sort(cd.begin(), cd.end()); printf("  e, f share no node: moves %ld, never %ld, least count %u, 1 percent point %u, median %u; thinnest %s | v on 0: moves %ld, never %ld, both ends labellable %ld\n", totd, badd, cd[0], cd[cd.size() / 100], cd[cd.size() / 2], bs.c_str(), t1d, b1d, b1dok); }
