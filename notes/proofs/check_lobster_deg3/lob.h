// Reader B's check of Statement D (notes/proofs/lobster_deg3_27dec.md): words, places, the count mod 2, tables of short words.
// Shares no code with src/lobster/deg3 or tools/meet/referee/work_deg3_A.
#pragma once
#include <bits/stdc++.h>
#include <atomic>
#include <mutex>
#include <thread>
using namespace std; typedef unsigned long long U; typedef unsigned u32; typedef vector<signed char> W;
static mutex mu; static atomic<long> bad{0};
static void fail(const string &s) { lock_guard<mutex> g(mu); if (bad++ < 40) { printf("OPEN %s\n", s.c_str()); fflush(stdout); } }
template <class F> void par(size_t n, F fn) { atomic<size_t> nx{0}; vector<thread> t; for (unsigned k = 0; k < thread::hardware_concurrency(); k++) t.emplace_back([&] { size_t i; while ((i = nx++) < n) fn(i); }); for (auto &x : t) x.join(); }
static double now() { static auto t0 = chrono::steady_clock::now(); return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); }
static string str(const W &w) { string s; for (int l : w) s += char('0' + l); return s; }
static W word(const string &s) { W w; for (char c : s) w.push_back(c - '0'); return w; }
// a letter on side s: OWN[l] nodes on side s, OTH[l] on the other
static const int OWN[4] = {1, 1, 2, 3}, OTH[4] = {0, 1, 1, 1};
static int size(const W &w) { int n = 0; for (int l : w) n += l + 1; return n; }
static bool classD(const W &w) { for (size_t i = 2; i < w.size(); i++) if (!w[i] && !w[i-1] && !w[i-2]) return false; return true; }
static bool inD(int p, int q, bool same) { int a = min(p, q), b = max(p, q); return a >= 0 && a <= 4 && !(a == 0 && b <= 4) && !(same && p == q); }
// ---- the tree of a word: spine node, then what it carries, letter by letter (the order of the places in the certificate)
struct Tree { vector<int> side, deg, spine; vector<array<int,2>> edge; int cnt[2] = {0, 0};
  int node(int s) { side.push_back(s); deg.push_back(0); return cnt[s]++, (int)side.size() - 1; } void join(int a, int b) { edge.push_back({a, b}); deg[a]++; deg[b]++; }
  void add(const W &w, int s) { int last = -1; for (int l : w) { int v = node(s); if (last >= 0) join(last, v); last = v; spine.push_back(v); if (l) { int u = node(1 - s); join(v, u); for (int k = 1; k < l; k++) join(u, node(s)); } s = 1 - s; } } };
static bool lowest(const Tree &T, const vector<int> &f) { U u[2] = {0, 0}; if (f.size() != T.side.size()) return false; for (size_t v = 0; v < f.size(); v++) { int s = T.side[v]; if (f[v] < 0 || f[v] >= T.cnt[s] || (u[s] >> f[v] & 1)) return false; u[s] |= 1ull << f[v]; } return true; }
static bool sums(const Tree &T, const vector<int> &f) { U m = 0; for (auto &e : T.edge) { int s = f[e[0]] + f[e[1]]; if (m >> s & 1) return false; m |= 1ull << s; } return m == (1ull << T.edge.size()) - 1; }
static bool alpha(const W &w, int p, int q, const vector<int> &f) { Tree T; T.add(w, 0); return lowest(T, f) && sums(T, f) && f[T.spine[0]] == p && f[T.spine.back()] == q; }
// ---- the count mod 2 (section 2).  The word begins with F[0..f-1], ends with B[b-1..0]; what lies between is described by the kind of its unknown nodes on each side.
struct Par { int two[2] = {0,0}, odd[2] = {0,0}, kt[2] = {0,0}, ko[2] = {0,0}; };   // unknown nodes with 2 / with 1 or 3 edges, per side; places of the known ones added up
template <class A> static void half(Par &r, const A &S, int f, int s0, int P, bool top, const int N[2]) { bool ext = P == 0 || top, run = true;
  for (int k = 0; k < f; k++) { int l = S[k], c = (s0 + k) & 1, d = (k > 0) + 1 + (l > 0); bool known = k == 0 || (k <= 2 && ext && run); if (l) run = false;
    if (known) { int z = P; if (k) { z = k == 1 ? 0 : 1; if (top) z = N[c] - 1 - z; } (d == 2 ? r.kt : r.ko)[c] += z & 1; } else (d == 2 ? r.two : r.odd)[c]++;
    if (l == 1) r.odd[1-c]++; if (l == 2) r.two[1-c]++, r.odd[c]++; if (l == 3) r.odd[1-c]++, r.odd[c]++; } }
