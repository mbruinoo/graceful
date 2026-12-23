// lines.cpp NAME t : every line of the marked branch with the root on place t and the marked node on place 0 (all, printed)
#include "core.h"
struct All:Solver{ using Solver::Solver; long long c=0; void rec2(){ int lo=0; while(lo<=n-2&&used[lo])lo++; if(lo>n-2){ c++; for(int s=0;s<=n-2;s++){} printf("A:");for(int p=0;p<T.sz[0];p++)printf(" %d",row[0][p]);printf("  B:");for(int p=0;p<T.sz[1];p++)printf(" %d",row[1][p]); printf("   sums:"); for(int v=1;v<n;v++) printf(" %d-%d:%d",T.par[v],v,pos[v]+pos[T.par[v]]); puts(""); return;}
    vector<Opt> A; opts(lo,A,1e9); for(auto o:A){ put(o.u,o.p); if(o.v>=0){ if(!can(o.v,o.q)){take(o.u);continue;} put(o.v,o.q);} rec2(); if(o.v>=0)take(o.v); take(o.u);} } };
int main(int argc,char**argv){ int u=-1; Tree T=Tree::parse(argv[1],&u); All S(T); S.put(u,0); S.put(0,atoi(argv[2])); printf("n=%d sides %d %d, root 0 side %d, u=%d side %d\n",T.n,T.sz[0],T.sz[1],T.side[0],u,T.side[u]); S.rec2(); printf("%lld lines\n",S.c); }
