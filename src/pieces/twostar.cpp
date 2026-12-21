// twostar.cpp: all graceful lines of v (slot 0) + stars u1 (a leaves), u2 (b leaves) + j spares, n <= N.  Do both stars ever have a leaf peeling alone?   usage: ./twostar N
#include <bits/stdc++.h>
using namespace std; int n, U1, U2, own[32]; long tot, both; map<array<int,3>, array<long,2>> R; map<array<int,3>, string> E;
// own[s]: 0 child of v, 1 leaf of u1, 2 leaf of u2, -1 free
static void done() { int a = 0, b = 0, j = 0; int len[32]; for (int s = 1; s < n; s++) { if (s == U1 || s == U2) { len[s] = s; continue; } if (own[s] == 0) { j++; len[s] = s; } else if (own[s] == 1) { a++; len[s] = abs(s - U1); } else { b++; len[s] = abs(s - U2); } } if (!a || !b) return;
  bool ok[3] = {0}; for (int y = 1; y < n; y++) if (y != U1 && y != U2 && own[y]) { bool g = true; for (int s = 1; s < n && g; s++) if (s != y) { int p = (s == U1 || s == U2 || !own[s]) ? 0 : own[s] == 1 ? U1 : U2; bool ov = min(s, p) < y && y < max(s, p); if (ov != (len[s] > len[y])) g = false; } if (g) ok[own[y]] = true; }
  auto& r = R[{min(a, b), max(a, b), j}]; r[0]++; if (ok[1] && ok[2]) { r[1]++; string s; for (int i = 1; i < n; i++) s += (i == U1 ? "U" : i == U2 ? "W" : own[i] == 0 ? "." : own[i] == 1 ? "u" : "w"); E[{min(a, b), max(a, b), j}] = s; } }
static void rec(int d, unsigned used) { while (d && (used >> d & 1)) d--; if (!d) { done(); return; } // bracket of length d
  if (own[d] == -1) { own[d] = 0; rec(d - 1, used | 1u << d); own[d] = -1; }
  int us[2] = {U1, U2}; for (int i = 0; i < 2; i++) for (int s : {us[i] - d, us[i] + d}) if (s > 0 && s < n && own[s] == -1) { own[s] = i + 1; rec(d - 1, used | 1u << d); own[s] = -1; } }
int main(int, char** a) { int N = atoi(a[1]); for (n = 7; n <= N; n++) for (U1 = 1; U1 < n; U1++) for (U2 = U1 + 1; U2 < n; U2++) { fill(own, own + 32, -1); own[0] = own[U1] = own[U2] = 0; rec(n - 1, 1u << U1 | 1u << U2); }
  map<int, array<long,3>> t; for (auto& r : R) { auto& z = t[r.first[0] + r.first[1] + r.first[2] + 3]; z[0]++; z[1] += r.second[0]; z[2] += r.second[1]; } for (auto& z : t) printf("n=%d shapes %ld lines %ld with both alone %ld\n", z.first, z.second[0], z.second[1], z.second[2]); int c = 0; for (auto& e : E) if (c++ < 30) printf("a=%d b=%d j=%d %s\n", e.first[0], e.first[1], e.first[2], e.second.c_str()); }
