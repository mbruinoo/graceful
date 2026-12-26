// "Excluded" here (section 2) against the writer's test in src/lobster/solve.h, which also has a balance test.   agree n1 n2
#include <array>
#include "tail.h"
typedef unsigned U;
#include "../../../src/lobster/solve.h"
int main(int, char** a) { long N = 0, ex = 0, dif = 0, bal = 0; for (int n = atoi(a[1]); n <= atoi(a[2]); n++) for (auto& w : tails(n)) { Lob T(w); Tree S(w); for (int p = 0; p <= 2; p++) for (int q = 4; q < T.G(); q++) { Demand d; d.add(S.sp[0], p); d.add(S.sp.back(), q); int r = S.reason(d); bool e = excluded(T, p, q); N++; ex += e; bal += r == 2; dif += (r != 0) != e; } }
  printf("pairs %ld, excluded %ld, different %ld, excluded there by balance or by two nodes on one place %ld\n", N, ex, dif, bal); }
