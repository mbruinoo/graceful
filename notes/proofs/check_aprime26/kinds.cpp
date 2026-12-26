// Kinds C, Z, E (and every word that can fail to be free) at LO..HI nodes: search alone, no joins, no tables. kinds LO HI
#include "base.h"
int main(int c,char**v){ int lo=atoi(v[1]),hi=atoi(v[2]); long al=0,op=0,al2=0,op2=0; 
  #pragma omp parallel for schedule(dynamic) reduction(+:al,op,al2,op2)
  for(int n=lo;n<=hi;n++){ Search S; S.rng+=n; auto run=[&](string w,int p,int t,long&a,long&o){ Tree T(w); for(int q=t;q<T.sz[(T.L-1)&1];q++) if(allowed(w,p,q)){ a++; if(!S.find(w,p,q,2000,300)){ o++; printf("OPEN %s %d %d\n",w.c_str(),p,q);} } };
    if(n%2==0) for(int p=0;p<3;p++) run(string(n/2,'1'),p,mu(n)-1,al,op); else { for(int p=0;p<2;p++) run("0"+string(n/2,'1'),p,mu(n)-1,al,op); run(string((n-3)/2,'1')+"01",2,mu(n),al,op); }
    for(string a:{"","0","00"}) for(string b:{"","0","00"}){ int r=n-a.size()-b.size(); if(r%2==0) for(int p=0;p<2;p++) run(a+string(r/2,'1')+b,p,mu(n),al2,op2); } }
  printf("%d..%d nodes: kinds C, Z, E: allowed %ld, OPEN %ld; the nine shapes (-,0,00)1^j(-,0,00), p<=1: allowed %ld, OPEN %ld\n",lo,hi,al,op,al2,op2); }
