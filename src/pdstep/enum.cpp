// enum.cpp N: every graceful line on N slots with slot 0 of largest degree; writes the PD lines (key, tree hash) to out/pd<N>.bin sorted by tree, prints counts
#include "pd.h"
#include <thread>
#include <mutex>
#include <atomic>
struct Rec { u64 t, k; };
struct E { int m; Line L; int deg[33]; vector<Rec> out; long all = 0, mx = 0; 
  void leaf() { all++; for (int i = 1; i < m; i++) if (deg[i] > deg[0]) return; mx++; Info I; I.build(L); Peel P; peel(L, I, P); if (P.pd) out.push_back({I.h[0], key(L)}); }
  void rec(int d, const u32* c) { if (!d) { leaf(); return; } for (int i = 1; i < m; i++) if (deg[i] > deg[0] + d) return; for (int x = 0; x + d < m; x++) { int y = x + d; if (c[x] >> y & 1) continue; u32 n[16]; u32 u = c[x] | c[y]; memcpy(n, c, 4 * m); for (u32 r = u; r; r &= r - 1) n[__builtin_ctz(r)] = u; L.a[d] = x; deg[x]++; deg[y]++; rec(d - 1, n); deg[x]--; deg[y]--; } } };
struct Task { vector<int> a; };
int main(int c, char** v) { int m = atoi(v[1]); vector<vector<int>> ts{{}}; for (int d = m - 1; d > max(0, m - 6); d--) { vector<vector<int>> t2; for (auto& t : ts) for (int x = 0; x + d < m; x++) { auto q = t; q.push_back(x); t2.push_back(q); } ts = t2; }
  atomic<size_t> nx{0}; mutex mu; vector<Rec> all; long A = 0, M = 0; vector<thread> th; for (int k = 0; k < 4; k++) th.emplace_back([&] { E e; e.m = m; e.L.m = m; size_t i; while ((i = nx++) < ts.size()) { fill(e.deg, e.deg + 33, 0); u32 n[16]; for (int j = 0; j < m; j++) n[j] = 1u << j; int d = m - 1; bool ok = true; for (int x : ts[i]) { int y = x + d; if (n[x] >> y & 1) { ok = false; break; } u32 u = n[x] | n[y]; for (u32 r = u; r; r &= r - 1) n[__builtin_ctz(r)] = u; e.L.a[d] = x; e.deg[x]++; e.deg[y]++; d--; } if (ok) e.rec(d, n); } lock_guard<mutex> g(mu); A += e.all; M += e.mx; all.insert(all.end(), e.out.begin(), e.out.end()); vector<Rec>().swap(e.out); }); for (auto& t : th) t.join();
  sort(all.begin(), all.end(), [](const Rec& a, const Rec& b) { return a.t != b.t ? a.t < b.t : a.k < b.k; }); long T = 0; for (size_t i = 0; i < all.size(); i++) T += !i || all[i].t != all[i - 1].t; string f = "out/pd" + to_string(m) + ".bin"; FILE* o = fopen(f.c_str(), "wb"); fwrite(all.data(), sizeof(Rec), all.size(), o); fclose(o); printf("n %d lines %ld largest-root %ld PD-lines %zu pairs-with-PD %ld\n", m, A, M, all.size(), T); }
