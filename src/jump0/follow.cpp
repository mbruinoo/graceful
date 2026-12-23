// follow n [minv]: for every rooted tree T (v on slot 0, not the star), the follow number c(T).
//  T-: take a branch off its place and hang it on v by any of its nodes (one more edge at v).
//  F(T-,T) = max over labellings of T- of the jumps to the nearest labelling of T (through all labellings); c(T) = min over T-.
//  also: near(T) = min over T- of the MIN distance (1 = some labelling of T is one jump from one of T-), star(T) = jumps from the star.
#include "core.h"
#include <thread>
#include <mutex>
#include <atomic>
struct G { int n; vector<int> ad[16]; };
static pair<u64,int> cf(const G& g, int x, int p) { vector<pair<u64,int>> ch; for (int y : g.ad[x]) if (y != p) ch.push_back(cf(g, y, x)); sort(ch.begin(), ch.end(), [](auto& u, auto& v) { return u.second != v.second ? u.second > v.second : u.first > v.first; }); u64 c = 1; int l = 1; for (auto& q : ch) { c = c << q.second | q.first; l += q.second; } return {c << 1, l + 1}; }
static G parse(u64 c, int n) { G g; g.n = n; string s = name(c); vector<int> st; int k = 0; for (char h : s) if (h == '(') { if (st.size()) { g.ad[st.back()].push_back(k); g.ad[k].push_back(st.back()); } st.push_back(k++); } else st.pop_back(); return g; }
int main(int c, char** a) {
  Space s; int n = atoi(a[1]), mv = c > 2 ? atoi(a[2]) : 3; s.build(n); int M = s.code.size(); vector<u32> off(M + 1), to; vector<int> sh(M); unordered_map<u64,int> id; vector<u64> cd; vector<vector<u32>> L;
  for (int i = 0; i < M; i++) { off[i] = to.size(); s.jumps(s.code[i], [&](int, int, u64 d) { to.push_back(s.find(d)); }); u64 r = Shape(s, s.code[i]).rooted(); auto it = id.emplace(r, cd.size()); if (it.second) { cd.push_back(r); L.push_back({}); } sh[i] = it.first->second; L[sh[i]].push_back(i); } off[M] = to.size();
  int K = cd.size(); struct Res { int c = 99, near = 99, star = 0, best = -1, any = 0, ntm = 0; double avg = 0; }; vector<Res> R(K); atomic<int> nx(0); int st = s.find(0); atomic<int> missing(0);
  auto work = [&] { vector<u8> d(M); vector<u32> q; q.reserve(M); for (int t; (t = nx++) < K;) { G g = parse(cd[t], n); if ((int)g.ad[0].size() < mv || (int)g.ad[0].size() == n - 1) continue;
      set<int> pre; for (int x = 1; x < n; x++) for (int y : g.ad[x]) { // edge x-y with y the parent of x, y != 0
          if (y > x || y == 0) continue; G h = g; auto er = [&](int u, int w) { auto& v = h.ad[u]; v.erase(find(v.begin(), v.end(), w)); }; er(x, y); er(y, x); vector<int> B = {x}; vector<char> in(n); in[x] = 1; for (size_t i = 0; i < B.size(); i++) for (int z : h.ad[B[i]]) if (!in[z]) in[z] = 1, B.push_back(z);
          for (int z : B) { h.ad[0].push_back(z); h.ad[z].push_back(0); auto it = id.find(cf(h, 0, -1).first); if (it != id.end()) pre.insert(it->second); else missing++; h.ad[0].pop_back(); h.ad[z].pop_back(); } }
      fill(d.begin(), d.end(), 255); q.clear(); for (u32 i : L[t]) d[i] = 0, q.push_back(i); for (size_t h = 0; h < q.size(); h++) for (u32 e = off[q[h]]; e < off[q[h] + 1]; e++) if (d[to[e]] == 255) d[to[e]] = d[q[h]] + 1, q.push_back(to[e]);
      Res r; r.star = d[st]; r.ntm = pre.size(); double bestavg = 0; for (int p : pre) { int mx = 0, mn = 99; double sum = 0; for (u32 i : L[p]) mx = max<int>(mx, d[i]), mn = min<int>(mn, d[i]), sum += d[i]; r.near = min(r.near, mn); r.any = max(r.any, mx); sum /= L[p].size(); if (mx < r.c || (mx == r.c && sum < bestavg)) r.c = mx, r.best = p, bestavg = sum; } r.avg = bestavg; R[t] = r; } };
  vector<thread> th; for (int i = 0; i < 4; i++) th.emplace_back(work); for (auto& x : th) x.join();
  map<int,int> hc, hn, hs, ha; int tot = 0, w = 0; double sa = 0; for (int t = 0; t < K; t++) if (R[t].ntm) { tot++; hc[R[t].c]++; hn[R[t].near]++; hs[R[t].star]++; ha[R[t].any]++; w = max(w, R[t].c); sa += R[t].avg; }
  auto pr = [&](const char* m, map<int,int>& h) { printf("  %-34s", m); for (auto& x : h) printf(" %d:%d", x.first, x.second); puts(""); };
  printf("n %d, v with %d or more edges, trees %d (T- without labelling: %d)\n", n, mv, tot, (int)missing); pr("follow number c(T)", hc); pr("nearest pair T-,T", hn); pr("worst T- instead of best", ha); pr("jumps from the star", hs); printf("  mean over T of the mean distance from the best T-: %.2f\n", sa / tot);
  int k = 0; for (int t = 0; t < K; t++) if (R[t].ntm && R[t].c == w && k++ < 6) printf("  worst: %s (%zu labellings) from %s (%zu)\n", name(cd[t]).c_str(), L[t].size(), name(cd[R[t].best]).c_str(), L[R[t].best].size());
  k = 0; for (int t = 0; t < K; t++) if (R[t].ntm && R[t].near > 1 && k++ < 6) printf("  no pair one jump apart: %s (%zu labellings), nearest %d\n", name(cd[t]).c_str(), L[t].size(), R[t].near);
}
