#include "../resets/table.h"
int main(int c, char **v) { load(vector<string>(v + 1, v + c)); fprintf(stderr, "%zu trie nodes\n", T.size());
  for (int P0 : {0, 1, 2, 5}) { int pre = P0 == 5 ? 4 : 0; set<pair<S,unsigned>> st; long leaves = 0, open = 0; vector<S> cur{S{root[P0]}}, nx;
    for (int d = 1; d <= 24 && !cur.empty(); d++) { nx.clear(); for (auto &x : cur) for (int l = 0; l < 15; l++) { if (pre && (d <= pre ? l != 14 : d == pre + 1 && l == 14)) continue; S s; unsigned m = step(x, l, s);
          if (m & 7) { leaves++; st.insert({s, m & 7}); } else nx.push_back(s); } cur.swap(nx); open += cur.size(); }
    long one = 0, sz = 0; for (auto &x : st) one += __builtin_popcount(x.second) == 1, sz += x.first.size(); printf("from %d: listed stretches %ld, distinct (state, exits) %zu, with one exit %ld, mean state size %.0f\n", P0, leaves, st.size(), one, (double)sz / st.size()); } }
