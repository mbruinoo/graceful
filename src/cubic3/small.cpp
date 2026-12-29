// ./small N : every tree of the class with 2..N nodes, each settled by complete search (both colourings are one here).
#include "solve.h"
int main(int c, char **v) { int N = atoi(v[1]); unordered_map<string, vector<string>> T; long words = 0;
  function<void(string,int)> go = [&](string w, int m) { words++; Tree t(w + "e", true); T[canon(t)].push_back(w + "e"); for (int l = 0; l < NL; l++) if (m + WT[l] <= N) go(w + LT[l], m + WT[l]); };
  go("", 2);
  vector<vector<string>*> A; for (auto &p : T) A.push_back(&p.second); fprintf(stderr, "words %ld, trees %zu\n", words, A.size());
  atomic<size_t> nx{0}; mutex mu; vector<pair<int,string>> none; vector<long> cnt(N + 1); vector<thread> th;
  for (int k = 0; k < 4; k++) th.emplace_back([&] { size_t i; while ((i = nx++) < A.size()) { string w = (*A[i])[0]; Tree t(w, true); Search s(t); int z = -1; for (int r = 0; r < 200 && z < 0; r++) z = s.run(-1, -1, 2000, 1, r); if (z < 0) z = s.run(-1, -1, 2000000000L, 1, 0); if (z > 0) assert(valid(t, s.f));
        lock_guard<mutex> g(mu); cnt[t.n]++; if (z == 0) { string all; bool par = false; for (auto &x : *A[i]) { if (parityword(x)) par = true; all += " " + x; } none.push_back({t.n, (par ? "PARITY" : "other ") + all}); } } });
  for (auto &x : th) x.join(); sort(none.begin(), none.end()); printf("trees by nodes:"); for (int n = 2; n <= N; n++) printf(" %d:%ld", n, cnt[n]); printf("\nwithout an alpha-labelling: %zu\n", none.size()); for (auto &p : none) printf("%d %s\n", p.first, p.second.c_str()); }
