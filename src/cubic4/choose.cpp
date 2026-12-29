// ./choose rows SAMPLE : for every new letter Y (not the parity letter p), which old letter X can it stand for most often?
#include "solve4.h"
int main(int c, char **v) { int S = atoi(v[2]); string old = "acdfghijk"; vector<vector<array<string,3>>> R(old.size()); vector<vector<pair<int,int>>> PQ(old.size());
  { ifstream f(v[1]); string s; vector<string> L; while (getline(f, s)) L.push_back(s); mt19937 g(2); shuffle(L.begin(), L.end(), g);
    for (auto &l : L) { istringstream in(l); string k, w; int p = -1, q, r = 0; in >> k; if (k == "B") in >> p >> w >> q; else { in >> w >> q >> r; w = "e" + w; p = r; } for (size_t i = 0; i < old.size(); i++) if ((int)R[i].size() < S && count(w.begin(), w.end(), old[i])) R[i].push_back({w, "", ""}), PQ[i].push_back({p, q}); } }
  string news; for (int y = 11; y < NL; y++) if (LT[y] != 'p') news += LT[y]; atomic<size_t> nx{0}; vector<string> out(news.size()); vector<thread> th;
  for (int t = 0; t < 4; t++) th.emplace_back([&] { size_t j; while ((j = nx++) < news.size()) { vector<pair<int,char>> res; for (size_t i = 0; i < old.size(); i++) { int bad = 0; for (size_t n = 0; n < R[i].size(); n++) { string u = R[i][n][0]; for (char &ch : u) if (ch == old[i]) ch = news[j]; Tree tr(u, false); if (tr.n > 127) { bad++; continue; } Search se(tr); int z = -1; auto [p, q] = PQ[i][n]; for (int a = 0; a < 40 && z < 0; a++) z = se.run(p, q >= 16 ? -1 : q, 300 + 4 * tr.n, 1, a); bad += z <= 0; } res.push_back({bad, old[i]}); }
        sort(res.begin(), res.end()); out[j] = string(1, news[j]) + " " + to_string(WT[lid(news[j])]) + " nodes:"; for (int i = 0; i < 4; i++) out[j] += string(" ") + res[i].second + "=" + to_string(res[i].first); } });
  for (auto &t : th) t.join(); for (auto &o : out) puts(o.c_str()); }
