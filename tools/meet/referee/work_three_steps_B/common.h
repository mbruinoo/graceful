// Reader B's definitions, as in sections 2 and 4 of notes/proofs/cubic_three_steps_one_file_B.md.
#include <bits/stdc++.h>
using namespace std;
static const char *LET = "eabcdfghij";               // the ten letters
static const vector<int> KIDS[10] = {{},{},{0},{0,0},{1},{2},{0,1},{0,2},{1,1},{1,2}};   // leaves on each child of v
static int lid(char c){ const char*p=strchr(LET,c); return (p&&c)?int(p-LET):-1; }
static int nodesOf(int l){ if(l==0) return 1; int n=2; for(int k:KIDS[l]) n+=1+k; return n; }
// append the stretch for one letter: returns the spine node
static int addLetter(int l, vector<pair<int,int>>&E, int &nn){
  int u=nn++; if(l==0) return u; int v=nn++; E.push_back({u,v});
  for(int k:KIDS[l]){ int w=nn++; E.push_back({v,w}); for(int t=0;t<k;t++){ int x=nn++; E.push_back({w,x}); } }
  return u;
}
