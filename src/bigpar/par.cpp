// par.cpp: look for a par-universal line of a rooted tree (T, v), v on slot 0, class A (sorted single inserts and any true two-leaf move, README 24-27).
// State: one full line that can be built. Step: take off random peelable leaves (singles or true pairs, any order), put them back by a small
// depth-first search, keep the result if no more leaf-carrying dots are unserved. Every reported peel is checked to leave a BUILDABLE rest
// (a peel-down to one edge is found and printed), not only a graceful one.
// usage: ./par CAPSEC [SEED] < trees      tree line: "v y a-b a-b ..." (../whyend/rgen.py format, y ignored) ; environment: NT threads, NB node budget per repair,
//   OUTF = file for the found lines with all certificates (check with check.py)
// output per tree: index n v K result(FOUND/BUILT/SHORT) best = most dots served (buildable rest), of K, time first full line, time total, rounds
#include <bits/stdc++.h>
#include <atomic>
#include <thread>
#include <mutex>
using namespace std; typedef unsigned long long u64; typedef unsigned __int128 B; typedef vector<int> VI;
static const int MX = 126; static inline int pc(B x) { return __builtin_popcountll((u64)x) + __builtin_popcountll((u64)(x >> 64)); }
static inline int lowb(B x) { return (u64)x ? __builtin_ctzll((u64)x) : 64 + __builtin_ctzll((u64)(x >> 64)); }
static inline B rng_(int a, int b) { return b < a ? (B)0 : ((((B)1 << (b - a)) << 1) - 1) << a; }  // bits a..b
static int NB = 300;
static double EV(const char* k, double d) { return getenv(k) ? atof(getenv(k)) : d; }
struct Line { int m = 0; signed char s[MX]; };
struct Mv { signed char g0, g1, y0, y1; float w; };   // new slots g0 < g1 (or g1 = -1) and vertices
struct Cert { int w, y, z; vector<pair<int,int>> down; };    // z = -1: alone
struct Job {
  int n, v, K = 0; vector<VI> A, CH; VI P, SZ, CLS, ISL, OW; mt19937_64 rng; vector<u64> Z; double cap; int id;
  chrono::steady_clock::time_point t0; double el() { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); }
  double rnd() { return (rng() >> 11) * (1.0 / 9007199254740992.0); }
  void init() { LG.resize(200); for (int i = 1; i < 200; i++) LG[i] = log2((double)i); P.assign(n, -1); CH.assign(n, {}); SZ.assign(n, 1); VI o = {v}; for (size_t i = 0; i < o.size(); i++) for (int y : A[o[i]]) if (y != P[o[i]]) { P[y] = o[i]; CH[o[i]].push_back(y); o.push_back(y); }
    map<VI, int> ids; CLS.assign(n, 0); for (int i = n - 1; i >= 0; i--) { int x = o[i]; VI k; for (int y : CH[x]) { SZ[x] += SZ[y]; k.push_back(CLS[y]); } sort(k.begin(), k.end()); CLS[x] = ids.emplace(k, ids.size()).first->second; }
    ISL.assign(n, 0); for (int i = 0; i < n; i++) ISL[i] = CH[i].empty(); OW.assign(n, 0); for (int i = 0; i < n; i++) OW[i] = i; if (EV("ORB", 0) > 0) { map<pair<int,int>, int> oi; for (int x : o) { int up = x == v ? -1 : OW[P[x]]; OW[x] = oi.emplace(make_pair(up, CLS[x]), x).first->second; } }
    set<int> ks; for (int i = 0; i < n; i++) if (i != v) for (int y : CH[i]) if (ISL[y]) ks.insert(OW[i]); K = ks.size();
    Z.resize(2 * n); for (auto& z : Z) z = rng(); }
  // --- geometry of a line
  struct Geo { int pos[MX]; int nk[MX]; B C[MX + 2]; int len[MX]; };   // nk = children present, C[g] = lengths over gap g, len[slot] = bracket to the parent
  void geo(const Line& L, Geo& G) { int m = L.m; fill(G.pos, G.pos + n, -1); fill(G.nk, G.nk + n, 0); for (int i = 0; i < m; i++) G.pos[(int)L.s[i]] = i; B t[MX + 1]; fill(t, t + m + 1, (B)0);
    for (int i = 0; i < m; i++) { int x = L.s[i]; if (x == v) { G.len[i] = 0; continue; } int p = P[x], q = G.pos[p]; G.nk[p]++; int d = abs(q - i); G.len[i] = d; B b = (B)1 << d; t[min(i, q)] ^= b; t[max(i, q)] ^= b; }
    G.C[0] = 0; for (int g = 1; g <= m; g++) G.C[g] = G.C[g - 1] ^ t[g - 1]; }
  static B over(const Geo& G, int x) { return G.C[x] & G.C[x + 1]; }
  static bool single(const Geo& G, int m, int x) { return over(G, x) == rng_(G.len[x] + 1, m - 1); }
  static int pairdef(int m, B X, B Y, int d, int e) { B D = rng_(1, m - 1) & ~((B)1 << d) & ~((B)1 << e); B a = D & ~X & ~Y, b = D & (X ^ Y), c = D & X & Y; return m - 3 - pc((a | b >> 1 | c >> 2) & rng_(1, m - 3)); }
  static int singdef(int m, B X, int d) { B D = rng_(1, m - 1) & ~((B)1 << d); return m - 2 - pc(((D & ~X) | (D & X) >> 1) & rng_(1, m - 2)); }
  static bool pairok(int m, B X, B Y, int d, int e) { B D = rng_(1, m - 1) & ~((B)1 << d) & ~((B)1 << e); B a = D & ~X & ~Y, b = D & (X ^ Y), c = D & X & Y; return (a | b >> 1 | c >> 2) == rng_(1, m - 3); }
  void drop(Line& L, int x) { for (int i = x; i + 1 < L.m; i++) L.s[i] = L.s[i + 1]; L.m--; }
  void drop2(Line& L, int x, int y) { drop(L, max(x, y)); drop(L, min(x, y)); }
  void leaves(const Line& L, const Geo& G, VI& lf) { lf.clear(); for (int i = 1; i < L.m; i++) if (!G.nk[(int)L.s[i]]) lf.push_back(i); }
  void ins(Line& L, int g, int y) { for (int i = L.m; i > g; i--) L.s[i] = L.s[i - 1]; L.s[g] = y; L.m++; }
  u64 hash(const Line& L) { u64 h = L.m; for (int i = 0; i < L.m; i++) { int x = L.s[i]; h = h * 0x9e3779b97f4a7c15ULL + Z[ISL[x] && x != v ? n + P[x] : x]; h ^= h >> 29; } return h; }
  // --- moves
  void moves(const Line& L, const Geo& G, vector<Mv>& out) { out.clear(); int m = L.m; if (m >= n) return; int par[MX][2]; static thread_local vector<vector<signed char>> mis; mis.resize(m); 
    for (int i = 0; i < m; i++) { auto& q = mis[i]; q.clear(); for (int y : CH[(int)L.s[i]]) if (G.pos[y] < 0) q.push_back(y); } (void)par;
    auto each = [&](int i, int not_, auto f) { auto& q = mis[i]; for (size_t a = 0; a < q.size(); a++) { if (q[a] == not_) continue; bool dup = false; for (size_t b = 0; b < a; b++) if (q[b] != not_ && CLS[q[b]] == CLS[q[a]]) dup = true; if (!dup) f(q[a]); } };
    for (int g = 1; g <= m; g++) { int k = pc(G.C[g]); if (G.C[g] != rng_(m - k, m - 1)) continue; int D = m - k; for (int p : {g - D, g + D - 1}) if (p >= 0 && p < m && (p < g) == (p == g - D)) each(p, -1, [&](int y) { out.push_back({(signed char)g, -1, (signed char)y, -1, 0}); }); }
    if (m + 2 > n) return; B D = rng_(1, m - 1), F = rng_(1, m + 1);
    for (int g0 = 1; g0 <= m; g0++) { B X = G.C[g0]; for (int g1 = g0; g1 <= m; g1++) { B Y = G.C[g1]; B a = D & ~X & ~Y, b = (X ^ Y) << 1, c = (X & Y) << 2; if ((a & b) | (a & c) | (b & c)) continue; B f = F & ~(a | b | c); int e0 = lowb(f); f &= f - 1; int e1 = lowb(f); int s0 = g0, s1 = g1 + 1, M = m + 2;
        for (int pr = 0; pr < 2; pr++, swap(e0, e1)) for (int p0 : {s0 - e0, s0 + e0}) { if (p0 < 0 || p0 >= M || p0 == s1) continue; int i0 = p0 - (p0 > s0) - (p0 > s1); if (mis[i0].empty()) continue; for (int p1 : {s1 - e1, s1 + e1}) { if (p1 < 0 || p1 >= M || p1 == s0) continue; int i1 = p1 - (p1 > s0) - (p1 > s1); if (mis[i1].empty()) continue;
            each(i0, -1, [&](int y) { each(i1, y, [&](int z) { out.push_back({(signed char)s0, (signed char)s1, (signed char)y, (signed char)z, 0}); }); }); } } } } }
  Line apply(const Line& L, const Mv& q) { Line r = L; ins(r, q.g0, q.y0); if (q.g1 >= 0) ins(r, q.g1, q.y1); return r; }
  // --- peel down to one edge: true if a chain is found (down = vertices removed, in order)
  bool buildable(const Line& L0, vector<pair<int,int>>& down, int nodes = 3000) { unordered_set<u64> seen; down.clear(); function<bool(const Line&)> rec = [&](const Line& L) -> bool { if (L.m == 2) return true; if (--nodes < 0) return false; Geo G; geo(L, G); VI lf; leaves(L, G, lf); VI one, rest; for (int x : lf) (single(G, L.m, x) ? one : rest).push_back(x);
      auto go = [&](int x, int y) { Line r = L; if (y < 0) drop(r, x); else drop2(r, x, y); if (!seen.insert(hash(r)).second) return false; down.push_back({L.s[x], y < 0 ? -1 : L.s[y]}); if (rec(r)) return true; down.pop_back(); return false; };
      shuffle(one.begin(), one.end(), rng); for (int x : one) { if (go(x, -1)) return true; if (nodes < 0) return false; }
      if (L.m >= 4) { vector<pair<int,int>> pr; for (size_t i = 0; i < rest.size(); i++) for (size_t j = 0; j < i; j++) if (pairok(L.m, over(G, rest[i]), over(G, rest[j]), G.len[rest[i]], G.len[rest[j]])) pr.push_back({rest[i], rest[j]}); shuffle(pr.begin(), pr.end(), rng); for (auto& q : pr) { if (go(q.first, q.second)) return true; if (nodes < 0) return false; } }
      return false; }; return rec(L0); }
  // --- score of a full line: number of unserved dots (rest graceful) and a soft part
  double score(const Line& L, int& U, VI* un = nullptr) { Geo G; geo(L, G); VI lf; leaves(L, G, lf); int m = L.m, k = lf.size(); int def[MX]; for (int i = 0; i < n; i++) def[i] = 999; bool one[MX]; B ov[MX]; int np = 0;
    for (int i = 0; i < k; i++) { int x = lf[i], w = OW[P[(int)L.s[x]]]; ov[i] = over(G, x); int d = singdef(m, ov[i], G.len[x]); one[i] = !d; np += !d; def[w] = min(def[w], d); }
    for (int i = 0; i < k; i++) if (!one[i]) for (int j = 0; j < i; j++) if (!one[j]) { int d = pairdef(m, ov[i], ov[j], G.len[lf[i]], G.len[lf[j]]); int a = OW[P[(int)L.s[lf[i]]]], b = OW[P[(int)L.s[lf[j]]]]; if (d < def[a]) def[a] = d; if (d < def[b]) def[b] = d; np += !d; }
    U = 0; double sc = 0; for (int w = 0; w < n; w++) if (w != v && def[w] < 999 && def[w] > 0) { U++; sc += 1 + SOFT * LG[def[w]]; if (un) un->push_back(w); } return sc - MOB * log2(1.0 + np); }
  double MOB = EV("MOB", 0); vector<double> LG;
  double SOFT = EV("SOFT", 0.6), T0 = EV("T0", 0.35), PU = EV("PU", 0.7), RF = EV("RF", 0.5), LIM = EV("LIM", 3000); int BW = EV("BW", 3), B1 = EV("B1", 60); unordered_map<u64, int> CB;
  // exact: which dots are served with a buildable rest; certificates
  int certify(const Line& L, vector<Cert>& cs, VI& un) { Geo G; geo(L, G); VI lf; leaves(L, G, lf); int m = L.m; cs.clear(); un.clear(); map<int, VI> by; for (int x : lf) if (P[(int)L.s[x]] != v) by[OW[P[(int)L.s[x]]]].push_back(x);
    for (auto& q : by) { bool ok = false; Cert c; for (int x : q.second) if (!ok && single(G, m, x)) { Line r = L; drop(r, x); if (buildable(r, c.down)) { c.y = L.s[x]; c.z = -1; ok = true; } }
      for (int x : q.second) if (!ok && !single(G, m, x)) for (int z : lf) if (!ok && z != x && !single(G, m, z) && pairok(m, over(G, x), over(G, z), G.len[x], G.len[z])) { Line r = L; drop2(r, x, z); if (buildable(r, c.down)) { c.y = L.s[x]; c.z = L.s[z]; ok = true; } }
      if (ok) { c.w = P[c.y]; cs.push_back(c); } else un.push_back(q.first); } return un.size(); }
  // --- random peel: r steps or until vertex 'until' is off
  int peel(Line& L, int r, int until) { int c = 0; while (L.m > 2 && c < r) { Geo G; geo(L, G); VI lf; leaves(L, G, lf); VI one, rest; for (int x : lf) (single(G, L.m, x) ? one : rest).push_back(x); vector<pair<int,int>> pr; if (one.empty() || rng() % 2) for (size_t i = 0; i < rest.size(); i++) for (size_t j = 0; j < i; j++) if (L.m >= 4 && pairok(L.m, over(G, rest[i]), over(G, rest[j]), G.len[rest[i]], G.len[rest[j]])) pr.push_back({rest[i], rest[j]});
      int N = one.size() + pr.size(); if (!N) break; int k = rng() % N; if (until >= 0) for (int t = 0; t < N; t++) { bool hit = t < (int)one.size() ? P[(int)L.s[one[t]]] == until : P[(int)L.s[pr[t - one.size()].first]] == until || P[(int)L.s[pr[t - one.size()].second]] == until; if (hit) { k = t; r = min(r, c + 1 + int(rng() % 4)); until = -1; break; } }
      if (k < (int)one.size()) { drop(L, one[k]); c++; } else { auto q = pr[k - one.size()]; drop2(L, q.first, q.second); c += 2; } } return c; }
  // --- repair by depth-first search with a node budget; calls full(line) on each full line; keeps the deepest line
  Line deep; template <class F> void repair(const Line& L0, int budget, VI& prio, F full) { unordered_set<u64> seen; deep = L0; bool stop = false; function<void(const Line&)> rec = [&](const Line& L) { if (L.m > deep.m) deep = L; if (L.m == n) { if (full(L)) stop = true; return; } if (--budget < 0) return; Geo G; geo(L, G); vector<Mv> mv; moves(L, G, mv);
      for (auto& q : mv) { q.w = rnd() * NOISE + BIGW * log2(SZ[(int)q.y0]) - prio[(int)q.y0] * 3; if (q.g1 >= 0) q.w = (q.w + rnd() * NOISE + BIGW * log2(SZ[(int)q.y1]) - prio[(int)q.y1] * 3) / 2 - PAIRC; }
      sort(mv.begin(), mv.end(), [](const Mv& a, const Mv& b) { return a.w > b.w; }); int t = 0; for (auto& q : mv) { Line r = apply(L, q); if (!seen.insert(hash(r)).second) continue; rec(r); if (stop || budget < 0) return; if (n - L.m > 6 && ++t >= BW) return; } }; rec(L0); }
  double NOISE = EV("NOISE", 2), BIGW = EV("BIGW", 1.5), PAIRC = EV("PAIRC", 0.3);
  string head, file;
  // --- population phase: elite full lines, random peels down to n - r, then a beam back up, scored at every level by unserved dots
  double WS = EV("WS", 1), WB = EV("WB", 0.4), WM = EV("WM", 0.35), GN = EV("GN", 0.5), OLD = EV("OLD", 0.3); int W = EV("W", 200), NE = EV("NE", 40), RMAX = EV("RMAX", 0);
  double WSB = EV("WSB", 0.15), WLB = EV("WLB", 0);
  double pscore(const Line& L) { int U; double s = 0; if (!bmode || WSB > 0) s = score(L, U) * (bmode ? WSB : 1); if (L.m == n) return s; static thread_local bool in[MX]; fill(in, in + n, false); for (int i = 0; i < L.m; i++) in[(int)L.s[i]] = true; for (int i = 0; i < L.m; i++) { int x = L.s[i]; bool lf = false, has = false; for (int y : CH[x]) { if (!in[y]) s += WB * log2((double)SZ[y]) * SZ[y]; if (ISL[y]) { lf = true; has |= in[y]; } } if (lf && !has && x != v) s += WM; } double WP = bmode ? WPB : WPS; if (WP > 0) { Geo G; geo(L, G); int m = L.m, sg[MX], ds[MX], k = 0; for (int g = 1; g <= m; g++) { int c = pc(G.C[g]); if (G.C[g] == rng_(m - c, m - 1)) { sg[k] = g; ds[k++] = m - c; } }
      for (int i = 0; i < m; i++) { int ms = CH[(int)L.s[i]].size() - G.nk[(int)L.s[i]]; if (!ms) continue; int b = 99; for (int j = 0; j < k && b; j++) { int d = sg[j] > i ? sg[j] - i : i - sg[j] + 1; b = min(b, abs(d - ds[j])); } s += WP * log2(1.0 + b); } }
    double WL = bmode ? WLB : this->WL; if (WL > 0) { static thread_local vector<Mv> mv; Geo G; geo(L, G); moves(L, G, mv); s -= WL * log2(0.25 + mv.size()); } return s; }
  double WL = EV("WL", 0), WPB = EV("WPB", 0), WPS = EV("WPS", 0);
  struct PL { double s; double o; u64 h; Line L; };
  template <class F> void beam(vector<Line>& start, F full) { map<int, vector<PL>> LV; vector<unordered_set<u64>> seen(n + 3); auto add = [&](const Line& L) { u64 h = hash(L); if (seen[L.m].insert(h).second) LV[L.m].push_back({0, 0, h, L}); }; for (auto& L : start) add(L); vector<Mv> mv; Geo G;
    for (int m = 2; m < n; m++) { auto it = LV.find(m); if (it == LV.end()) continue; auto& B = it->second; if ((int)B.size() > 8 * W) { shuffle(B.begin(), B.end(), rng); B.resize(8 * W); } if ((int)B.size() > W) { for (auto& q : B) q.o = pscore(q.L) - GN * log(-log(rnd() + 1e-12) + 1e-12) * -1; nth_element(B.begin(), B.begin() + W, B.end(), [](const PL& a, const PL& b) { return a.o < b.o; }); B.resize(W); }
      if (el() > cap) return; vector<PL> cur; cur.swap(B); if (bmode && m >= n - 45) top = cur; for (auto& q : cur) { geo(q.L, G); moves(q.L, G, mv); for (auto& x : mv) add(apply(q.L, x)); } } if (LV[n].size()) { top.clear(); for (auto& q : LV[n]) full(q.L, q.h); } }
  bool bmode = false; vector<PL> top;
  int bestAll, minU; Line bestL; vector<Cert> bc; long gens = 0, finals = 0;
  bool build(Line& out) { bmode = true; vector<PL> E; int M = 2, since = 0; Line e; e.m = 2; e.s[0] = v; vector<pair<int,int>> dn; vector<Line> st; set<int> cl; for (int y : CH[v]) if (cl.insert(CLS[y]).second) { e.s[1] = y; st.push_back(e); }
    int ND = EV("ND", 30); while (el() < cap) { gens++; vector<PL> F; top.clear(); beam(st, [&](const Line& L, u64 h) { F.push_back({0, 0, h, L}); }); shuffle(F.begin(), F.end(), rng); for (auto& q : F) if (buildable(q.L, dn, 20000)) { out = q.L; reach = n; bmode = false; return true; } vector<PL>& N = top; if (N.size()) { int m = N[0].L.m; reach = max(reach, m); if (m > M || E.empty()) { M = m; E.clear(); since = 0; } if (m == M || (int)E.size() < ND) { for (auto& q : N) if (q.L.m >= M) E.push_back(q); } }
      if (++since > EV("STB", 40)) { bmode = false; return false; } shuffle(E.begin(), E.end(), rng); vector<PL> K2; for (auto& q : E) { if ((int)K2.size() >= ND) break; K2.push_back(q); } E.swap(K2); int r = 3 + int(exp(rnd() * log(M * 0.8))); st.clear(); if (E.empty()) return false; for (int i = 0; i < W; i++) { Line t = E[rng() % E.size()].L; peel(t, r + rng() % 3, -1); st.push_back(t); } } bmode = false; return false; }
  int reach = 0;
  bool population(vector<Line> E0) { vector<PL> E; for (auto& L : E0) E.push_back({pscore(L), 0, hash(L), L}); double bs = 1e9; int since = 0; vector<pair<int,int>> dn; unordered_map<u64, int> dead;
    while (el() < cap) { gens++; int lo = 3, hi = RMAX ? RMAX : n * 2 / 3; int r = lo + int(exp(rnd() * log((double)hi - lo))); vector<Line> st; for (int i = 0; i < W; i++) { Line t = E[rng() % E.size()].L; int until = -1; if (rnd() < 0.3) { int U; VI un; score(t, U, &un); if (un.size()) until = un[rng() % un.size()]; } peel(t, until >= 0 ? n / 2 : r, until); st.push_back(t); }
      vector<PL> N; beam(st, [&](const Line& L, u64 h) { finals++; N.push_back({pscore(L), 0, h, L}); }); sort(N.begin(), N.end(), [](const PL& a, const PL& b) { return a.s < b.s; }); if ((int)N.size() > 4 * NE) N.resize(4 * NE); unordered_set<u64> hs; vector<PL> P2; for (auto& q : N) if (hs.insert(q.h).second) P2.push_back(q); for (auto& q : E) if (hs.insert(q.h).second) { q.s += OLD * 0.1; P2.push_back(q); }
      for (auto& q : P2) q.o = q.s - GN * 0.5 * log(-log(rnd() + 1e-12) + 1e-12) * -1; sort(P2.begin(), P2.end(), [](const PL& a, const PL& b) { return a.o < b.o; }); vector<PL> K2; for (auto& q : P2) { if ((int)K2.size() >= NE) break; auto it = dead.find(q.h); if (it == dead.end()) { it = dead.emplace(q.h, buildable(q.L, dn) ? 0 : 1).first; } if (it->second) continue; K2.push_back(q); int U; score(q.L, U); minU = min(minU, U); if (U < bestAll) { vector<Cert> cs; VI ub; int b; auto c = CB.find(q.h); if (c != CB.end()) b = c->second; else CB[q.h] = b = certify(q.L, cs, ub); if (b < bestAll && c == CB.end()) { bestAll = b; bestL = q.L; bc = cs; } if (!b) return true; if (b > U) K2.back().s += (b - U) * 0.5; } }
      if (K2.empty()) return false; E.swap(K2); double m = 1e9; for (auto& q : E) m = min(m, q.s); if (m < bs - 1e-9) { bs = m; since = 0; } else if (++since > EV("STALE", 60)) return false; } return false; }
  void run() { t0 = chrono::steady_clock::now(); init(); bestAll = K + 1; minU = K; long acc = 0, full = 0, ncert = 0; double tc = 0; double tfull = -1; long rounds = 0; reach = 0; VI zero(n, 0); vector<pair<int,int>> dn; vector<Line> E1; bool found = false; int restarts = 0;
    while (el() < cap && !found) { restarts++; Line cur; cur.m = 2; cur.s[0] = v; cur.s[1] = CH[v][rng() % CH[v].size()]; int fails = 0; if (EV("BB", 1) > 0) { if (!build(cur)) continue; }
      while (cur.m < n && el() < cap) { rounds++; Line t = cur; int R = max(1, (int)exp(rnd() * log((double)max(2, cur.m)))); if (cur.m > 2) peel(t, R, -1); repair(t, B1, zero, [&](const Line&) { return true; }); if (deep.m > cur.m || (deep.m >= cur.m - (rnd() < 0.1)) ) { if (deep.m > cur.m) { if (!buildable(deep, dn)) continue; fails = 0; } cur = deep; } reach = max(reach, cur.m); if (++fails > 4000) break; }
      if (cur.m < n) continue; if (tfull < 0) tfull = el(); if (!buildable(cur, dn)) continue;
      if (W > 0) { E1.push_back(cur); if ((int)E1.size() >= (int)EV("NI", 1) || el() > cap * 0.3) { found = population(E1); E1.clear(); } continue; }
      int U; VI un; double sc = score(cur, U, &un); int best = U; double T = 0.5; long since = 0; int lim = LIM; double bsc = sc; vector<int> bad(n, 0);
      while (el() < cap && !found) { rounds++; if (++since > lim) break; T = T0 * (1 - (since % 500) / 500.0) + 0.02; Line t = cur; int until = un.size() && rnd() < PU ? un[rng() % un.size()] : -1; int R = until >= 0 ? max(4, n / 2) : 1 + (int)exp(rnd() * log(n * RF)); if (!peel(t, R, until)) break; VI prio(n, 0); for (int w : un) if (rnd() < 0.7) for (int y : CH[w]) if (ISL[y]) prio[y] = 1;
        Line bl; double bs = 1e9; int bu = 0; u64 hc = hash(cur); repair(t, NB, prio, [&](const Line& L) { int u; double s = score(L, u); if (s < bs && hash(L) != hc) { bs = s; bl = L; bu = u; } return u == 0; });
        if (bs > 1e8) continue; full++; if (bs <= sc || rnd() < exp((sc - bs) / T)) { if (bs < sc - 1e-9 || bu <= best) { if (!buildable(bl, dn)) continue; } acc++; cur = bl; sc = bs; U = bu; un.clear(); score(cur, U, &un); if (sc < bsc - 1e-9) { bsc = sc; since = 0; } best = min(best, U); minU = min(minU, U);
          if (U < bestAll) { u64 hc2 = hash(cur); vector<Cert> cs; VI ub; int b; auto it = CB.find(hc2); if (it != CB.end()) b = it->second; else { double q = el(); CB[hc2] = b = certify(cur, cs, ub); tc += el() - q; ncert++; } if (b < bestAll) { bestAll = b; bestL = cur; bc = cs; } if (b == 0 ) found = true; else { if (b > U) sc += 0.5 * (b - U); if (U == 0) for (int w = 0; w < n; w++) for (int y : CH[w]) if (ISL[y] && w != v && rng() % 4 == 0) { un.push_back(w); break; } } } } } }
    char bf[300]; snprintf(bf, 300, "%d n %d v %d K %d %s served %d of %d reach %d tfull %.1f time %.1f rounds %ld restarts %d graceful %d full %ld acc %ld cert %ld tcert %.1f gens %ld finals %ld", id, n, v, K, found ? "FOUND" : bestAll <= K ? "BUILT" : "SHORT", bestAll <= K ? K - bestAll : 0, K, bestAll <= K ? n : reach, tfull, el(), rounds, restarts, K - minU, full, acc, ncert, tc, gens, finals); head = bf;
    if (bestAll <= K) { ostringstream o; o << (found ? "FOUND " : "BEST ") << id << " " << v << " |"; for (int i = 0; i < n; i++) if (i != v) o << " " << P[i] << "-" << i; o << " |"; for (int i = 0; i < n; i++) o << " " << (int)bestL.s[i]; auto wr = [&](vector<pair<int,int>>& d) { for (auto& q : d) { o << " " << q.first; if (q.second >= 0) o << "+" << q.second; } }; for (int t = 0; t < 20 && !buildable(bestL, dn, 20000); t++); o << " | ALL :"; wr(dn); for (auto& c : bc) { o << " | " << c.w << " " << c.y << " " << c.z << " :"; wr(c.down); } o << "\n"; file = o.str(); } }
};
int main(int c, char** a) { double cap = atof(a[1]); u64 seed = c > 2 ? atoll(a[2]) : 1; int NT = getenv("NT") ? atoi(getenv("NT")) : 4; if (getenv("NB")) NB = atoi(getenv("NB")); vector<string> in; string l; while (getline(cin, l)) if (!l.empty()) in.push_back(l); atomic<size_t> nx{0}; mutex mu; vector<thread> th;
  for (int t = 0; t < NT; t++) th.emplace_back([&] { size_t i; while ((i = nx++) < in.size()) { auto J = make_unique<Job>(); string o = in[i]; for (char& ch : o) if (ch == '-') ch = ' '; stringstream ss(o); string yy; int p, q; ss >> J->v; stringstream s2(in[i]); int vv; s2 >> vv >> yy; vector<pair<int,int>> E; string e; while (s2 >> e) { sscanf(e.c_str(), "%d-%d", &p, &q); E.push_back({p, q}); } J->v = vv; J->n = E.size() + 1; J->A.assign(J->n, {}); for (auto& x : E) { J->A[x.first].push_back(x.second); J->A[x.second].push_back(x.first); }
      J->rng.seed(seed * 1000003 + i); J->cap = cap; J->id = i; J->run(); lock_guard<mutex> g(mu); printf("%s\n", J->head.c_str()); fflush(stdout); if (getenv("OUTF") && J->file.size()) ofstream(getenv("OUTF"), ios::app) << J->file; } });
  for (auto& t : th) t.join(); }
