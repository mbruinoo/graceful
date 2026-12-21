// Referee end_A. Brute-force test of WRITEUP whyend section 2 (a) and (b). Shares no code with src/whyend.
// A line = its set of brackets (right end by length). A line on m dots carries its own tree, and v = the dot on slot 0,
// so "all lines on m dots" = "all trees on m dots, all v" at once. Moves are found by trying EVERY slot and EVERY old
// parent and testing the result against the definition (all lengths distinct); no sorted-gap formula is used to find them.
// Class of a two-leaf move from its two halfway lines, computed from scratch (definition in eg.cpp classify()/classOK):
//   T none; N halfway = one length D twice, D+1 missing, first leaf has length D, second D+2; B halfway one-band; A any.
// usage: ./fixedend MAXM
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <set>
#include <map>
#include <array>
#include <algorithm>
#include <unordered_map>
#include <string>
using namespace std;
typedef vector<pair<int,int>> Br;                    // brackets (a<b)
static string key(const Br& b) { string s(b.size(), 0); for (auto& e : b) s[e.second - e.first - 1] = (char)e.first; return s; }
static Br unkey(const string& s) { Br b; for (size_t i = 0; i < s.size(); i++) b.push_back({s[i], s[i] + (int)i + 1}); return b; }
static bool grace(const Br& b, int m) { unsigned u = 0; for (auto& e : b) { int L = e.second - e.first; if (L < 1 || L >= m || (u >> L & 1)) return false; u |= 1u << L; } return (int)b.size() == m - 1; }
static Br put(const Br& b, int s) { Br r = b; for (auto& e : r) { e.first += e.first >= s; e.second += e.second >= s; } return r; }   // new empty slot s
static Br mirror(const Br& b, int m) { Br r; for (auto& e : b) r.push_back({m - 1 - e.second, m - 1 - e.first}); return r; }
static Br hang(const Br& b, int m) { Br r = put(b, 0); r.push_back({0, m}); return r; }     // v outside on the left, hung on the right end
// flags of a two-leaf move F (M dots, new slots s[0],s[1], new brackets e[0],e[1]): 1 near-miss, 2 one-band, 4 graceful halfway
static int flagsOf(const Br& old2, int M, int s0, int s1, pair<int,int> e0, pair<int,int> e1, int* per = nullptr) {
  int f = 0; for (int o = 0; o < 2; o++) { int y = o ? s0 : s1; auto ex = o ? e1 : e0, ey = o ? e0 : e1;   // x first, y second
    vector<int> c(M + 1, 0); auto len = [&](pair<int,int> e) { return e.second - e.first - (e.first < y && y < e.second); };
    for (auto& e : old2) c[len(e)]++; int lx = len(ex); c[lx]++; int ly = ey.second - ey.first; int g = 0;
    vector<int> D, Mi; bool bad = c[0] || c[M - 1]; for (int L = 1; L <= M - 2; L++) { if (c[L] > 2) bad = true; if (c[L] == 2) D.push_back(L); if (!c[L]) Mi.push_back(L); }
    if (!bad && D.empty() && Mi.empty()) g = 4; else if (!bad && D.size() == 1 && Mi.size() == 1) { g = 2; if (Mi[0] == D[0] + 1 && lx == D[0] && ly == D[0] + 2) g = 3; }
    if (per) per[o] = g; f |= g; } return f; }
static int bitsOf(int f) { return 8 | ((f & 3) ? 4 : 0) | ((f & 1) ? 2 : 0); }   // T=1 N=2 B=4 A=8
template <class F> static void singles(const Br& b, int m, F cb) { for (int s = 0; s <= m; s++) { Br r = put(b, s); r.push_back({0, 0}); for (int p = 0; p <= m; p++) if (p != s) { r.back() = {min(p, s), max(p, s)}; if (grace(r, m + 1)) cb(r, s); } } }
template <class F> static void pairs(const Br& b, int m, F cb) { int M = m + 2; for (int s0 = 0; s0 < M; s0++) for (int s1 = s0 + 1; s1 < M; s1++) {
    Br o = put(put(b, s0), s1); unsigned u = 0; bool ok = true; for (auto& e : o) { int L = e.second - e.first; if (u >> L & 1) { ok = false; break; } u |= 1u << L; } if (!ok) continue;
    for (int p0 = 0; p0 < M; p0++) if (p0 != s0 && p0 != s1) { int l0 = abs(p0 - s0); if (u >> l0 & 1) continue; for (int p1 = 0; p1 < M; p1++) if (p1 != s0 && p1 != s1) { int l1 = abs(p1 - s1); if (l1 == l0 || (u >> l1 & 1)) continue;
      pair<int,int> e0{min(p0, s0), max(p0, s0)}, e1{min(p1, s1), max(p1, s1)}; Br r = o; r.push_back(e0); r.push_back(e1); cb(r, s0, s1, o, e0, e1); } } } }
