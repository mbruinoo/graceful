// Candidate L3: every tree T on N nodes and every node v of T has a graceful labelling with at most three levels and a gap
// that takes a new leaf on v, still at most three levels.  ./gap3 N [shards index [seconds per tree]]   |  ./gap3 N rand trees seed [seconds]
// Search: random label order with restarts; a tree is reported OPEN (not a counterexample) if time runs out;
// TREE="0 0 1 ..." (parents of nodes 1..) ./gap3 N one  : a single tree
// "FAILS" only after a complete pass of the search space.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <random>
#include <chrono>
#include <string>
#include "../treegen.h"
using namespace std; typedef long long ll; int N,LV=3; vector<int> par; int f[64],h[64],twin[64]; bool uL[64],uD[64]; vector<char> got; int ngot; ll nodes,lim; mt19937 rng; 
void test(){ int lo=99,hi=-99,at[64],inv[64]; for(int i=0;i<N;i++){ lo=min(lo,h[i]); hi=max(hi,h[i]); inv[f[i]]=i; } for(int i=1;i<N;i++) at[abs(f[i]-f[par[i]])]=i;
  for(int g=0;g<=N;g++){ int k=0; bool ok=true; for(int d=N-1;d;d--){ int e=at[d],a=min(f[e],f[par[e]]),b=max(f[e],f[par[e]]); bool cr=a<g&&b>=g; if(cr){ if(k!=N-1-d){ ok=false; break; } k++; } } if(!ok) continue; int d=N-k;
    if(g-d>=0){ int v=inv[g-d]; if(max(hi,h[v]+1)-lo<LV&&!got[v]) got[v]=1,ngot++; } if(g+d-1<N){ int v=inv[g+d-1]; if(hi-min(lo,h[v]-1)<LV&&!got[v]) got[v]=1,ngot++; } } }
bool rec(int i,int lo,int hi){ if(i==N){ test(); return ngot==N; } if(++nodes>lim) return true; int o[64]; for(int x=0;x<N;x++) o[x]=x; for(int x=N-1;x;x--) swap(o[x],o[rng()%(x+1)]);
  for(int q=0;q<N;q++){ int x=o[q]; if(uL[x]||(i&&twin[i]>=0&&x<f[twin[i]])) continue; int d=0,nl=0,nh=0; h[i]=0; if(i){ int y=x-f[par[i]]; d=abs(y); if(uD[d]) continue; h[i]=h[par[i]]+(y>0?1:-1); nl=min(lo,h[i]); nh=max(hi,h[i]); if(nh-nl>=LV) continue; uD[d]=1; }
    uL[x]=1; f[i]=x; bool r=rec(i+1,nl,nh); uL[x]=0; if(i) uD[d]=0; if(r) return true; } return false; }
void closeTwins(){ for(int r=0;r<N;r++) for(int i=1;i<N;i++) if(twin[i]>=0&&got[i]!=got[twin[i]]){ got[i]=got[twin[i]]=1; ngot++; } }
int main(int c,char**v){ N=atoi(v[1]); bool R=c>2&&!strcmp(v[2],"rand"); int sh=!R&&c>3?atoi(v[2]):1,ix=!R&&c>3?atoi(v[3]):0,cnt=R?atoi(v[3]):0; double sec=R?(c>5?atof(v[5]):5):(c>4?atof(v[4]):5); rng.seed(R?atoi(v[4]):1); if(getenv("LEVELS")) LV=atoi(getenv("LEVELS"));
  const char*one=getenv("TREE"); TreeGen g(N); int id=0,nt=0,open=0,bad=0; while(true){ if(one){ if(nt) break; par.assign(1,-1); const char*q=one; char*e; for(int i=1;i<N;i++) par.push_back(strtol(q,&e,10)),q=e; } else if(R){ if(nt==cnt) break; par.assign(N,-1); // uniform random labelled tree from a Pruefer word, rooted at 0
      vector<int> w(N-2),dg(N,1); for(int&x:w) x=rng()%N,dg[x]++; vector<vector<int>> A(N); vector<int> D=dg; for(int x:w) for(int l=0;l<N;l++) if(D[l]==1){ A[l].push_back(x); A[x].push_back(l); D[l]--; D[x]--; break; } int a=-1; for(int l=0;l<N;l++) if(D[l]==1){ if(a<0) a=l; else { A[a].push_back(l); A[l].push_back(a); } }
      vector<int> o{0},p{-1},pr(N,-1); for(size_t k=0;k<o.size();k++) for(int x:A[o[k]]) if(x!=pr[o[k]]) pr[x]=o[k],o.push_back(x),p.push_back(k); par=p; }
    else { if(!g.next()) break; if(id++%sh!=ix) continue; g.parents(par); }
    nt++; vector<int> dg(N,0); for(int i=1;i<N;i++) dg[i]++,dg[par[i]]++; for(int i=0;i<N;i++){ twin[i]=-1; if(i&&dg[i]==1) for(int j=i-1;j>0;j--) if(dg[j]==1&&par[j]==par[i]){ twin[i]=j; break; } }
    got.assign(N,0); ngot=0; auto t0=chrono::steady_clock::now(); bool done=false,full=false; lim=20000; while(!done){ nodes=0; memset(uL,0,sizeof uL); memset(uD,0,sizeof uD); bool r=rec(0,0,0); closeTwins(); if(ngot==N) done=true; else if(!r){ full=true; break; } lim=lim*5/4; if(chrono::duration<double>(chrono::steady_clock::now()-t0).count()>sec) break; }
    if(!done){ (full?bad:open)++; printf("   %s: tree",full?"FAILS":"OPEN"); for(int i=1;i<N;i++) printf(" %d",par[i]); printf("  nodes not reached:"); for(int i=0;i<N;i++) if(!got[i]) printf(" %d",i); puts(""); fflush(stdout); } }
  printf("N=%d%s, at most %d levels: trees %d, FAILS %d, OPEN %d\n",N,R?" random":"",LV,nt,bad,open); }
