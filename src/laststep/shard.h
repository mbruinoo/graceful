// shard.h: lines.cpp enumeration, threaded. Lines with v on slot 0, class A. S[m] is 256 hash maps line -> flag byte.
#define NOMAIN
#include "../whyend/lines.cpp"
#include <thread>
#include <mutex>
#include <atomic>
typedef unsigned int u32; typedef vector<vector<int>> VV;
static const int SH = 256; static const int NT = 4;
struct SSet { vector<Set> h; SSet() : h(SH) {} static int sh(const L& x) { return H()(x) >> 40 & (SH - 1); }
  const u8* find(const L& x) const { auto& s = h[sh(x)]; auto i = s.find(x); return i == s.end() ? nullptr : &i->second; }
  size_t size() const { size_t t = 0; for (auto& s : h) t += s.size(); return t; } void clear() { vector<Set>(SH).swap(h); } };
template <class F> static void par(F f) { atomic<int> nx{0}; vector<thread> t; for (int i = 0; i < NT; i++) t.emplace_back([&, i] { int s; while ((s = nx++) < SH) f(s, i); }); for (auto& x : t) x.join(); }
static void grow(vector<SSet>& S, int m, int N) { static mutex mu[MX + 1][SH];   // push all moves out of S[m]
  par([&](int s, int) { vector<vector<L>> b1(SH), b2(SH); auto fl = [&](int M, int d, vector<L>& b) { lock_guard<mutex> g(mu[M][d]); auto& t = S[M].h[d]; for (auto& x : b) t.emplace(x, 8); b.clear(); };
    for (auto& it : S[m].h[s]) moves(it.first, m, [&](const L& y, int, int sz, int s0, int) { if (m + sz > N || s0 == 0) return; int d = SSet::sh(y); auto& b = (sz == 1 ? b1 : b2)[d]; b.push_back(y); if (b.size() >= 256) fl(m + sz, d, b); });
    for (int d = 0; d < SH; d++) { if (b1[d].size()) fl(m + 1, d, b1[d]); if (b2[d].size()) fl(m + 2, d, b2[d]); } }); }
// one rooted tree, held per thread
struct Tr { VV AD; u64 HV[MX + 1]; int PAR[MX + 1];
  u64 dfsh(int c, int p) { u64 s = 0x1234567; PAR[c] = p; for (int y : AD[c]) if (y != p) s += mix(dfsh(y, c) + 0x9e3779b97f4a7c15ULL); HV[c] = s; return mix(s); }
  u64 marked(int w) { u64 old = mix(HV[w]), nw = mix(HV[w] ^ 0x5bd1e995a7c3f1ULL); int c = w; while (PAR[c] >= 0) { int p = PAR[c]; u64 s = HV[p] - mix(old + 0x9e3779b97f4a7c15ULL) + mix(nw + 0x9e3779b97f4a7c15ULL); old = mix(HV[p]); nw = mix(s); c = p; } return nw; }
  string mstr(int c, int p, int w) { vector<string> k; for (int y : AD[c]) if (y != p) k.push_back(mstr(y, c, w)); sort(k.rbegin(), k.rend()); string s = c == w ? "[" : "("; for (auto& x : k) s += x; return s + (c == w ? "]" : ")"); } };
// remove the dots in mask (leaves, none on slot 0) and close up; true if the rest is graceful
static bool cut(const L& x, int m, int mask, int k, L& y) { memset(y.a, 0, MX); int up[MX + 1], c = 0; for (int s = 0; s < m; s++) { up[s] = s - c; c += mask >> s & 1; } u32 used = 0;
  for (int d = 1; d < m; d++) { int a = x.a[d], b = a + d; if ((mask >> a & 1) || (mask >> b & 1)) continue; int l = up[b] - up[a]; if (l < 1 || l >= m - k || (used >> l & 1)) return false; used |= 1u << l; y.a[l] = up[a]; } return true; }
// slots and parents of a line, by slot
static string show(const L& x, int m) { string s; for (int d = 1; d < m; d++) s += (d > 1 ? " " : "") + to_string(x.a[d]) + "-" + to_string(x.a[d] + d); return s; }
