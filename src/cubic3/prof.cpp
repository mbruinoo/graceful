// ./prof ALPHABET rows... < words : for each word the joining places reached after each letter.
#include "table.h"
int main(int c, char **v) { string al = v[1]; initT(); for (int i = 2; i < c; i++) { ifstream f(v[i]); string L; while (getline(f, L)) addRow(L, al); } string w;
  while (cin >> w) { S s = start(), t; printf("%s\n", w.c_str()); for (size_t i = 0; i < w.size(); i++) { unsigned m = step(s, lid(w[i]), t); s.swap(t); printf("%zu %c:", i + 1, w[i]); for (int p = 0; p < 32; p++) if (m >> p & 1) printf("%d,", p); printf("(%zu) ", s.size()); } puts(""); } }
