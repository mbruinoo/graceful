// Enumerate every line on m dots with defect <= K exactly once (lengths m-1 down to 1, c_d brackets of length d at
// increasing positions, union-find with rollback; a line = a tree drawn on the slots). Parallel over a task list.
#pragma once
#include "core.h"
#include <cstring>
#include <omp.h>
#include <functional>
struct UFR { int m, p[MX], sz[MX], hist[2 * MX], hn = 0;
  void init(int mm) { m = mm; for (int i = 0; i < m; i++) { p[i] = i; sz[i] = 1; } hn = 0; }
  int f(int x) { while (p[x] != x) x = p[x]; return x; }
  bool unite(int a, int b) { a = f(a); b = f(b); if (a == b) return false; if (sz[a] > sz[b]) swap(a, b); p[a] = b; sz[b] += sz[a]; hist[hn++] = a; return true; }
  void undo() { int a = hist[--hn]; sz[p[a]] -= sz[a]; p[a] = a; } };
struct EnumTask { int A[MX], B[MX], ne, d, miss; };
template <class F> struct Enumerator {
  int m, K; F& fn; vector<EnumTask>* collect = nullptr; int stopAt = -1; int tid = 0;
  Enumerator(int m_, int K_, F& f) : m(m_), K(K_), fn(f) {}
  void rec(int d, int ne, int miss, int* A, int* B, UFR& uf) {
    if (collect && d == stopAt) { EnumTask t; memcpy(t.A, A, sizeof t.A); memcpy(t.B, B, sizeof t.B); t.ne = ne; t.d = d; t.miss = miss; collect->push_back(t); return; }
    if (d == 0) { if (ne == m - 1) fn(A, B, tid); return; }
    int need = m - 1 - ne;
    for (int c = 0; c <= min(need, m - d); c++) { int nm = miss + (c == 0); if (nm > K) continue; place(d, c, 0, ne, nm, A, B, uf); }
  }
  void place(int d, int c, int from, int ne, int miss, int* A, int* B, UFR& uf) {
    if (c == 0) { rec(d - 1, ne, miss, A, B, uf); return; }
    for (int p = from; p + d < m; p++) { if (!uf.unite(p, p + d)) continue; A[ne] = p; B[ne] = p + d; place(d, c - 1, p + 1, ne + 1, miss, A, B, uf); uf.undo(); }
  }
  void run() {
    vector<EnumTask> tasks; { int A[MX], B[MX]; UFR uf; uf.init(m); collect = &tasks; stopAt = max(1, m - 4); rec(m - 1, 0, 0, A, B, uf); collect = nullptr; }
    #pragma omp parallel for schedule(dynamic, 1)
    for (size_t i = 0; i < tasks.size(); i++) {
      Enumerator<F> E(*this); E.tid = omp_get_thread_num(); EnumTask t = tasks[i]; UFR uf; uf.init(m);
      for (int e = 0; e < t.ne; e++) uf.unite(t.A[e], t.B[e]);
      E.rec(t.d, t.ne, t.miss, t.A, t.B, uf);
    }
  }
};
