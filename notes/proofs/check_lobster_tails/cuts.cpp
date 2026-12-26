// Part (a) and the count mod 2.
//   cuts cut n1 n2 q0     every pair p <= 2, q >= q0 not excluded: a cut into two pieces of at least 19 nodes (section 3), and the step n -> n + 8, twice
//   cuts one WORD q0      the same for one word
//   cuts same n1 n2       "excluded" before and after 4 more body steps
//   cuts sides n1 n2      least size of a side; most a side can be behind the other
//   cuts strip n1 n2 c    section 7: pairs with both places at least 3 from both extremes, q > p; the largest q - p without a cut of the kind (*),
//                         (looked at below c only with ALL=1), and for q - p >= c the step n -> n + 8, in its three forms, twice
#include "tail.h"
struct Cut { string x, y; int p, r, s, d; };   // x with ends on p, r; y (read forwards) with ends on d, s
static bool okpiece(const string& w, int p, int q) { Lob T(w); return T.n >= 19 && body(w).second >= 4 && p <= 2 && q >= 4 && p >= 0 && q < T.G() && !excluded(T, p, q); }
static bool ok(const Cut& c, const string& w, int p, int q) {
  if (c.x + c.y != w || c.p != p) return false; Lob W(w), X(c.x); int P = X.G(), g = X.size[(W.L - 1) & 1]; string yr(c.y.rbegin(), c.y.rend()), y = c.y;
  if (c.r + c.d != P - 1 || g + c.s != q) return false;
  return okpiece(c.x, p, c.r) && (okpiece(y, c.d, c.s) || okpiece(yr, c.s, c.d)); }
static bool find(const Lob& W, int p, int q, Cut& best) {
  for (int k = 1; k < W.L; k++) { string x = W.w.substr(0, k), y = W.w.substr(k); if (count(x) < 19 || count(y) < 19) continue; Lob X(x); int P = X.G(), s = q - X.size[(W.L - 1) & 1];
    for (int d = 0; d < P; d++) { Cut c{x, y, p, P - 1 - d, s, d}; if (ok(c, W.w, p, q)) { best = c; return true; } } } return false; }
// (*): x has its ends on p and P - 1 - d, y on d and s, with d <= 2, s >= 4, and p at depth at least 4 in x
static bool okstrip(const Cut& c, const string& w, int p, int q) {
  if (c.x + c.y != w || c.p != p) return false; Lob W(w), X(c.x), Y(c.y); int P = X.G(); if (X.n < 19 || Y.n < 19) return false;
  return c.r + c.d == P - 1 && X.size[(W.L - 1) & 1] + c.s == q && c.d >= 0 && c.d <= 2 && c.s >= 4 && c.s < Y.G() && p >= 0 && X.size[0] - 1 - p >= 4 && !excluded(X, p, c.r) && !excluded(Y, c.d, c.s); }
static bool findstrip(const Lob& W, int p, int q, Cut& best) {
  for (int k = 1; k < W.L; k++) { string x = W.w.substr(0, k), y = W.w.substr(k); if (count(x) < 19 || count(y) < 19) continue; Lob X(x);
    for (int d = 0; d <= 2; d++) { Cut c{x, y, p, X.G() - 1 - d, q - X.size[(W.L - 1) & 1], d}; if (okstrip(c, W.w, p, q)) { best = c; return true; } } } return false; }
