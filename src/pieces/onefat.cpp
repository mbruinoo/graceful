// onefat.cpp: f-good lines.  (T, v) with exactly two spares, f a leaf-bearing dot other than v.  A line is f-good when a leaf y of f peels alone and every other leaf-bearing dot w,
// up to symmetries of (T, v) fixing f, has a leaf that peels alone or in a true pair after which y still peels alone.  Then f can carry any larger number of leaves.
// usage: ./onefat MAXN OUTFILE      output line: n tree([ ] = f) leaves-on-f lines alone good
#include "bl.h"
struct R { string t; int k = 0; long n = 0, one = 0, good = 0; };
int main(int, char** a) { int N = atoi(a[1]); FILE* F = fopen(a[2], "w"); vector<SSet> S(N + 1); seed(S);
  for (int m = 2; m <= N; m++) { vector<unordered_map<u64, R>> Q(NT);
    if (m >= 5) par([&](int s, int th) { Tr T; vector<int> lf; vector<Pred> P; vector<u8> fl; for (auto& it : S[m].h[s]) { const L& x = it.first; adj(x, m, T.AD); int j = 0; for (int y : T.AD[0]) j += T.AD[y].size() == 1; if (j != 2) continue; T.dfsh(0, -1); leaves(T.AD, m, lf); vector<int> cnt(m, 0); for (int y : lf) cnt[T.AD[y][0]]++; cnt[0] = 0; preds(x, m, lf, S, P, fl); vector<vector<int>> ones(m); for (auto& p : P) if (p.q < 0 && T.AD[p.y][0]) ones[T.AD[p.y][0]].push_back(p.y); set<u64> done;
        for (int f = 1; f < m; f++) if (cnt[f]) { u64 key = T.marked(f); auto& r = Q[th][key]; if (r.t.empty()) { r.t = T.mstr(0, -1, f); r.k = cnt[f]; } if (done.insert(key).second) r.n++; if (ones[f].empty()) continue; r.one++; bool good = false; u8 lab[MX] = {0}; lab[f] = 1; vector<u64> hm(m, 0); for (int w = 1; w < m; w++) if (cnt[w] && w != f) { lab[w] = 2; hm[w] = lhash(T.AD, 0, -1, lab); lab[w] = 0; }
          for (int y : ones[f]) { vector<char> ok(m, 0); for (int w = 1; w < m; w++) ok[w] = !ones[w].empty(); L t; for (auto& p : P) if (p.q >= 0 && !(ok[T.AD[p.y][0]] && ok[T.AD[p.q][0]]) && p.y != y && p.q != y && cut(p.z, m - 2, 1 << (y - (p.y < y) - (p.q < y)), 1, t)) ok[T.AD[p.y][0]] = ok[T.AD[p.q][0]] = 1;
            bool gd = true; for (int w = 1; w < m && gd; w++) if (cnt[w] && !ok[w]) { gd = false; for (int u = 1; u < m; u++) if (cnt[u] && u != f && ok[u] && hm[u] == hm[w]) gd = true; } if (gd) { good = true; break; } } r.good += good; } } });
    for (int i = 1; i < NT; i++) for (auto& q : Q[i]) { auto it = Q[0].find(q.first); if (it == Q[0].end()) Q[0].insert(q); else { auto& r = it->second; auto& o = q.second; r.n += o.n; r.one += o.one; r.good += o.good; } }
    map<int, array<long, 3>> h; map<int, string> e; for (auto& q : Q[0]) { auto& r = q.second; auto& z = h[r.k]; z[0]++; z[1] += r.one > 0; z[2] += r.good > 0; if (!r.good) e[r.k] = max(e[r.k], r.t); fprintf(F, "%d %s %d %ld %ld %ld\n", m, r.t.c_str(), r.k, r.n, r.one, r.good); } fflush(F);
    printf("m=%d", m); for (auto& z : h) if (z.first < 7) printf(" | on f %d: (T,f) %ld alone %ld good %ld %s", z.first, z.second[0], z.second[1], z.second[2], e[z.first].c_str()); puts(""); fflush(stdout);
    if (m < N) grow(S, m, N); if (m >= 3) S[m - 2].clear(); } }
