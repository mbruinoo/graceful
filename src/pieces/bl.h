// bl.h: all class-A lines with v on slot 0, all trees at once, by size. Copied from src/whyend/lines.cpp and src/laststep/shard.h, plus the universal flag.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef unsigned char u8;
static const int MX = 16; struct L { u8 a[MX]; bool operator==(const L& o) const { return !memcmp(a, o.a, MX); } };   // a[d] = left slot of the bracket of length d
struct H { size_t operator()(const L& x) const { u64 h[2]; memcpy(h, x.a, 16); u64 r = h[0] * 0x9e3779b97f4a7c15ULL ^ (h[1] + 0x7f4a7c15) * 0xbf58476d1ce4e5b9ULL; r ^= r >> 29; r *= 0x94d049bb133111ebULL; return r ^ (r >> 32); } };
typedef unordered_map<L, u8, H> Set;
static L canon(const L& x, int m) { L y; memset(y.a, 0, MX); for (int d = 1; d < m; d++) y.a[d] = m - 1 - d - x.a[d]; return memcmp(x.a, y.a, MX) <= 0 ? x : y; }
static u64 mix(u64 x) { x ^= x >> 30; x *= 0xbf58476d1ce4e5b9ULL; x ^= x >> 27; x *= 0x94d049bb133111ebULL; return x ^ (x >> 31); }
static u64 rhash(const vector<vector<int>>& A, int c, int p) { u64 s = 0x1234567; for (int y : A[c]) if (y != p) s += mix(rhash(A, y, c) + 0x9e3779b97f4a7c15ULL); return mix(s); }
static string rstr(const vector<vector<int>>& A, int c, int p) { vector<string> k; for (int y : A[c]) if (y != p) k.push_back(rstr(A, y, c)); sort(k.rbegin(), k.rend()); string s = "("; for (auto& x : k) s += x; return s + ")"; }
static void adj(const L& x, int m, vector<vector<int>>& A) { A.assign(m, {}); for (int d = 1; d < m; d++) { A[x.a[d]].push_back(x.a[d] + d); A[x.a[d] + d].push_back(x.a[d]); } }
// all moves out of a line of m dots; cb(new line, class bits allowed for the move, size, slots, parents(new slots))
template <class F> static void moves(const L& x, int m, F cb) {
  int k[MX + 2]; for (int g = 0; g <= m; g++) { int c = 0, mn = 99; for (int d = 1; d < m; d++) if (x.a[d] < g && g <= x.a[d] + d) { c++; mn = min(mn, d); }
    bool sorted = c == 0 || mn == m - c; k[g] = c; if (!sorted) continue; int D = m - c;
    for (int side = 0; side < 2; side++) { int p = side ? g + D - 1 : g - D; if (p < 0 || p >= m) continue;
      L y; memset(y.a, 0, MX); for (int d = 1; d < m; d++) { int a = x.a[d], b = a + d; a += a >= g; b += b >= g; y.a[b - a] = a; } y.a[D] = min(g, p + (p >= g)); if (D == 0) continue; cb(y, 15, 1, g, -1); } }
  int M = m + 2;
  for (int s0 = 0; s0 < M; s0++) for (int s1 = s0 + 1; s1 < M; s1++) { int A[MX], Bb[MX]; u8 used[MX + 2] = {0}; bool ok = true;
    auto up = [&](int s) { int t = s; if (t >= s0) t++; if (t >= s1) t++; return t; };
    for (int d = 1; d < m && ok; d++) { A[d] = up(x.a[d]); Bb[d] = up(x.a[d] + d); int l = Bb[d] - A[d]; if (used[l]++) ok = false; } if (!ok) continue;
    int e[2], ne = 0; for (int l = 1; l < M; l++) if (!used[l]) e[ne++] = l;
    for (int pr = 0; pr < 2; pr++) for (int sa = -1; sa <= 1; sa += 2) for (int sb = -1; sb <= 1; sb += 2) { int p0 = s0 + sa * e[pr], p1 = s1 + sb * e[1 - pr];
      if (p0 < 0 || p0 >= M || p1 < 0 || p1 >= M || p0 == s1 || p1 == s0) continue;
      L y; memset(y.a, 0, MX); for (int d = 1; d < m; d++) y.a[Bb[d] - A[d]] = A[d]; y.a[e[pr]] = min(s0, p0); y.a[e[1 - pr]] = min(s1, p1);
      int bits = 8; bool dec = false; for (int o = 0; o < 2; o++) { int q = o ? s0 : s1;   // q = the dot added second; look at the line without it
        int cnt[MX + 1] = {0}, bad = 0, dup = -1, miss = -1, lx = 0, ly = o ? e[pr] : e[1 - pr];
        for (int d = 1; d < M; d++) { int a = y.a[d], b = a + d; if (a == q || b == q) continue; int l = d - (a < q && q < b); cnt[l]++; if (d == (o ? e[1 - pr] : e[pr])) lx = l; }
        for (int l = 1; l <= M - 2; l++) { if (cnt[l] == 1) continue; if (cnt[l] == 2 && dup < 0) dup = l; else if (cnt[l] == 0 && miss < 0) miss = l; else bad++; } if (cnt[M - 1]) bad++;
        if (bad) continue; if (dup < 0 && miss < 0) dec = true; else if (dup >= 0 && miss >= 0) { bits |= 4; if (miss == dup + 1 && lx == dup && ly == dup + 2) bits |= 6; } }
      if (dec) continue;   // two single inserts: reached through the graceful middle line
      cb(y, bits, 2, s0, s1); } } }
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

