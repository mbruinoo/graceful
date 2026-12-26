// Part (b). Reads "C word p q t places": tests the labelling from the definition, compares the two states (section 4) at sums t and
// t + 8, pastes as in the Pasting Lemma, tests what comes out, and lists which pairs are reached.   usage: blocks n1 n2 file ... (needed: n1..n2)
#include "tail.h"
struct State { int a[2], i, j, dl, dr; V code; bool ok; };
static State state(const Lob& T, const V& f, int t) {
  State s; s.ok = true; vector<char> placed(T.n, 0), open(T.L, 0); placed[T.begin()] = placed[T.end()] = 1;
  for (auto& e : T.edge) if (f[e.first] + f[e.second] < t) placed[e.first] = placed[e.second] = 1; else open[T.step[e.first]] = open[T.step[e.second]] = 1;
  s.i = 0; while (s.i < T.L && !open[s.i]) s.i++; s.j = T.L - 1; while (s.j >= 0 && !open[s.j]) s.j--;
  if (s.i >= s.j) { s.ok = false; return s; }
  set<int> occ[2]; for (int v = 0; v < T.n; v++) if (placed[v]) occ[T.side[v]].insert(f[v]);
  for (int z = 0; z < 2; z++) { s.a[z] = 0; while (occ[z].count(s.a[z])) s.a[z]++; }
  // the empty steps that separate the two strands: take the longest run of steps without a placed node
  V has(T.L, 0); for (int v = 0; v < T.n; v++) if (placed[v]) has[T.step[v]] = 1;
  int best = 0, at = -1; for (int x = s.i; x <= s.j; x++) if (!has[x]) { int y = x; while (y < s.j && !has[y + 1]) y++; if (y - x + 1 > best) best = y - x + 1, at = x; x = y; }
  if (!best) { s.ok = false; return s; }
  s.dl = at - s.i; s.dr = s.j - (at + best - 1);                               // placed nodes only in the first dl and the last dr unfinished steps
  if (s.j - s.i + 1 <= 2 * max(s.dl, s.dr)) s.ok = false;                       // item 5, with K = max(dl, dr)
  for (int x = s.i; x < s.j; x++) if (T.w[x] + T.w[x + 1] != '0' + '2') s.ok = false;       // all unfinished steps alternate 0 2 0 2
  s.code = {t - s.a[0] - s.a[1], T.w[s.i], s.i & 1, T.w[s.j], s.j & 1, s.dl, s.dr};
  for (int z = 0; z < 2; z++) { s.code.push_back(-1000); for (int x : occ[z]) if (x > s.a[z]) s.code.push_back(x - s.a[z]); }
  for (int e = 0; e < 2; e++) for (int d = 0; d < (e ? s.dr : s.dl); d++) { int x = e ? s.j - d : s.i + d; for (int v = T.first[x]; v < T.n && T.step[v] == x; v++) s.code.push_back(placed[v] ? f[v] - s.a[T.side[v]] : -2000); }
  return s; }
// finished steps of (W, g) at state S, unfinished steps of (U, h) at state R
static void paste(const Lob& W, const V& g, const State& S, const Lob& U, const V& h, const State& R, string& w, V& f) {
  w = W.w.substr(0, S.i) + U.w.substr(R.i, R.j - R.i + 1) + W.w.substr(S.j + 1); f.clear();
  for (int v = 0; v < W.n; v++) if (W.step[v] < S.i) f.push_back(g[v]);
  for (int v = 0; v < U.n; v++) if (U.step[v] >= R.i && U.step[v] <= R.j) f.push_back(h[v] - R.a[U.side[v]] + S.a[U.side[v]]);
  for (int v = 0; v < W.n; v++) if (W.step[v] > S.j) f.push_back(g[v]); }
int main(int c, char** a) {
  int n1 = atoi(a[1]), n2 = atoi(a[2]), H = max(1u, thread::hardware_concurrency()); vector<string> lines; string s;
  for (int k = 3; k < c; k++) { ifstream in(a[k]); while (getline(in, s)) lines.push_back(s); }
  vector<unordered_set<string>> cov(H); atomic<size_t> nx{0}; atomic<long> badlab{0}, badst{0}, badpaste{0}, tests{0}, badword{0}; atomic<int> big{0}, sml{999}, gap{999}; mutex mu; map<int,long> hist;
  vector<thread> th; for (int h = 0; h < H; h++) th.emplace_back([&, h] { for (size_t k; (k = nx++) < lines.size();) {
    istringstream is(lines[k]); string C, w; int p, q, t; is >> C >> w >> p >> q >> t; V f; for (int x; is >> x;) f.push_back(x); Lob T(w);
    if (!holds(T, f, p, q)) { badlab++; continue; }
    State A = state(T, f, t), B = state(T, f, t + 8); if (!A.ok || !B.ok || A.code != B.code) { badst++; continue; }
    int m = (B.i - A.i) + (A.j - B.j); { lock_guard<mutex> l(mu); hist[m]++; } if (m != 4) { badst++; continue; }
    string key = " " + to_string(p) + " " + to_string(q); auto reach = [&](const Lob& U) { if (U.n >= n1 && U.n <= n2) cov[h].insert(U.w + key); if (U.n > big) big = U.n; if (U.n < sml) sml = U.n; };
    reach(T); string x; V g; int r = 0;
    paste(T, f, A, T, f, B, x, g); { Lob U(x); tests++; if (!holds(U, g, p, q)) badpaste++; else reach(U); }                            // block taken out
    Lob W = T; V e = f; State SA = A; for (; r < 12; r++) { paste(T, f, B, W, e, SA, x, g); Lob U(x); tests++; if (!holds(U, g, p, q)) { badpaste++; break; } // one more block
      if (x != longer(W.w)) badword++; State N = state(U, g, t); if (!N.ok || N.code != A.code) { badst++; break; } reach(U); W = U; e = g; SA = N; } } });
  for (auto& x : th) x.join(); for (int h = 1; h < H; h++) cov[0].insert(cov[h].begin(), cov[h].end());
  printf("labellings read %zu: not a labelling %ld, states not equal %ld; pastings tested %ld, false %ld, wrong word %ld; %d to %d nodes; steps per block:", lines.size(), (long)badlab, (long)badst, (long)tests, (long)badpaste, (long)badword, (int)sml, (int)big);
  for (auto& x : hist) printf(" %d (%ld times)", x.first, x.second); puts("");
  long A = 0, R = 0, X = 0; for (int n = n1; n <= n2; n++) { long al = 0, ex = 0, re = 0; for (auto& w : tails(n)) { Lob T(w); for (int p = 0; p <= 2; p++) for (int q = 4; q <= 11 && q < T.G(); q++) { if (excluded(T, p, q)) { ex++; continue; } al++;
      if (cov[0].count(w + " " + to_string(p) + " " + to_string(q))) re++; else fprintf(stderr, "%s %d %d\n", w.c_str(), p, q); } } printf("n=%d pairs %ld (excluded %ld) reached %ld\n", n, al, ex, re); A += al; R += re; X += ex; }
  printf("sum: pairs %ld, excluded %ld, reached %ld, not reached %ld\n", A, X, R, A - R); }
