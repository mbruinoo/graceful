// allgr.cpp: separate enumeration, sharing no code: ALL graceful lines (buildable or not) of a rooted tree with v on slot 0, by placing the inner dots one at a time, then the leaves longest missing length first.
// usage: ./allgr "(()()...)" [PART OF]  -> one line per graceful line: brackets a-b
#include <cstdio>
#include <vector>
#include <algorithm>
#include <cstdlib>
#include <string>
using namespace std; static vector<int> par, ord; static vector<bool> leaf; static int n, pos[64]; static long cnt; static unsigned us, ul;
static int nin, par1, partn; static vector<int> want;   // want[p]: leaves still to hang on dot p
static void out(vector<pair<int,int>>& B) { cnt++; for (int k = 1; k < nin; k++) { int p = pos[par[ord[k]]], q = pos[ord[k]]; printf("%d-%d ", min(p, q), max(p, q)); } for (auto& b : B) printf("%d-%d ", min(b.first, b.second), max(b.first, b.second)); puts(""); }
static void hang(vector<pair<int,int>>& B, int left) { if (!left) { out(B); return; } int d = n - 1; while (ul >> d & 1) d--;   // the longest missing length must come from one of the leaves left
  for (int k = 0; k < nin; k++) { int w = ord[k]; if (!want[w]) continue; for (int s : {pos[w] - d, pos[w] + d}) if (s > 0 && s < n && !(us >> s & 1)) { us |= 1u << s; ul |= 1u << d; want[w]--; B.push_back({pos[w], s}); hang(B, left - 1); B.pop_back(); want[w]++; us &= ~(1u << s); ul &= ~(1u << d); } } }
static void go(int i) { if (i == nin) { vector<pair<int,int>> B; hang(B, n - nin); return; }
  int x = ord[i], p = pos[par[x]]; for (int s = 1; s < n; s++) { if (i == 1 && partn && s % partn != par1) continue; int d = abs(s - p); if (us >> s & 1 || ul >> d & 1) continue; us |= 1u << s; ul |= 1u << d; pos[x] = s; go(i + 1); us &= ~(1u << s); ul &= ~(1u << d); } }
int main(int c, char** a) { vector<int> st; for (char ch : string(a[1])) if (ch == '(') { par.push_back(st.empty() ? -1 : st.back()); st.push_back(par.size() - 1); } else st.pop_back(); n = par.size(); leaf.assign(n, true); for (int i = 1; i < n; i++) leaf[par[i]] = false; 
  ord.push_back(0); for (int i = 1; i < n; i++) if (!leaf[i]) ord.push_back(i); nin = ord.size(); want.assign(n, 0); for (int i = 1; i < n; i++) if (leaf[i]) want[par[i]]++; if (c > 3) { par1 = atoi(a[2]); partn = atoi(a[3]); } us = 1; ul = 1; pos[0] = 0; go(1); fprintf(stderr, "%d dots, graceful lines with v on slot 0: %ld\n", n, cnt); }
