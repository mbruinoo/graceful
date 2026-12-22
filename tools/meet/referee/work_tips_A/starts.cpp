// starts : own exact search for start lines (referee A).  Input lines: "name | parent list of nodes 1.. (node 0 = v) | q | tips allowed (nodes)".
// Finds, over ALL graceful lines of the tree with v on 0 and a throat, for t = 0..3: is there one with q at depth t (bit 1), and one where moreover some allowed tip
// comes off alone and is not between q and the throat (bit 2)?  Walks along the tree from v, as tipstart.cpp does (referee A had read that file), but keeps every
// line, tests the tip by deletion, and allows leaves on v inside the start.  bylength.py repeats the exceptions at depth <= 1 by an unrelated enumeration.
#include <cstdio>
#include <vector>
#include <string>
#include <iostream>
#include <sstream>
#include <cstdlib>
using namespace std; typedef vector<int> V;
int n,q,lo; V par,side,sl,tips; bool S[64],L[64]; int got[4]; V ex[4]; long long cnt;
bool off(int y){ bool U[64]={0}; for(int u=1;u<n;u++) if(u!=y){ int a=sl[u]-(sl[u]>sl[y]),b=sl[par[u]]-(sl[par[u]]>sl[y]),d=abs(a-b); if(U[d]) return false; U[d]=true; } return true; }
void go(int u){
  if(u==n){ cnt++; int t=sl[q]<lo?lo-1-sl[q]:sl[q]-lo; if(t>3||got[t]==3) return; got[t]|=1;
    for(int y:tips){ bool b=sl[q]<lo? (sl[y]>sl[q]&&sl[y]<lo):(sl[y]>=lo&&sl[y]<sl[q]); if(!b&&off(y)){got[t]=3;ex[t]=sl;return;} } return; }
  int p=sl[par[u]]; int a=side[u]?lo:0,b=side[u]?n:lo;
  for(int x=b-1;x>=a;x--){ int d=abs(x-p); if(S[x]||L[d]) continue; S[x]=L[d]=1; sl[u]=x; go(u+1); S[x]=L[d]=0; } }
int main(){ string s; while(getline(cin,s)){ stringstream f(s); string w; vector<string> P; while(getline(f,w,'|')) P.push_back(w);
  auto nums=[](string z){V r; stringstream g(z); int x; while(g>>x) r.push_back(x); return r;};
  par=nums(P[1]); par.insert(par.begin(),-1); q=nums(P[2])[0]; tips=nums(P[3]); n=par.size(); side=V(n,0); for(int i=1;i<n;i++) side[i]=1-side[par[i]];
  lo=0; for(int i=0;i<n;i++) lo+=!side[i]; for(int i=0;i<64;i++) S[i]=L[i]=0; for(int t=0;t<4;t++) got[t]=0; cnt=0; sl=V(n,0); S[0]=1; go(1);
  printf("%s |",P[0].c_str()); for(int t=0;t<4;t++) printf(" %d",got[t]); printf(" | lines %lld",cnt); for(int t=0;t<4;t++) if(got[t]==3){ printf(" | t=%d:",t); for(int x:ex[t]) printf(" %d",x); break;} puts(""); fflush(stdout);} }