static bool wrong(const Par &r, const bool two[2], const int N[2]) { int t = (N[0] - 1) * (N[1] - 1); for (int c = 0; c < 2; c++) { if (two[c] ? r.odd[c] : r.two[c]) return false; t += two[c] ? N[c] * (N[c] - 1) / 2 + r.ko[c] : r.kt[c]; } return t & 1; }
static void sides(const W &w, int N[2]) { N[0] = N[1] = 0; for (size_t k = 0; k < w.size(); k++) { N[k&1] += OWN[(int)w[k]]; N[1-(k&1)] += OTH[(int)w[k]]; } }
static bool excluded(const W &w, int p, int q) { // whole word, at least 6 letters
  int N[2], L = w.size(), e = (L - 1) & 1; sides(w, N); if (L < 6) return false; W r(w.rbegin(), w.rend()); Par a; int h = L / 2; half(a, w, h, 0, p, p == N[0] - 1, N); half(a, r, L - h, e, q, q == N[e] - 1, N);
  bool two[2]; for (int c = 0; c < 2; c++) { if (a.two[c] && a.odd[c]) return false; two[c] = a.two[c] > 0; } return wrong(a, two, N); }
static const W X22 = word("3131313"), X25 = word("313101313");
static bool isExc(const W &w, int p, int q) { int a = min(p, q), b = max(p, q); return (w == X22 && ((a == 2 && b == 4) || (a == 3 && b == 5))) || (w == X25 && a == 2 && b == 3); }
// ---- words of class D with at most N0 nodes, numbered (0: empty word), and what is known to be possible for them
static const int N0 = 21, AM = 17;
struct Trie { vector<array<int,4>> ch; vector<int> up; vector<char> let, sz, len, c0; vector<int> by[N0+1];
  Trie() { auto mk = [&](int u, int l, int z, int L, int c) { ch.push_back({-1,-1,-1,-1}); up.push_back(u); let.push_back(l); sz.push_back(z); len.push_back(L); c0.push_back(c); by[z].push_back(ch.size() - 1); return (int)ch.size() - 1; }; mk(0, 9, 0, 0, 0);
    for (int n = 0; n < N0; n++) for (size_t t = 0; t < by[n].size(); t++) { int i = by[n][t]; for (int l = 0; l < 4; l++) if (n + l + 1 <= N0 && (l || len[i] < 2 || let[i] || let[up[i]])) { int j = mk(i, l, n + l + 1, len[i] + 1, c0[i] + (len[i] % 2 ? OTH[l] : OWN[l])); ch[i][l] = j; } } }
  W w(int i) const { W r; for (; i; i = up[i]) r.push_back(let[i]); reverse(r.begin(), r.end()); return r; }
  template <class It> int id(It a, It b) const { int i = 0; for (; a != b && i >= 0; ++a) i = ch[i][(int)*a]; return i; }
  int cnt(int i, int s) const { return s ? sz[i] - c0[i] : c0[i]; } };
static const Trie R; static vector<array<u32,AM>> met;      // met[i][p]: bits q shown possible
static bool statementD(const W &w, int n, int p, int q) { // D for this word, in any of its forms
  int N[2], L = w.size(), e = (L - 1) & 1; sides(w, N); if (n < 22 || p < 0 || q < 0 || p >= N[0] || q >= N[e]) return false; bool same = !e; if (isExc(w, p, q) || isExc(w, N[0]-1-p, N[e]-1-q)) return false;
  return (inD(p, q, same) || inD(N[0]-1-p, N[e]-1-q, same)) && !excluded(w, p, q); }
template <class It> static bool have(It a, It b, int n, int p, int q) { if (p < 0 || q < 0) return false; if (n <= N0) { int i = R.id(a, b); return i > 0 && p < AM && q < 32 && (met[i][p] >> q & 1); } return statementD(W(a, b), n, p, q); }
// ---- pieces: blocks
struct Block { W x, y; int sg, p, q, a, b; vector<int> f; };
static bool blockOK(const Block &b) { Tree T; if (b.x.empty() || b.y.empty()) return false; T.add(b.x, 0); int xl = T.spine.back(), ns = T.spine.size(); T.add(b.y, b.sg); int yo = T.spine[ns], yl = T.spine.back();
  return lowest(T, b.f) && sums(T, b.f) && b.f[0] == b.p && b.f[yo] == b.q && T.cnt[T.side[xl]] - 1 - b.f[xl] == b.a && T.cnt[T.side[yl]] - 1 - b.f[yl] == b.b; }
