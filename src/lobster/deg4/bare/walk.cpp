// The second program: walks the words with no first stretch into W = {0,1,2}, from the rows alone (../resets/table.h, no search).
//   ./walk P PRE DEPTH OUT rows...   words from place P (PRE > 0: only those beginning with PRE bare letters and then another letter).
// Prints the number still open at each length and the open words of the last length.  OUT: every open word that ends in e
// (that is, a whole rest of a tree) with no finish at all in the rows: the endings still to be asked.
#include "../resets/table.h"
int main(int c, char **v) { int P0 = atoi(v[1]), pre = atoi(v[2]), D = atoi(v[3]); load(vector<string>(v + 5, v + c)); FILE *o = fopen(v[4], "w");
  vector<pair<string,S>> cur{{"", S{root[P0]}}}, nx; long rests = 0, bad = 0;
  for (int d = 1; d <= D; d++) { nx.clear(); for (auto &x : cur) for (int l = 0; l < 15; l++) { if (pre && (d <= pre ? l != 14 : d == pre + 1 && l == 14)) continue; S s; unsigned m = step(x.second, l, s); bool open = !(m & 7); if (!open) continue;
        if (l == 14) { rests++; if (!m) { bad++; fprintf(o, "%d %s\n", P0, (x.first + 'e').c_str()); } } nx.push_back({x.first + LT[l], s}); }
    cur.swap(nx); printf("p=%d depth %d open %zu\n", P0, d, cur.size()); if (cur.empty()) break; }
  if (cur.size() < 20) for (auto &x : cur) printf("  left %s\n", x.first.c_str()); printf("p=%d rests %ld, with no finish in the rows %ld\n", P0, rests, bad); fclose(o); }
