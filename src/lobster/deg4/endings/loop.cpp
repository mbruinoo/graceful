// One round of growing the suffixes that cannot be finished, from the far end.
//   ./loop NF DELTA OUT rows...      NF: all known lines "p word" (word ends in the far end leaf; no finish from place p, so far);
//   DELTA: those of them that are new since the last round; OUT: new lines "p s+y".  p = 5 is the state inside a bare run
//   (place 5 with 4 bare nodes ahead).  A new one is a listed first stretch s from p (s arrives on places M) followed by a y
//   that has no finish from every place of M, and s+y has no finish from p either, with all rows.  Stretches that leave the
//   table in the same state are tried once; every one of them is written.
#include "../resets/table.h"
#include <thread>
#include <atomic>
struct Y { int ch[15]; bool end = false; Y() { fill(ch, ch+15, -1); } };
int main(int c, char **v) { load(vector<string>(v + 4, v + c));
  map<int, set<string>> nf, dl; { ifstream f(v[1]); int p; string w; while (f >> p >> w) nf[p].insert(w); } { ifstream f(v[2]); int p; string w; while (f >> p >> w) dl[p].insert(w); }
  // listed stretches, grouped by (from, state, arrivals)
  map<tuple<int,S,unsigned>, vector<string>> G;
  for (int P0 : {0, 1, 2, 5}) { int pre = P0 == 5 ? 4 : 0; vector<pair<string,S>> cur{{"", S{root[P0]}}}, nx;
    for (int d = 1; d <= 24 && !cur.empty(); d++) { nx.clear(); for (auto &x : cur) for (int l = 0; l < 15; l++) { if (pre && (d <= pre ? l != 14 : d == pre + 1 && l == 14)) continue; S s; unsigned m = step(x.second, l, s);
          if (m & 7) G[{P0, s, m & 7}].push_back(x.first + LT[l]); else nx.push_back({x.first + LT[l], s}); } cur.swap(nx); } }
  // a start and at least 11 bare nodes arrives inside the bare run (place 5); long runs: until the states repeat
  static const char *ST[][2] = {{"0","4"},{"0","7"},{"0","9d"},{"1","ee4"},{"1","ee5"},{"1","ee7"},{"1","ee8d"},{"1","ee9"},{"2","ee8"}};
  for (auto &st : ST) { int P0 = atoi(st[0]); string w = st[1]; S s{root[P0]}, o; for (char ch : w) { step(s, val(ch), o); s.swap(o); } set<S> seen;
    for (int n = 1; n <= 80; n++) { step(s, 14, o); s.swap(o); w += 'e'; if (n < 11) continue; if (!seen.insert(s).second) continue; G[{P0, s, 1u << 5}].push_back(w); if (n == 80) fprintf(stderr, "bare run from %d %s: states still new at 80\n", P0, st[1]); } }
  // DUMP=file: for every listed stretch, "s p q" for each place q of 0,1,2 it is not listed to arrive on (to ask the search)
  if (getenv("DUMP")) { ofstream o(getenv("DUMP")); for (auto &g : G) { int P0 = get<0>(g.first); unsigned M = get<2>(g.first); if (M >> 5 & 1) continue; for (auto &w : g.second) for (int q = 0; q < 3; q++) if (!(M >> q & 1)) o << w << " " << P0 << " " << q << "\n"; } return 0; }
  // tries of the new suffixes by place
  map<int, vector<Y>> T_; for (auto &kv : dl) { auto &t = T_[kv.first]; t.emplace_back(); for (auto &w : kv.second) { int x = 0; for (char ch : w) { int l = val(ch); if (t[x].ch[l] < 0) { t.emplace_back(); t[x].ch[l] = t.size() - 1; } x = t[x].ch[l]; } t[x].end = true; } }
  vector<const pair<const tuple<int,S,unsigned>, vector<string>>*> Gv; for (auto &g : G) Gv.push_back(&g);
  vector<set<string>> out(4); long fg[4] = {0}, fw[4] = {0}; map<int,set<string>> ys[4]; map<int,long> ps[4]; atomic<size_t> nx{0}; atomic<long> walks{0}; vector<thread> th;
  for (int t = 0; t < 4; t++) th.emplace_back([&, t] { size_t i; while ((i = nx++) < Gv.size()) { int P0; S S0; unsigned M; tie(P0, S0, M) = Gv[i]->first; vector<int> qs; for (int q = 0; q < 6; q++) if (M >> q & 1) qs.push_back(q);
        bool all = true; for (int q : qs) all &= nf.count(q) > 0; if (!all) continue;
        for (size_t a = 0; a < qs.size(); a++) { auto it = T_.find(qs[a]); if (it == T_.end()) continue; auto &tr = it->second;
          function<void(int, const S&, string&, unsigned)> go = [&](int node, const S &s, string &y, unsigned m) {
            if (tr[node].end && !m) { bool ok = true; for (int q : qs) ok &= nf.at(q).count(y) > 0; for (size_t b = 0; b < a; b++) ok &= !(dl.count(qs[b]) && dl.at(qs[b]).count(y));
              if (ok) { if (getenv("COUNT")) { if (getenv("SAMPLE")) for (auto &pre : Gv[i]->second) if ((hash<string>()(pre + y) % atol(getenv("SAMPLE"))) == 0) out[t].insert(to_string(P0) + " " + pre + y); fg[t] += 1; fw[t] += Gv[i]->second.size(); ys[t][qs[a]].insert(y); ps[t][P0]+=Gv[i]->second.size(); } else for (auto &pre : Gv[i]->second) out[t].insert(to_string(P0) + " " + pre + y); } }
            for (int l = 0; l < 15; l++) if (tr[node].ch[l] >= 0) { S o; unsigned m2 = s.empty() ? 0 : step(s, l, o); walks++; y += LT[l]; go(tr[node].ch[l], o, y, m2); y.pop_back(); } };
          string y; go(0, S0, y, 0); } } });
  for (auto &x : th) x.join(); for (int t = 1; t < 4; t++) out[0].insert(out[t].begin(), out[t].end());
  if (getenv("COUNT")) { long a = 0, b = 0; for (int t = 0; t < 4; t++) a += fg[t], b += fw[t]; printf("failing (state, y) %ld, as words %ld\n", a, b); if (getenv("SAMPLE")) { ofstream o(v[3]); for (int t = 0; t < 4; t++) for (auto &l : out[t]) o << l << "\n"; } for (int q : {0,1,2,5}) { set<string> u; for (int t = 0; t < 4; t++) u.insert(ys[t][q].begin(), ys[t][q].end()); printf("  place %d: %zu y used of %zu;", q, u.size(), nf[q].size()); long w=0; for (int t=0;t<4;t++) w+=ps[t][q]; printf(" words from place %d: %ld\n", q, w); } return 0; }
  ofstream o(v[3]); long n = 0; map<int,long> len; for (auto &l : out[0]) { int p = l[0] - '0'; string w = l.substr(2); if (nf[p].count(w)) continue; o << l << "\n"; n++; len[w.size()]++; }
  printf("groups %zu, letters walked %ld, new %ld; by length:", G.size(), (long)walks, n); for (auto &kv : len) printf(" %d:%ld", kv.first, kv.second); puts(""); }