// ---- added here ----
// labelled hash and string: the marks tell apart v's far-end child u, a leaf y, a dot w, ...
struct Mark { int at; char sym; };
static u64 lhash(const VV& A, int c, int p, const u8* lab) { u64 s = 0x1234567 + 0x9e37ULL * lab[c]; for (int y : A[c]) if (y != p) s += mix(lhash(A, y, c, lab) + 0x9e3779b97f4a7c15ULL); return mix(s); }
static const char* OP = "([{"; static const char* CL = ")]}";   // label 1 = [ ], label 2 = { }
static string lstr(const VV& A, int c, int p, const u8* lab) { vector<string> k; for (int y : A[c]) if (y != p) k.push_back(lstr(A, y, c, lab)); sort(k.rbegin(), k.rend()); string s(1, OP[lab[c]]); for (auto& x : k) s += x; return s + CL[lab[c]]; }
struct Pred { L z; int k, y, q; };   // smaller line, leaves taken out (q = -1 for a single)
// all class-A predecessors of x: single leaves, and pairs that are not two singles
static void preds(const L& x, int m, const vector<int>& lf, const vector<SSet>& S, vector<Pred>& out, vector<u8>& fl) { out.clear(); fl.clear(); L z, t; u32 one = 0;
  for (int y : lf) if (cut(x, m, 1 << y, 1, z)) { one |= 1u << y; if (auto p = S[m - 1].find(z)) { out.push_back({z, 1, y, -1}); fl.push_back(*p); } }
  if (m >= 4) for (size_t a = 0; a < lf.size(); a++) for (size_t b = a + 1; b < lf.size(); b++) { int y = lf[a], q = lf[b]; if ((one >> y & 1) || (one >> q & 1)) continue; if (!cut(x, m, 1 << y | 1 << q, 2, z)) continue; if (auto p = S[m - 2].find(z)) { out.push_back({z, 2, y, q}); fl.push_back(*p); } } }
static void leaves(const VV& A, int m, vector<int>& lf) { lf.clear(); for (int y = 1; y < m; y++) if (A[y].size() == 1) lf.push_back(y); }
// universal: every leaf orbit of (T, v) other than the spares has a member that peels last.  U = bit 0 of the flag, bit 3 = buildable
static bool isU(Tr& T, const vector<int>& lf, const vector<Pred>& P) { u32 g = 0; for (auto& p : P) { g |= 1u << p.y; if (p.q >= 0) g |= 1u << p.q; } u64 need[MX], have[MX]; int a = 0, b = 0;
  for (int y : lf) if (T.AD[y][0]) { u64 h = T.marked(y); need[a++] = h; if (g >> y & 1) have[b++] = h; } for (int i = 0; i < a; i++) if (find(have, have + b, need[i]) == have + b) return false; return true; }
static void seed(vector<SSet>& S) { L e; memset(e.a, 0, MX); S[2].h[SSet::sh(e)][e] = 9; }
