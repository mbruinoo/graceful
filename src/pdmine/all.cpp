// all.cpp N: every graceful line on N slots, any node v on slot 0. Writes ALL P lines (key, tree hash) sorted by tree to out/P<N>.bin and, per rooted tree, "tree lines P-lines" to out/T<N>.txt
// P line: every leaf class (symmetries fixing v) comes off alone or in a true pair. Uses ../pdstep/pd.h
#include "../pdstep/pd.h"
#include <thread>
#include <mutex>
#include <atomic>
struct Rec { u64 t, k; };
struct Tr { long n = 0, p = 0; u64 k = 0; };
struct E { int m; Line L; vector<Rec> out; unordered_map<u64, Tr> T; long all = 0;
  void leaf() { all++; Info I; I.build(L); Peel P; peel(L, I, P); auto& t = T[I.h[0]]; if (!t.n) t.k = key(L); t.n++; if (P.pd) { t.p++; out.push_back({I.h[0], key(L)}); } }
  void rec(int d, const u32* c) { if (!d) { leaf(); return; } for (int x = 0; x + d < m; x++) { int y = x + d; if (c[x] >> y & 1) continue; u32 n[16]; u32 u = c[x] | c[y]; memcpy(n, c, 4 * m); for (u32 r = u; r; r &= r - 1) n[__builtin_ctz(r)] = u; L.a[d] = x; rec(d - 1, n); } } };
int main(int c, char** v) { int m = atoi(v[1]); vector<vector<int>> ts{{}}; for (int d = m - 1; d > max(0, m - 6); d--) { vector<vector<int>> t2; for (auto& t : ts) for (int x = 0; x + d < m; x++) { auto q = t; q.push_back(x); t2.push_back(q); } ts = t2; }
  atomic<size_t> nx{0}; mutex mu; vector<Rec> all; unordered_map<u64, Tr> G; long A = 0; vector<thread> th;
  for (int k = 0; k < 4; k++) th.emplace_back([&] { E e; e.m = m; e.L.m = m; size_t i; while ((i = nx++) < ts.size()) { u32 n[16]; for (int j = 0; j < m; j++) n[j] = 1u << j; int d = m - 1; bool ok = true; for (int x : ts[i]) { int y = x + d; if (n[x] >> y & 1) { ok = false; break; } u32 u = n[x] | n[y]; for (u32 r = u; r; r &= r - 1) n[__builtin_ctz(r)] = u; e.L.a[d] = x; d--; } if (ok) e.rec(d, n); }
    lock_guard<mutex> g(mu); A += e.all; all.insert(all.end(), e.out.begin(), e.out.end()); vector<Rec>().swap(e.out); for (auto& q : e.T) { auto& t = G[q.first]; t.n += q.second.n; t.p += q.second.p; t.k = q.second.k; } });
  for (auto& t : th) t.join(); sort(all.begin(), all.end(), [](const Rec& a, const Rec& b) { return a.t != b.t ? a.t < b.t : a.k < b.k; });
  FILE* o = fopen(("out/P" + to_string(m) + ".bin").c_str(), "wb"); fwrite(all.data(), sizeof(Rec), all.size(), o); fclose(o); o = fopen(("out/T" + to_string(m) + ".txt").c_str(), "w"); long z = 0; for (auto& q : G) { Info I; I.build(unkey(q.second.k, m)); fprintf(o, "%s %ld %ld\n", I.str().c_str(), q.second.n, q.second.p); z += !q.second.p; } fclose(o);
  printf("n %d lines %ld P-lines %zu rooted trees with a line %zu, of these without P line %ld\n", m, A, all.size(), G.size(), z); }
