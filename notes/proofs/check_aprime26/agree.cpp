// The joined tables against complete search: agree T28 LO HI
#include "tab.h"
int main(int c,char**v){ Tab T(28,28); FILE*in=fopen(v[1],"rb"); for(int n=1;n<=28;n++){ T.alloc(n); if(fread(T.F[n].data(),4,T.F[n].size(),in)!=T.F[n].size()) return 1; }
  for(int n=atoi(v[2]);n<=atoi(v[3]);n++){ long both=0,wrong=0,miss=0; every(T,n,[&](Word&w){ string s=w.str(); long b=0,x=0,m=0; for(int p=0;p<w.A();p++) for(int q=0;q<w.G();q++){ bool f=T.at(n,w.ip[w.L])[p]>>q&1; if((w.L&1)&&p==q){ x+=f&&w.L>1; continue; } Search S; S.full=true; bool t=S.find(s,p,q,1,0); b+=t&&f; x+=f&&!t; m+=t&&!f; }
      #pragma omp critical
      { both+=b; wrong+=x; miss+=m; } }); printf("%d nodes: pairs that exist and are in the table %ld, in the table but wrong %ld, missing from the table %ld\n",n,both,wrong,miss); fflush(stdout); } }