int main(int c, char** a) { string mode = a[1];
  if (mode == "cut" || mode == "one") { int q0 = atoi(a[mode == "one" ? 3 : 4]); long S = 0, NO = 0, ST = 0, SB = 0; int n1 = mode == "one" ? 0 : atoi(a[2]), n2 = mode == "one" ? 0 : atoi(a[3]);
    for (int n = n1; n <= n2; n++) { vector<string> W; if (mode == "one") W = {a[2]}; else W = tails(n); atomic<size_t> nx{0}; atomic<long> pr{0}, no{0}, st{0}, sb{0}; vector<thread> th; mutex mu;
      for (unsigned h = 0; h < max(1u, thread::hardware_concurrency()); h++) th.emplace_back([&] { for (size_t k; (k = nx++) < W.size();) { Lob T(W[k]); for (int p = 0; p <= 2; p++) for (int q = q0; q < T.G(); q++) { if (excluded(T, p, q)) continue; pr++; Cut e; if (!find(T, p, q, e)) { no++; if (getenv("SHOW")) { lock_guard<mutex> l(mu); printf("no cut %s %d %d\n", T.w.c_str(), p, q); } continue; }
          if (mode == "one") printf("%s %d %d = %s (%d,%d) | %s (%d,%d)\n", T.w.c_str(), p, q, e.x.c_str(), e.p, e.r, e.y.c_str(), e.d, e.s);
          Cut f = e, g = e; string w = T.w; for (int z = 0; z < 2; z++) { w = longer(w); int Q = q + 4 * (z + 1); f.x = longer(f.x); f.r += 4; st++; if (!ok(f, w, p, Q)) sb++; if (q <= 15) { g.y = longer(g.y); st++; if (!ok(g, w, p, q)) sb++; } } } } });
      for (auto& x : th) x.join(); printf("n=%d words %zu pairs %ld without a cut %ld; steps n -> n+8 tried %ld, false %ld\n", n, W.size(), (long)pr, (long)no, (long)st, (long)sb); fflush(stdout); S += pr; NO += no; ST += st; SB += sb; }
    printf("sum: pairs %ld without a cut %ld steps %ld false %ld\n", S, NO, ST, SB); }
  if (mode == "same") { long N = 0, bad = 0, weak = 0, E = 0; for (int n = atoi(a[2]); n <= atoi(a[3]); n++) for (auto& w : tails(n)) { Lob T(w), U(longer(w)); for (int p = 0; p <= 2; p++) for (int q = 4; q < T.G(); q++) { bool e = excluded(T, p, q), f = excluded(U, p, q), g = excluded(U, p, q + 4); N += 2; E += e; if (e != g || (f && !e)) bad++; if (e && !f) { weak++; if (q != T.G() - 1) bad++; } } }
    printf("comparisons %ld (excluded pairs %ld), against Lemma 1: %ld; excluded, then not, with q at the top: %ld\n", N, E, bad, weak); }
  if (mode == "sides") for (int n = atoi(a[2]); n <= atoi(a[3]); n++) { int m = n, d = 0; for (auto& w : tails(n)) { Lob T(w); m = min(m, min(T.size[0], T.size[1])); d = max(d, abs(T.size[0] - T.size[1])); } printf("n=%d least side %d, largest difference %d\n", n, m, d); }
  if (mode == "strip") for (int n = atoi(a[2]); n <= atoi(a[3]); n++) { int c0 = atoi(a[4]), most = -1; long pr = 0, far = 0, no = 0, ex = 0, st = 0, sb = 0; string who;
    for (auto& w : tails(n)) { Lob T(w); for (int p = 3; p <= T.size[0] - 4; p++) for (int q = p + 1; q <= T.G() - 4; q++) { if (q - p < c0 && !getenv("ALL")) continue; if (excluded(T, p, q)) { ex++; continue; } pr++; if (q - p >= c0) far++; Cut e; if (!findstrip(T, p, q, e)) { no++; if (q - p > most) most = q - p, who = w + " " + to_string(p) + " " + to_string(q); continue; } if (q - p < c0) continue;
        Cut f = e, g = e, h = e; string u = w; for (int z = 1; z <= 2; z++) { u = longer(u); f.y = longer(f.y); g.x = longer(g.x); g.r += 4; h.x = g.x; h.r = g.r; h.p += 4; st += 3; sb += !okstrip(f, u, p, q) + !okstrip(g, u, p, q + 4 * z) + !okstrip(h, u, p + 4 * z, q + 4 * z); } } }
    printf("n=%d pairs %ld (excluded %ld), with q - p >= %d: %ld; without a cut %ld, the largest q - p among them %d (%s); steps %ld false %ld\n", n, pr, ex, c0, far, no, most, who.c_str(), st, sb); fflush(stdout); }
  return 0; }
