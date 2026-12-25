// Random words, the tightest places q = mu(n)..mu(n)+3, labelled by search alone: a test of the statement that uses no cut. spot N LO HI SEED
#include "base.h"
#include <random>
int main(int c,char**v){ int N=atoi(v[1]),lo=atoi(v[2]),hi=atoi(v[3]); long al=0,op=0;
  #pragma omp parallel for schedule(dynamic,16) reduction(+:al,op)
  for(int i=0;i<N;i++){ std::mt19937 R(atoi(v[4])*1000003+i); int n=lo+R()%(hi-lo+1); double pr[]={0.05,0.2,0.4,0.6}; string w; int k=0; while(k<n){ bool z=(R()%1000)<pr[i%4]*1000||k==n-1; int L=w.size(); if(z&&L>1&&w[L-1]=='0'&&w[L-2]=='0'){ if(k==n-1){ w.clear(); k=0; continue; } z=false; } w+=z?'0':'1'; k+=z?1:2; }
    Search S; S.rng+=i; for(int p=0;p<2;p++){ int q=mu(n)+R()%4; if(!allowed(w,p,q)) continue; al++; if(!S.find(w,p,q,3000,300)){ op++; printf("OPEN %s %d %d\n",w.c_str(),p,q); } } }
  printf("%d..%d nodes: random demands %ld, OPEN %ld\n",lo,hi,al,op); }
