// ./fix words rows... [env ASK=k: for each word still refused, print "s p -1" for the suffix s of k letters and each place p
// the prefix before it arrives on; else: print "word mask0,mask1,..." for refused words]
#include "../resets/table.h"
int main(int c, char **v) { load(vector<string>(v + 2, v + c)); ifstream f(v[1]); string w; int k = getenv("ASK") ? atoi(getenv("ASK")) : 0; long n = 0, bad = 0; set<string> out; FILE *o = fopen("still.txt", "w");
  while (f >> w) { n++; S s{root[16], root[0]}, t; sort(s.begin(), s.end()); vector<unsigned> M{1}; unsigned m = 0; for (char ch : w) { m = step(s, val(ch), t); s.swap(t); M.push_back(m); } if (m) continue; bad++; fprintf(o, "%s\n", w.c_str());
    if (k && k <= (int)w.size()) { int i = w.size() - k; for (int p = 0; p < 16; p++) if (M[i] >> p & 1) out.insert(w.substr(i) + " " + to_string(p) + " -1"); if (i == 0) out.insert(w + " T"); } }
  for (auto &l : out) puts(l.c_str()); fprintf(stderr, "words %ld, refused %ld, asks %zu\n", n, bad, out.size()); fclose(o); }
