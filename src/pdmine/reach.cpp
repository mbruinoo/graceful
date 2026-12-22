// reach.cpp N MOVES: which rooted trees (T, v), ANY v, have a P line that can be made from the single edge by the listed moves with a P line at every step.
// s = one leaf, p = a true pair, c = clean sets of 3 or 4 leaves, g = gluing at a throat (both parts in the class), A = a missed pair becomes a base
// Reads out/P<n>.bin of all.cpp. Prints per size: rooted trees with a P line, missed; the same for v of degree >= 4, v of largest degree (d3 = degree 3 and largest, etc.)
#include "../pdstep/pd.h"
#include <thread>
#include <atomic>
struct Rec { u64 t, k; };
static vector<u64> S[20]; static bool has(int m, u64 k) { return binary_search(S[m].begin(), S[m].end(), k); }
static Line mirror(const Line& L) { Line R; R.m = L.m; for (int d = 1; d < L.m; d++) R.a[d] = L.m - 1 - L.a[d] - d; return R; }
int main(int c, char** v) { int N = atoi(v[1]); string mv = v[2]; auto M = [&](char x) { return mv.find(x) != string::npos; }; { Line L; L.m = 2; L.a[1] = 0; S[2].push_back(key(L)); }
  for (int m = 3; m <= N; m++) { FILE* o = fopen(("out/P" + to_string(m) + ".bin").c_str(), "rb"); fseek(o, 0, 2); vector<Rec> R(ftell(o) / 16); rewind(o); fread(R.data(), 16, R.size(), o); fclose(o); vector<char> in(R.size(), 0); atomic<size_t> nx{0}; vector<thread> th;
    for (int k = 0; k < 4; k++) th.emplace_back([&] { size_t b; Line Q; Info I; Peel P; while ((b = nx.fetch_add(512)) < R.size()) for (size_t i = b; i < min(b + 512, R.size()); i++) { Line L = unkey(R[i].k, m); I.build(L); bool g = false; auto ok = [&](u32 D) { return take(L, I, D, Q) && has(Q.m, key(Q)); };
      if (M('s')) for (int j = 0; j < I.nl && !g; j++) g = ok(1u << I.lf[j]);
      if (!g && M('p')) { peel(L, I, P, true); for (auto& q : P.pr) if (ok(1u << q.first | 1u << q.second)) { g = true; break; } }
      if (!g && M('c')) for (int a = 0; a < I.nl && !g; a++) for (int b2 = 0; b2 < a && !g; b2++) for (int e = 0; e < b2 && !g; e++) { u32 F = 1u << I.lf[a] | 1u << I.lf[b2] | 1u << I.lf[e]; if (clean(L, I, F) && ok(F)) { g = true; break; } for (int f = 0; f < e; f++) { u32 G = F | 1u << I.lf[f]; if (clean(L, I, G) && ok(G)) { g = true; break; } } }
      if (!g && M('g')) { int lo = L.a[1], hi = lo + 1; for (int h = 3; h < m - 1; h++) { int d = h - 1; lo = min(lo, L.a[d]); hi = max(hi, L.a[d] + d); if (hi - lo != h - 1) { if (hi - lo > h - 1) { } continue; } for (int s = 0; s < 2 && !g; s++) { int w = s ? hi : lo; if (lo == 0 ) break; bool good = true; for (int e = h; e < m && good; e++) for (int z : {L.a[e], L.a[e] + e}) if (z >= lo && z <= hi && z != w) good = false; if (!good) continue; u32 D = 0; for (int z = lo; z <= hi; z++) if (z != w) D |= 1u << z; if (!ok(D)) continue; Line H; H.m = h; for (int e = 1; e < h; e++) H.a[e] = L.a[e] - lo; if (s) H = mirror(H); if (has(h, key(H))) g = true; } if (g) break; } }
      in[i] = g; } }); for (auto& t : th) t.join();
    long T = 0, B = 0, T4 = 0, B4 = 0, Tm = 0, Bm = 0, cnt = 0; map<int, int> by; vector<string> ms; for (size_t i = 0; i < R.size();) { size_t j = i; bool g = false; for (; j < R.size() && R[j].t == R[i].t; j++) if (in[j]) g = true, S[m].push_back(R[j].k), cnt++; Info I; I.build(unkey(R[i].k, m)); bool mx = I.maxroot(); int d = I.deg[0]; T++; T4 += d >= 4; Tm += mx; if (!g) { B++; B4 += d >= 4; Bm += mx; if (mx || d >= 4) by[d]++, ms.push_back(I.str() + (mx ? ":max" : ":4")); if (M('A')) for (size_t z = i; z < j; z++) S[m].push_back(R[z].k); } i = j; } sort(S[m].begin(), S[m].end());
    printf("n %d P-lines %zu in class %ld | all v: %ld missed %ld | degree>=4: %ld missed %ld | largest degree: %ld missed %ld |", m, R.size(), cnt, T, B, T4, B4, Tm, Bm); for (auto& q : by) printf(" d%d:%d", q.first, q.second); for (size_t i = 0; i < ms.size() && i < 4; i++) printf(" %s", ms[i].c_str()); puts(""); fflush(stdout); } }
