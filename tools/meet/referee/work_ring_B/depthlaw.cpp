// depth law (i),(ii), all graceful paths on K nodes; also the case m'<=t.   usage: depthlaw Kmax
#include "gen.h"
using namespace std;int main(int c,char**v){int K=atoi(v[1]);long c1=0,c2=0,c3=0,eq3=0,bad=0;string first0,firsts;
 #pragma omp parallel for schedule(dynamic) collapse(1) reduction(+:c1,c2,c3,eq3,bad)
 for(int z=0;z<K*K;z++){int m=z/K+1,s=z%K;if(m<2||s>=m)continue;Gen G;G.f=[&](const string&w){int lo=-1,hi=99;for(int i=1;i<m;i++)lo=max(lo,(int)min(w[i],w[i-1])),hi=min(hi,(int)max(w[i],w[i-1]));
   auto D=[&](int x,int p,int q){return x<p?p-1-x:x-q;}; // p first slot of block, q first after
   if(lo<hi){int p=lo+1;c1++;if(D(w[0],p,p)+D(w[m-1],p,p)!=(m+1)/2-1)bad++;}
   int t=w[0];int a=99,b=-1; // suffix min/max
   vector<int>L(m+1,99),H(m+1,-1);for(int i=m-1;i>=0;i--)L[i]=min(L[i+1],(int)w[i]),H[i]=max(H[i+1],(int)w[i]);
   int pl=-1,ph=99; // over first k-1 brackets: max of min, min of max
   for(int k=1;k<m;k++){if(k>1)pl=max(pl,(int)min(w[k-1],w[k-2])),ph=min(ph,(int)max(w[k-1],w[k-2]));int mp=m-k;if(H[k]-L[k]+1!=mp||abs(w[k]-w[k-1])!=mp||pl>=L[k]||ph<=H[k])continue;
     int d=D(w[k-1],L[k],H[k]+1);if(mp>t){c2++;if(d!=t)bad++;}else{c3++;if(d==t)eq3++;if(d==0&&t>0){
       #pragma omp critical
       if(first0.empty()||m<(int)first0.size())first0=w,firsts=to_string(mp);}}}
 };G.run(m,s);}
 printf("K<=%d: throat paths %ld (each from both ends), inner cores with m'>t %ld, violations %ld; inner cores with m'<=t %ld, depth equal there %ld; first with depth 0 from t>0: m'=%s :",K,c1,c2,bad,c3,eq3,firsts.c_str());for(char x:first0)printf(" %d",x);puts("");}
