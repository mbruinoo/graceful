// rulep.cpp k... : survey lines on stdin; for each rule P(k): number of requests the rule allows that have no line.
// LIST=1 prints them for the last k.  All u (leaf or not), root r with at most 2 edges.
#include "prop.h"
int main(int argc,char**argv){ vector<int> K; for(int i=1;i<argc;i++) K.push_back(atoi(argv[i])); bool list=getenv("LIST")!=0;
  char nm[8192]; int d,f; unsigned long long b,s; vector<long long> bad(K.size(),0); long long tru=0,bt=0,n=0;
  while(scanf("%8191s %d %d %llx %llx",nm,&d,&f,&b,&s)==5){ if(d>2) continue; int u=-1; Tree T=Tree::parse(nm,&u); n=T.n; Prop S(T); vector<int> pin(T.n,-1); tru+=__builtin_popcountll(s); bt+=__builtin_popcountll(b&~s);
    for(int t=0;t<f;t++) if((b&~s)>>t&1){ pin.assign(T.n,-1); pin[u]=0; pin[0]=t; for(size_t i=0;i<K.size();i++){ if(S.allow(pin,K[i])){ bad[i]++; if(list&&i+1==K.size()) printf("X %s %d %d\n",nm,f,t);} else { for(size_t j=i+1;j<K.size();j++); break; } } } }
  printf("n=%lld true %lld balance-only-false %lld",n,tru,bt); for(size_t i=0;i<K.size();i++) printf(" P(%d)=%lld",K[i],bad[i]); puts(""); }
