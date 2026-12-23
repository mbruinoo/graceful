// lister_check n: the lister of exact.cpp against the census: number of labellings of every rooted tree on n nodes.
#include "core.h"
#define main exact_main
#include "exact.cpp"
#undef main
int main(int, char** a) { Space s; int n = atoi(a[1]); s.build(n); map<u64,int> C; for (u64 x : s.code) C[Shape(s, x).rooted()]++; int bad = 0; for (auto& e : C) { string w = name(e.first); vector<V> g(n); V st; int k = 0; for (char h : w) if (h == '(') { if (st.size()) g[st.back()].push_back(k), g[k].push_back(st.back()); st.push_back(k++); } else st.pop_back(); Sol A; A.all(g, 1 << 30); bad += (int)A.out.size() != e.second; } printf("n %d: %zu rooted trees, %d with a different number of labellings\n", n, C.size(), bad); }