static U code(const W &w) { U z = 1; for (int l : w) z = z << 2 | l; return z; }
struct K2 { U a, b; bool operator==(const K2 &o) const { return a == o.a && b == o.b; } }; struct H2 { size_t operator()(const K2 &k) const { U z = (k.a * 0x9E3779B97F4A7C15ull) ^ (k.b * 0xC2B2AE3D27D4EB4Full); return z ^ z >> 29; } };
typedef unordered_map<K2, vector<array<signed char,2>>, H2> Map; static map<array<int,3>, Map> B; static int maxB = 0; static long nB = 0; // (sg, p, q) -> (x, y) -> (a, b)
static void addBlock(const Block &b) { auto &v = B[{b.sg, b.p, b.q}][{code(b.x), code(b.y)}]; array<signed char,2> e{(signed char)b.a, (signed char)b.b}; if (find(v.begin(), v.end(), e) == v.end()) v.push_back(e), nB++; maxB = max(maxB, size(b.x) + size(b.y)); }
static void readBlocks(const char *f) { ifstream s(f); string l; long n = 0; while (getline(s, l)) { istringstream t(l); string k, x, y, c; Block b; int z; t >> k; if (k != "B") continue; t >> x >> y >> b.sg >> b.p >> b.q >> b.a >> b.b >> c; b.x = word(x); b.y = word(y); while (t >> z) b.f.push_back(z); if (!blockOK(b)) fail("bad block " + l); else addBlock(b); n++; } printf("%ld blocks read and tested, to %d nodes  [%.0f s]\n", n, maxB, now()); fflush(stdout); }
// ---- one pair of one whole word, from shorter ones: two pieces, or a block around a shorter word
static bool fromShorter(const W &w, int n, int p, int q) { int L = w.size(), e = (L - 1) & 1, N[2] = {0, 0}, z = 0; if (p < 0 || q < 0) return false;
  for (int i = 1; i < L; i++) { int l = w[i-1], c = (i - 1) & 1; N[c] += OWN[l]; N[1-c] += OTH[l]; z += l + 1; int P = N[c], G = N[e]; if (q < G) break; for (int d = 0; d < P; d++) if (have(w.begin() + i, w.end(), n - z, d, q - G) && have(w.begin(), w.begin() + i, z, p, P - 1 - d)) return true; }
  auto it = B.find({e, p, q}); if (it == B.end()) return false; W r(w.rbegin(), w.rend()); U a = 1; int za = 0; for (int i = 1; i < L; i++) { a = a << 2 | w[i-1]; za += w[i-1] + 1; U b = 1; int zb = 0; for (int j = 1; i + j < L; j++) { b = b << 2 | r[j-1]; zb += r[j-1] + 1; if (za + zb > maxB) break; auto t = it->second.find({a, b}); if (t == it->second.end()) continue;
      for (auto &h : t->second) if (have(w.begin() + i, w.end() - j, n - za - zb, h[0] - 1, h[1]) || have(w.begin() + i, w.end() - j, n - za - zb, h[0], h[1] - 1)) return true; } } return false; }
static void all4(const W &w, int n, int p, int q, function<bool(const W &, int, int)> f, bool &ok) { int N[2]; sides(w, N); int e = (w.size() - 1) & 1, A = N[0] - 1, C = N[e] - 1; W r(w.rbegin(), w.rend()); ok = f(w, p, q) || f(r, q, p) || f(w, A - p, C - q) || f(r, C - q, A - p); (void)n; }
// all labellings of a small word, by placing the edge sums 0, 1, 2, ... in turn
static void brute(const W &w, array<u32,AM> &m) { Tree T; T.add(w, 0); int n = T.side.size(); vector<int> f(n, -1); vector<int> at[2] = {vector<int>(T.cnt[0], -1), vector<int>(T.cnt[1], -1)}; U used = 0; vector<vector<int>> adj(n); for (auto &e : T.edge) adj[e[0]].push_back(e[1]), adj[e[1]].push_back(e[0]);
  auto put = [&](int v, int x, U &nu) { if (x < 0 || x >= T.cnt[T.side[v]] || at[T.side[v]][x] >= 0) return false; for (int u : adj[v]) if (f[u] >= 0) { int s = f[u] + x; if (nu >> s & 1) return false; nu |= 1ull << s; } f[v] = x; at[T.side[v]][x] = v; return true; }; auto un = [&](int v) { at[T.side[v]][f[v]] = -1; f[v] = -1; };
  function<void()> rec = [&] { int s = __builtin_ctzll(~used); if (s >= n - 1) { m[f[0]] |= 1u << f[T.spine.back()]; return; } U old = used; for (auto &e : T.edge) { int a = e[0], b = e[1]; if (T.side[a]) swap(a, b); if (f[a] >= 0 && f[b] >= 0) continue;
      if (f[a] >= 0) { U nu = old; if (put(b, s - f[a], nu)) { used = nu; rec(); un(b); } } else if (f[b] >= 0) { U nu = old; if (put(a, s - f[b], nu)) { used = nu; rec(); un(a); } } else for (int x = 0; x <= s; x++) { if (x < T.cnt[0] && at[0][x] >= 0) continue; if (s - x < T.cnt[1] && at[1][s-x] >= 0) continue; U nu = old; if (put(a, x, nu)) { if (put(b, s - x, nu)) { used = nu; rec(); un(b); } un(a); } } } used = old; }; rec(); }
