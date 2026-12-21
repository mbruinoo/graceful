// conj.cpp: brute-force search for conjunctions of 1, 2 or 3 literals (feature <= t, >= t, == t) with no exception.
// ./conj FEATFILE TARGET(1 live, 0 dead) CLASS(-1 any) SMIN SMAX MINSUP [MAXLIT=2] [CAPROWS] [exclude feature names ...]
// prints rules with the most support, greedily: a rule is shown only if at least a third of its rows are not covered by those above it.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef vector<u64> BS;
int main(int c, char** v) { string file = v[1]; int tgt = atoi(v[2]), cls = atoi(v[3]), a = atoi(v[4]), b = atoi(v[5]); long ms = atol(v[6]); int ml = c > 7 ? atoi(v[7]) : 2; long cap = c > 8 ? atol(v[8]) : 1L << 40; set<string> ex; for (int i = 9; i < c; i++) ex.insert(v[i]);
  ifstream f(file); string ln; getline(f, ln); vector<string> nm; { stringstream q(ln); string x; while (q >> x) nm.push_back(x); } int K = nm.size(), si = find(nm.begin(), nm.end(), "s") - nm.begin();
  vector<vector<int>> X; while (getline(f, ln)) { vector<int> r(K); char* p = &ln[0]; for (int i = 0; i < K; i++) r[i] = strtol(p, &p, 10); if ((cls < 0 || r[0] == cls) && r[si] >= a && r[si] <= b) X.push_back(r); }
  mt19937 g(1); shuffle(X.begin(), X.end(), g); if ((long)X.size() > cap) X.resize(cap); stable_sort(X.begin(), X.end(), [&](auto& p, auto& q) { return (p[1] == tgt) > (q[1] == tgt); });
  long N = X.size(), P = 0; for (auto& r : X) P += r[1] == tgt; long wp = (P + 63) / 64, wn = (N - P + 63) / 64; fprintf(stderr, "rows %ld target %ld\n", N, P);
  struct Lit { string s; BS p, q; long sp, sq; }; vector<Lit> L; set<pair<BS, BS>> seen;
  for (int i = 2; i < K; i++) { if (ex.count(nm[i])) continue; set<int> u; for (auto& r : X) u.insert(r[i]); vector<int> uv(u.begin(), u.end()); if (uv.size() < 2) continue;
    for (int o = 0; o < 3; o++) for (size_t t = 0; t < uv.size(); t++) { if (uv.size() > 14 && t > 9 && t + 4 < uv.size() && o != 1) continue; if (o == 0 && t + 1 == uv.size()) continue; if (o == 1 && t == 0) continue; if (o == 2 && (t == 0 || t + 1 == uv.size())) continue;
      Lit l; l.s = nm[i] + (o == 0 ? "<=" : o == 1 ? ">=" : "=") + to_string(uv[t]); l.p.assign(wp, 0); l.q.assign(wn, 0); l.sp = l.sq = 0;
      for (long j = 0; j < N; j++) { int x = X[j][i]; bool h = o == 0 ? x <= uv[t] : o == 1 ? x >= uv[t] : x == uv[t]; if (!h) continue; if (j < P) l.p[j >> 6] |= 1ULL << (j & 63), l.sp++; else l.q[(j - P) >> 6] |= 1ULL << ((j - P) & 63), l.sq++; }
      if (l.sp < ms) continue; if (!seen.insert({l.p, l.q}).second) continue; L.push_back(move(l)); } }
  int M = L.size(); fprintf(stderr, "literals %d\n", M); struct R { long sup; vector<int> l; }; vector<R> out;
  vector<char> pure(M, 0); for (int i = 0; i < M; i++) if (!L[i].sq) { pure[i] = 1; out.push_back({L[i].sp, {i}}); }
  auto ap = [&](const u64* x, const u64* y, long w) { long s = 0; for (long k = 0; k < w; k++) s += __builtin_popcountll(x[k] & y[k]); return s; };
  auto dis = [&](const u64* x, const u64* y, long w) { for (long k = 0; k < w; k++) if (x[k] & y[k]) return false; return true; };
  if (ml >= 2) {
  #pragma omp parallel for schedule(dynamic, 4)
  for (int i = 0; i < M; i++) { if (pure[i]) continue; vector<R> loc; BS p(wp), q(wn); long bar = ms;
    for (int j = i + 1; j < M; j++) { if (pure[j]) continue; long s = ap(L[i].p.data(), L[j].p.data(), wp); if (s < ms || s == L[i].sp && 0) continue;
      if (dis(L[i].q.data(), L[j].q.data(), wn)) { loc.push_back({s, {i, j}}); continue; } if (ml < 3) continue;
      long nq = 0; for (long k = 0; k < wn; k++) nq += __builtin_popcountll(q[k] = L[i].q[k] & L[j].q[k]); if (nq > (long)L[i].sq * 0.9 || nq > (long)L[j].sq * 0.9) continue; for (long k = 0; k < wp; k++) p[k] = L[i].p[k] & L[j].p[k];
      for (int z = j + 1; z < M; z++) { if (pure[z] || L[z].sp < bar || !dis(q.data(), L[z].q.data(), wn)) continue; long t = ap(p.data(), L[z].p.data(), wp); if (t >= bar) { loc.push_back({t, {i, j, z}}); if (loc.size() > 4000) { nth_element(loc.begin(), loc.begin() + 1000, loc.end(), [](auto& x, auto& y) { return x.sup > y.sup; }); loc.resize(1000); bar = max(bar, loc.back().sup); } } } }
    #pragma omp critical
    out.insert(out.end(), loc.begin(), loc.end()); } }
  sort(out.begin(), out.end(), [](auto& x, auto& y) { return x.sup != y.sup ? x.sup > y.sup : x.l.size() < y.l.size(); }); BS cv(wp, 0); long cov = 0; int shown = 0; printf("rows %ld target %ld pure rules %zu\n", N, P, out.size());
  for (auto& r : out) { if (shown >= 25) break; BS p = L[r.l[0]].p; for (size_t t = 1; t < r.l.size(); t++) for (long k = 0; k < wp; k++) p[k] &= L[r.l[t]].p[k]; long nw = 0; for (long k = 0; k < wp; k++) nw += __builtin_popcountll(p[k] & ~cv[k]); if (nw * 3 < r.sup) continue;
    for (long k = 0; k < wp; k++) cv[k] |= p[k]; cov += nw; shown++; printf("%7ld new %7ld cum %.3f  ", r.sup, nw, (double)cov / P); for (int i : r.l) printf(" %s", L[i].s.c_str()); puts(""); } }
