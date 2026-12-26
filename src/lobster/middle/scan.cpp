// random words of n1..n2 nodes: which pairs with both places at least 5 from both extremes are reached by layouts of r = 2, 3, .. rmax pieces
// usage: scan TABDIR seed words n1 n2 kind rmax [parity of the number of letters: 0 any 1 odd (same side) 2 even]
#include "lay.h"
int main(int c,char**v){loadtabs(v[1]);IND=getenv("IND")!=0;mt19937 g(atoi(v[2]));int W=atoi(v[3]),n1=atoi(v[4]),n2=atoi(v[5]),kd=atoi(v[6]),rm=atoi(v[7]),par=c>8?atoi(v[8]):0;long tot=0,exc=0,miss=0,by[8]={0};map<int,long> md;
 while(W){string w=randword(g,n1+g()%(n2-n1+1),kd);if(par&&(int)(w.size()&1)!=(par==1))continue;W--;Word X(w);Tree T(w);int s=(X.L-1)&1,A=X.A[X.L],B=X.c(s,0,X.L);bool bd=X.boundish(0,X.L);long m0=0;string ex;
  for(int p=5;p<A-5;p++)for(int q=5;q<B-5;q++){if(!s&&p==q)continue;tot++;if(bd&&excluded(T,p,q)){exc++;continue;}Reach R(X,p,q);bool ok=false;for(int r=2;r<=rm&&!ok;r++)if(R.run(r)){by[r]++;ok=true;if(r>=4&&getenv("SHOW"))printf("  (%d,%d) %s\n",p,q,show(X,R.g).c_str());}if(!ok){miss++;m0++;md[q-p]++;if(ex.empty())ex=to_string(p)+","+to_string(q);else if(ex.size()<60)ex+=" "+to_string(p)+","+to_string(q);}}
  if(m0)printf("%s A=%d B=%d missed %ld: %s\n",w.c_str(),A,B,m0,ex.c_str());fflush(stdout);}
 printf("kind %d pairs %ld excluded %ld by pieces",kd,tot,exc);for(int r=2;r<=rm;r++)printf(" r%d:%ld",r,by[r]);printf(" missed %ld; q-p:",miss);for(auto&k:md)printf(" %d:%ld",k.first,k.second);puts("");}
