// exact FAMILY n trees seed [labellings per pair] [cap on labellings]: exact repair numbers on sampled trees.
// T random (rooted at v), S = T with one random leaf not on v moved to v ("leaf") or a random branch re-hung anywhere ("any"). All labellings of S and T with
// v on 0 are listed (largest missing length first), then for random labellings L of S: h = least number of edges differing from a labelling of T.
#include <bits/stdc++.h>
#include <immintrin.h>
using namespace std; typedef vector<int> V; static mt19937_64 rng; static int rnd(int k) { return (rng() >> 33) % k; }
typedef array<unsigned char, 32> Pl;
struct Sol { int n, N; vector<V> ad; V pos, at; unsigned ms; vector<Pl> out; size_t cap; vector<V> tw; long nodes = 0;
  // twins: leaves of the same node; only the first unplaced one is tried, the lists are made duplicate-free at the end
  bool put(int x, int s, unsigned& sv) { sv = ms; for (int w : ad[x]) if (pos[w] >= 0) { int d = abs(pos[w] - s); if (!(ms >> d & 1)) { ms = sv; return false; } ms &= ~(1u << d); } pos[x] = s; at[s] = x; return true; }
  void un(int x, unsigned sv) { at[pos[x]] = -1; pos[x] = -1; ms = sv; }
  bool first(int x) { if (ad[x].size() != 1) return true; for (int y : ad[ad[x][0]]) if (ad[y].size() == 1 && pos[y] < 0) return y == x; return true; }
  void rec() { nodes++; if (out.size() >= cap) return; if (!ms) { for (int x = 0; x < n; x++) if (pos[x] < 0) return; Pl p; p.fill(0); for (int x = 0; x < n; x++) for (int y : ad[x]) if (x < y) p[abs(pos[x] - pos[y])] = min(pos[x], pos[y]); out.push_back(p); return; }
    int d = 31 - __builtin_clz(ms); unsigned s1, s2; for (int i = 0; i + d <= N; i++) { int a = at[i], b = at[i + d]; if (a >= 0 && b >= 0) continue;
      if (a >= 0 || b >= 0) { int w = a >= 0 ? a : b, s = a >= 0 ? i + d : i; for (int x : ad[w]) if (pos[x] < 0 && first(x) && put(x, s, s1)) { rec(); un(x, s1); } }
      else for (int x = 1; x < n; x++) if (pos[x] < 0 && first(x)) { if (!put(x, i, s1)) continue; for (int y : ad[x]) if (pos[y] < 0 && first(y) && put(y, i + d, s2)) { if (!(ms >> d & 1)) rec(); un(y, s2); } un(x, s1); } } }
  void all(const vector<V>& t, size_t c) { ad = t; n = t.size(); N = n - 1; pos.assign(n, -1); at.assign(n, -1); ms = ((1u << n) - 1) & ~1u; pos[0] = 0; at[0] = 0; out.clear(); cap = c; rec(); sort(out.begin(), out.end()); out.erase(unique(out.begin(), out.end()), out.end()); } };
static int same(const Pl& a, const Pl& b) { __m256i x = _mm256_loadu_si256((const __m256i*)a.data()), y = _mm256_loadu_si256((const __m256i*)b.data()); return __builtin_popcount(_mm256_movemask_epi8(_mm256_cmpeq_epi8(x, y))); }
int main(int c, char** a) { string f = a[1]; int n = atoi(a[2]), C = atoi(a[3]); rng.seed(atoi(a[4]) * 7919 + n); int R = c > 5 ? atoi(a[5]) : 40; size_t cap = c > 6 ? atol(a[6]) : 3000000; bool cub = f.substr(0, 3) == "cub", any = f.find("any") != string::npos; map<int,long> H; long tot = 0, sum = 0; int skipped = 0, none = 0; double lg = 0; V mx; map<int,int> HM; 
  for (int t = 0; t < C; t++) { vector<V> g(n); 
    if (cub) { V d(n); for (int i = 1; i < n; i++) { int p; do p = rnd(i); while (d[p] >= 3); g[p].push_back(i); g[i].push_back(p); d[p]++; d[i]++; } }
    else { V pr(n - 2), d(n, 1); for (int& x : pr) x = rnd(n), d[x]++; set<int> lf; for (int i = 0; i < n; i++) if (d[i] == 1) lf.insert(i); auto e = [&](int x, int y) { g[x].push_back(y); g[y].push_back(x); }; for (int x : pr) { int l = *lf.begin(); lf.erase(lf.begin()); e(l, x); if (--d[x] == 1) lf.insert(x); } e(*lf.begin(), *next(lf.begin())); }
    V big; for (int i = 0; i < n; i++) if (g[i].size() >= 3) big.push_back(i); if (big.empty()) { t--; continue; } int r = big[rnd(big.size())]; V id(n, -1), o = {r}, par(n); id[r] = 0; for (size_t i = 0; i < o.size(); i++) for (int y : g[o[i]]) if (id[y] < 0) id[y] = o.size(), par[id[y]] = i, o.push_back(y); vector<V> T(n); for (int i = 0; i < n; i++) for (int y : g[o[i]]) T[i].push_back(id[y]);
    V lv; for (int x = 1; x < n; x++) if (T[x].size() == 1 && par[x]) lv.push_back(x); if (lv.empty()) { t--; continue; } auto S = T; auto cut = [&](int x, int y) { S[x].erase(find(S[x].begin(), S[x].end(), y)); S[y].erase(find(S[y].begin(), S[y].end(), x)); };
    if (!any) { int x = lv[rnd(lv.size())]; cut(x, par[x]); S[x].push_back(0); S[0].push_back(x); } else { int x = 1 + rnd(n - 1); cut(x, par[x]); vector<char> in(n); V B = {x}; in[x] = 1; for (size_t i = 0; i < B.size(); i++) for (int y : S[B[i]]) if (!in[y]) in[y] = 1, B.push_back(y); int u, z; do u = rnd(n), z = B[rnd(B.size())]; while (in[u] || (cub && (S[u].size() > 2 || S[z].size() > 2))); S[u].push_back(z); S[z].push_back(u); }
    Sol A, B; A.all(S, cap); if (A.out.size() >= cap) { skipped++; continue; } B.all(T, cap); if (B.out.size() >= cap) { skipped++; continue; } if (A.out.empty() || B.out.empty()) { none++; continue; } lg += log(B.out.size()); int m = 0; 
    for (int q = 0; q < R; q++) { const Pl& L = A.out[rnd(A.out.size())]; int b = 0; for (auto& p : B.out) b = max(b, same(L, p)); int h = 32 - b; H[h]++; sum += h; tot++; m = max(m, h); } HM[m]++; }
  printf("%s n %d: trees %d (too many labellings %d, none %d), typical number of labellings %.0f, mean repair %.3f |", f.c_str(), n, C, skipped, none, exp(lg / max(1, C - skipped - none)), sum / (double)tot); for (auto& h : H) printf(" %d:%.1f%%", h.first, 100. * h.second / tot); printf(" | worst per pair:"); for (auto& h : HM) printf(" %d:%d", h.first, h.second); puts(""); }
