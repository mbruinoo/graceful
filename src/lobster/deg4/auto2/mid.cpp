// ./mid TOP words rows... : for the refused words, the (place, next letters) pairs most of them share: at every position the
// places reached so far, with the next 1..7 letters.  Prints the TOP most frequent as "letters p".
#include "../resets/table.h"
int main(int c, char **v) { long top = atol(v[1]); load(vector<string>(v + 3, v + c)); ifstream f(v[2]); string w; unordered_map<string, long> n;
  while (f >> w) { S s{root[16], root[0]}, t; sort(s.begin(), s.end()); unsigned m = 1;
    for (size_t i = 0; i < w.size(); i++) { for (int p = 0; p < 16; p++) if (m >> p & 1) for (int k = 1; k <= 7 && i + k <= w.size(); k++) n[w.substr(i, k) + " " + to_string(p)]++; m = step(s, val(w[i]), t); s.swap(t); } }
  vector<pair<long, string>> a; for (auto &x : n) a.push_back({x.second, x.first}); sort(a.begin(), a.end(), [](auto &x, auto &y) { return x.first != y.first ? x.first > y.first : x.second.size() != y.second.size() ? x.second.size() < y.second.size() : x.second < y.second; });
  long k = 0; for (auto &x : a) { if (x.first < 3 || k++ >= top) break; puts(x.second.c_str()); } }
