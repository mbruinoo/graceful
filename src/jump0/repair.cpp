// repair n cap minv: for every ordered pair (S,T) of rooted trees one re-hang apart (both within the degree limits), and every labelling L of S:
//  h(L,T) = least number of edges to put down differently to get a labelling of T with v on slot 0.
// "every pair": over all S,T; "best S": max over L, least over S, per T, for S with larger degree sum (closer to v) - see order.
#include "core.h"
#include <thread>
#include <atomic>
struct G { int n; vector<int> ad[16]; };
static pair<u64,int> cf(const G& g, int x, int p) { vector<pair<u64,int>> ch; for (int y : g.ad[x]) if (y != p) ch.push_back(cf(g, y, x)); sort(ch.begin(), ch.end(), [](auto& u, auto& v) { return u.second != v.second ? u.second > v.second : u.first > v.first; }); u64 c = 1; int l = 1; for (auto& q : ch) { c = c << q.second | q.first; l += q.second; } return {c << 1, l + 1}; }
static G parse(u64 c, int n) { G g; g.n = n; string s = name(c); vector<int> st; int k = 0; for (char h : s) if (h == '(') { if (st.size()) { g.ad[st.back()].push_back(k); g.ad[k].push_back(st.back()); } st.push_back(k++); } else st.pop_back(); return g; }
int main(int c, char** a) {
  Space s; int n = atoi(a[1]); s.build(n, atoi(a[2]), c > 3 ? atoi(a[3]) : 1); int M = s.code.size(); unordered_map<u64,int> id; vector<u64> cd; vector<vector<u64>> L;
  for (u64 x : s.code) { u64 r = Shape(s, x).rooted(); auto it = id.emplace(r, cd.size()); if (it.second) cd.push_back(r), L.push_back({}); L[it.first->second].push_back(x); }
  int K = cd.size(); const u64 m1 = 0x1111111111111111ull; auto ham = [&](u64 x, u64 y) { u64 d = x ^ y; d |= d >> 1; d |= d >> 2; return __builtin_popcountll(d & m1); };
  struct Q { vector<long> h = vector<long>(20), pm = vector<long>(20); int best = 99, bs = -1, worst = 0, ws = -1; long sum = 0, cnt = 0; }; vector<Q> R(K); vector<vector<pair<int,int>>> in_(K); atomic<int> nx(0);
  auto work = [&] { for (int t; (t = nx++) < K;) { G g = parse(cd[t], n); set<int> nb; int pa[16]; pa[0] = -1; for (int x = 1; x < n; x++) for (int y : g.ad[x]) if (y < x) pa[x] = y;
      for (int x = 1; x < n; x++) { G h = g; int y = pa[x]; auto er = [&](int u, int w) { auto& v = h.ad[u]; v.erase(find(v.begin(), v.end(), w)); }; er(x, y); er(y, x); vector<int> B = {x}; vector<char> in(n); in[x] = 1; for (size_t i = 0; i < B.size(); i++) for (int z : h.ad[B[i]]) if (!in[z]) in[z] = 1, B.push_back(z);
        for (int u = 0; u < n; u++) if (!in[u] && (int)h.ad[u].size() < s.cap) for (int z : B) if ((int)h.ad[z].size() < s.cap) { h.ad[u].push_back(z); h.ad[z].push_back(u); auto it = id.find(cf(h, 0, -1).first); if (it != id.end() && it->second != t) nb.insert(it->second); h.ad[u].pop_back(); h.ad[z].pop_back(); } }
      Q r; auto& W = L[t]; for (int p : nb) { int mx = 0; for (u64 x : L[p]) { int b = 99; for (u64 y : W) { int d = ham(x, y); if (d < b) { b = d; if (b == 1) break; } } r.h[b]++; r.sum += b; r.cnt++; mx = max(mx, b); } r.pm[mx]++; in_[t].push_back({p, mx}); if (mx < r.best) r.best = mx, r.bs = p; if (mx > r.worst) r.worst = mx, r.ws = p; } R[t] = r; } };
  vector<thread> th; for (int i = 0; i < 4; i++) th.emplace_back(work); for (auto& x : th) x.join();
  vector<long> H(20), PM(20); map<int,int> hb; int w = 0, wb = 0; long sum = 0, cnt = 0; for (auto& r : R) if (r.cnt) { for (int i = 0; i < 20; i++) H[i] += r.h[i], PM[i] += r.pm[i]; hb[r.best]++; w = max(w, r.worst); wb = max(wb, r.best); sum += r.sum; cnt += r.cnt; }
  printf("n %d cap %d minv %d: labellings %d, rooted trees %d, (labelling, target) pairs %ld, mean repair %.3f\n  repair size:", n, s.cap, s.minv, M, K, cnt, sum / (double)cnt); for (int i = 0; i < 20; i++) if (H[i]) printf(" %d:%.3f%%", i, 100. * H[i] / cnt);
  printf("\n  worst labelling, best neighbour S per T:"); for (auto& x : hb) printf(" %d:%d", x.first, x.second); puts(""); int k = 0;
  for (int t = 0; t < K; t++) if (R[t].cnt && R[t].worst == w && k++ < 4) printf("  worst %d: %s (%zu labellings) from %s (%zu)\n", w, name(cd[t]).c_str(), L[t].size(), name(cd[R[t].ws]).c_str(), L[R[t].ws].size());
  // bottleneck: base = the star (no cap) or all caterpillars (cap 3, or a[4] = 1)
  bool cat = s.cap < n - 1 || (c > 4 && atoi(a[4])); vector<char> done(K); int nb = 0;
  for (int t = 0; t < K; t++) { G g = parse(cd[t], n); bool ok = true; if (cat) { for (int x = 0; x < n; x++) { int k = 0; for (int y : g.ad[x]) k += g.ad[y].size() > 1; ok &= k <= 2 || g.ad[x].size() == 1; } } else ok = (int)g.ad[0].size() == n - 1; done[t] = ok; nb += ok; }
  printf("  base %d trees (%s); reached with c-safe steps:", nb, cat ? "caterpillars" : "star"); int B = 0, tot = nb; vector<int> last;
  for (int cc = 1; cc < 20 && tot < K; cc++) { bool ch = true; last.clear(); while (ch) { ch = false; for (int t = 0; t < K; t++) if (!done[t]) for (auto& e : in_[t]) if (e.second <= cc && done[e.first]) { done[t] = 1; tot++; ch = true; last.push_back(t); break; } } printf(" %d:%d", cc, tot); B = cc; }
  printf(" of %d. Bottleneck B = %d\n", K, B); for (int i = 0; i < (int)last.size() && i < 5; i++) printf("    needs %d: %s (%zu labellings)\n", B, name(cd[last[i]]).c_str(), L[last[i]].size());
}
