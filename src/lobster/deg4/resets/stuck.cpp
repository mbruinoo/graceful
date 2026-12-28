// Which words have NO first stretch with a block from place P0 to a place in EXITS?
//   ./stuck P0 EXITS MAXL CAP OUT rows...     EXITS: digits, e.g. 0 or 03.  Grows only the stuck words, letter by letter.
// A stretch here may be composed of blocks (the joins of ../tree.cpp).  OUT: the stuck words of the last depth reached.
#include "table.h"
int main(int c, char **v) { int p0 = atoi(v[1]); unsigned ex = 0; for (char x : string(v[2])) ex |= 1u << val(x); int D = atoi(v[3]); long cap = atol(v[4]); load(vector<string>(v + 6, v + c));
  vector<pair<string,S>> cur{{"", S{root[p0]}}}, nx;
  for (int d = 1; d <= D; d++) { nx.clear(); for (auto &x : cur) for (int l = 0; l < 15; l++) { S o; if (!(step(x.second, l, o) & ex)) nx.push_back({x.first + LT[l], o}); }
    cur.swap(nx); printf("p=%d exits %s depth %d stuck %zu\n", p0, v[2], d, cur.size()); fflush(stdout); FILE *f = fopen(v[5], "w"); for (auto &x : cur) fprintf(f, "%s\n", x.first.c_str()); fclose(f); if (cur.empty() || (long)cur.size() > cap) break; } }
