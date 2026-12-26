// Certificates for check_tri.py: the same words as tri.cpp, one line for every pair that is not a corner and not a pair of Statement T.
// usage: emit TABDIR seed words n1 n2 kind K > file
#include "core.h"
#include <thread>
static string boundword(mt19937&g,int n){for(;;){string w;for(int i=g()%4;i>0;i--)w+=char('0'+g()%3);bool one=g()%2;int z=g()%2;int m=0;for(char c:w)m+=c-'0'+1;string e;for(int i=g()%4;i>0;i--)e+=char('0'+g()%3);for(char c:e)m+=c-'0'+1;while(m<n){w+=one?'1':(z?'2':'0');m+=w.back()-'0'+1;z^=1;}w+=e;if(w.find("000")==string::npos)return w;}}
int main(int c,char**v){loadtabs(v[1]);mt19937 g(atoi(v[2]));int W=atoi(v[3]),n1=atoi(v[4]),n2=atoi(v[5]),kd=atoi(v[6]),K=atoi(v[7]);while(W--){int n=n1+g()%(n2-n1+1);string w=kd==6?boundword(g,n):randword(g,n,kd);Fast F(w);Core C(F);Tree T(w);bool bd=F.F.boundish(0,F.F.L);printf("W %s\n",w.c_str());
 for(int p=0;p<F.A;p++)for(int q=0;q<F.B;q++){if(!F.t&&p==q)continue;int P=F.A-1-p,Q=F.B-1-q;if((min(p,q)==0&&max(p,q)<=4)||(min(P,Q)==0&&max(P,Q)<=4)||inT0(p,q)||inT0(P,Q))continue;if(bd&&excluded(T,p,q)){printf("X %d %d\n",p,q);continue;}
  Lay o;int fo=0;if(F.run(p,q,&o,&fo)){printf("L %d %d %d %d",p,q,fo,o.r);for(int t=1;t<o.r;t++)printf(" %d",o.cut[t]);for(int t=0;t<o.r;t++)printf(" %d %d %d",o.ord[t],o.e[t],o.f[t]);puts("");}
  else if(C.run(p,q,K,&fo)){auto&s=C.last;printf("C %d %d %d %d %d %d %d %d %d %d\n",p,q,fo,s.a,s.c,s.b,s.e1,s.e2,s.f1,s.f2);}else printf("M %d %d\n",p,q);}}}