static void setMet(const W &w, int p, int q) { int N[2]; sides(w, N); int A = N[0] - 1, C = N[(w.size()-1)&1] - 1; W r(w.rbegin(), w.rend()); auto &a = met[R.id(w.begin(), w.end())], &b = met[R.id(r.begin(), r.end())]; auto set = [](array<u32,AM> &m, int P, int Q) { if (P < AM && Q < 32) m[P] |= 1u << Q; }; set(a, p, q); set(b, q, p); set(a, A - p, C - q); set(b, C - q, A - p); }
static set<string> stored; static string key(const W &w, int p, int q) { return str(w) + " " + to_string(p) + " " + to_string(q); }  // longer words with a labelling of their own
static void readWhole(const char *f, bool cert) { ifstream s(f); string l; long n = 0, m = 0; while (getline(s, l)) { istringstream t(l); string k, x, c; int p, q, z; vector<int> g; if (cert) { t >> k; if (k != "C") continue; } t >> x >> p >> q >> c; while (t >> z) g.push_back(z); W w = word(x); if (!classD(w) || !alpha(w, p, q, g)) { fail("bad labelling " + l); continue; } n++; if (size(w) <= N0) setMet(w, p, q), m++; else stored.insert(key(w, p, q)); } printf("%ld labelled words read and tested, %ld of at most %d nodes\n", n, m, N0); fflush(stdout); }
static void tables(int nb) { for (int n = 2; n <= N0; n++) { auto &L = R.by[n]; atomic<long> y{0}, no{0}; if (n <= nb) par(L.size(), [&](size_t t) { brute(R.w(L[t]), met[L[t]]); });
    else par((L.size() + 31) / 32, [&](size_t z) { for (size_t t = z * 32; t < min(L.size(), z * 32 + 32); t++) { W w = R.w(L[t]), r(w.rbegin(), w.rend()); int j = R.id(r.begin(), r.end()); if (j < L[t] || w.size() < 2) continue; int N[2]; sides(w, N); int A = N[0], C = N[(w.size()-1)&1]; auto &a = met[L[t]], &b = met[j];
        for (int p = 0; p < A && p < AM; p++) for (int q = 0; q < C && q < AM; q++) { if ((w.size() & 1) && p == q) continue; if (a[p] >> q & 1) continue; bool ok; all4(w, n, p, q, [&](const W &v, int P, int Q) { return fromShorter(v, n, P, Q); }, ok); if (!ok) { no++; continue; } y++; auto set = [&](array<u32,AM> &m, int P, int Q) { if (P < AM && Q < 32) m[P] |= 1u << Q; }; set(a, p, q); set(b, q, p); set(a, A-1-p, C-1-q); set(b, C-1-q, A-1-p); } } });
    printf("n=%d: %zu words, by joining and blocks %ld new, not shown %ld  [%.0f s]\n", n, L.size(), (long)y, (long)no, now()); fflush(stdout); } }
// the tables: labellings of the certificate and of LABELS, all labellings to 14 nodes, joining and blocks.  TAB=file (development only) keeps them
static void allTables(const char *cert, const char *labels) { met.assign(R.ch.size(), {}); met[R.ch[0][0]][0] = 1; readWhole(cert, true); readWhole(labels, false); const char *f = getenv("TAB"); if (f) { ifstream s(f, ios::binary); if (s) { s.read((char *)met.data(), met.size() * sizeof(met[0])); printf("tables read from %s\n", f); return; } } tables(14); if (f) { ofstream o(f, ios::binary); o.write((char *)met.data(), met.size() * sizeof(met[0])); } }
