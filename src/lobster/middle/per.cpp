// words with a random start and a long periodic tail (or the other way round): every pair with both places at least K from the extremes, by the three tools
#include "core.h"
int main(int c,char**v){loadtabs(v[1]);string per=v[2];int n0=atoi(v[3]),m=atoi(v[4]),N=atoi(v[5]),K=atoi(v[6]);mt19937 g(c>7?atoi(v[7]):1);long asked=0,par=0,miss=0;map<string,long> H;
 for(int t=0;t<N;t++){string w=randword(g,n0+g()%6,t%6);for(int i=0;i<m;i++)w+=per[i%per.size()];if(w.find("000")!=string::npos){t--;continue;}Fast Q(w);Core C(Q);if(Q.t!=1)w+="1",Q.t=-1;if(Q.t==-1){Fast Q2(w);}
  Fast Z(w);Core D(Z);for(int p=K;p<Z.A-K;p++)for(int q=K;q<Z.B-K;q++){if(Z.t==0&&p==q)continue;asked++;Lay o;int fo;int r=Z.run(p,q,&o,&fo);if(r){H[string(r==2?"cut":"four")+to_string(fo)]++;continue;}
   if(D.run(p,q,14,&fo)){H["core"]++;continue;}if(excluded(Tree(w),p,q)){par++;continue;}miss++;if(miss<12)printf("miss %s A%d B%d p%d q%d\n",w.c_str(),Z.A,Z.B,p,q);}}
 printf("%s: asked %ld parity %ld missed %ld |",per.c_str(),asked,par,miss);for(auto&h:H)printf(" %s %ld",h.first.c_str(),h.second);puts("");}