int main(int c, char** v) { int N = atoi(v[1]); const char* cn = "TNBA";
  vector<unordered_map<string,int>> F(N + 1), G(N + 1); F[2][key({{0,1}})] = 15; G[2][key({{0,1}})] = 15;
  long badA = 0, pairEnd = 0, pairs0 = 0, hangTests = 0, hangBad = 0, sgBad = 0, endBad = 0;
  for (int m = 2; m <= N; m++) { array<long,4> nf{}, ng{}; long diff = 0;
    for (auto& it : F[m]) { Br b = unkey(it.first); bool joined = false; for (auto& e : b) joined |= e.first == 0 && e.second == m - 1; endBad += !joined;
      auto g = G[m].find(it.first); int gb = g == G[m].end() ? 0 : g->second; if (gb != it.second) diff++; for (int i = 0; i < 4; i++) { nf[i] += it.second >> i & 1; ng[i] += gb >> i & 1; } }
    for (auto& it : G[m]) if (!F[m].count(it.first)) diff++;
    printf("m=%d", m); for (int i = 0; i < 4; i++) printf("  %c free %ld fixed %ld", cn[i], nf[i], ng[i]); printf("  | lines whose class set differs: %ld\n", diff); fflush(stdout);
    if (m == N) break;
    // free = slot 0 or slot m may be covered; fixed = nothing is ever put at slot 0
    for (auto& it : F[m]) { Br b = unkey(it.first); int w = it.second; auto gi = G[m].find(it.first); int wg = gi == G[m].end() ? 0 : gi->second;
      Br hb = hang(b, m);
      singles(b, m, [&](const Br& r, int s) { F[m + 1][key(r)] |= w; if (s) G[m + 1][key(r)] |= wg;
        if (s < m) { hangTests++; Br h = hang(r, m + 1); if (!grace(h, m + 2)) hangBad++; }      // right end kept: v+K -> v+K1 single
        // sorted-gap form of the same move (T2), on v+K too
        for (int t = 0; t < 2; t++) { if (t && s == m) break; const Br& q = t ? hb : b; int mm = m + t, gap = s + t, k = 0, mn = 99; for (auto& e : q) if (e.first < gap && gap <= e.second) { k++; mn = min(mn, e.second - e.first); } int L = r.back().second - r.back().first; if ((k && mn != mm - k) || L != mm - k) sgBad++; } });
      if (m + 2 <= N) pairs(b, m, [&](const Br& r, int s0, int s1, const Br& o, pair<int,int> e0, pair<int,int> e1) { pairs0++; int per[2]; int f = flagsOf(o, m + 2, s0, s1, e0, e1, per); int bt = bitsOf(f) & w; F[m + 2][key(r)] |= bt; if (s0) G[m + 2][key(r)] |= bitsOf(f) & wg;
        if (s0 == 0 || s1 == m + 1) { pairEnd++; if (per[0] != 4 || per[1] != 4) badA++; }        // (a): a pair making a new end: both halfway lines graceful
        if (s1 < m + 1) { hangTests++; Br h = hang(r, m + 2); if (!grace(h, m + 3)) hangBad++; auto sh = [](pair<int,int> e) { return make_pair(e.first + 1, e.second + 1); }; int p2[2]; flagsOf(put(hb, 0).size() ? [&] { Br z = put(o, 0); z.push_back({0, m + 2}); return z; }() : o, m + 3, s0 + 1, s1 + 1, sh(e0), sh(e1), p2); if (p2[0] != per[0] || p2[1] != per[1]) hangBad++; } }); }
    unordered_map<string,int>().swap(F[m]); unordered_map<string,int>().swap(G[m]); }
  printf("lines without a bracket joining the ends: %ld\npairs %ld, of them making a new end %ld, of these with a halfway line not graceful: %ld\n", endBad, pairs0, pairEnd, badA);
  printf("moves K->K' keeping the right end, repeated with v hung outside: %ld, illegal or of another class: %ld; single inserts off the sorted-gap rule: %ld\n", hangTests, hangBad, sgBad); }
