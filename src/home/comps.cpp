// One pass over all pairs of lines of each (T,v): minimal spanning tree for the step distance, so all step sizes J at once.
// usage: comps n var     prints: least J joining all lines, by tree; for each J: share in home, number and sizes of the other components.
// DUMP=J file: every line outside home(J): tree, word, size of its component, distance to home.
#include "lib.h"
int main(int c,char**v){int n=atoi(v[1]);Dist D{n-1,atoi(v[2])};Fam F=fam(n);size_t g0=F.G.size();vector<vector<array<int,3>>>E(g0);long tot=0;for(auto&g:F.G)tot+=g.size();
 vector<int>od(g0);iota(od.begin(),od.end(),0);sort(od.begin(),od.end(),[&](int a,int b){return F.G[a].size()>F.G[b].size();});
 #pragma omp parallel for schedule(dynamic,1)
 for(size_t gg=0;gg<g0;gg++){int g=od[gg];auto&A=F.G[g];int m=A.size();vector<vector<int>>M(m);for(int i=0;i<m;i++)M[i]=D.ms(A[i]);vector<int>un(m-1),best(m,99),from(m,0);iota(un.begin(),un.end(),1);int x=0;
  while(!un.empty()){int bi=0,bd=100;for(size_t i=0;i<un.size();i++){int y=un[i];if(best[y]>1){int d=D.d(A[x],M[x],A[y],M[y]);if(d<best[y])best[y]=d,from[y]=x;}if(best[y]<bd)bd=best[y],bi=i;}int y=un[bi];E[g].push_back({bd,from[y],y});x=y;un[bi]=un.back();un.pop_back();}}
 map<int,int>need;map<int,string>ex;for(size_t g=0;g<g0;g++){int j=0;for(auto&e:E[g])j=max(j,e[0]);need[j]++;if(!ex.count(j)||F.G[g].size()<F.G[F.id[ex[j]]].size())ex[j]=F.nm[g];}
 printf("n=%d var=%d trees %zu lines %ld\n least J joining all lines:",n,D.var,g0,tot);for(auto&e:need)printf("  %d:%d",e.first,e.second);printf("\n worst: %s (%zu lines)\n",need.rbegin()->first?ex.rbegin()->second.c_str():"",F.G[F.id[ex.rbegin()->second]].size());
 int dj=getenv("DUMP")?atoi(getenv("DUMP")):-1;FILE*fo=dj>=0?fopen(v[3],"w"):0;
 for(int J=1;J<=8;J++){long in=0;map<int,long>sz;int one=0;double minsh=1;string ms;vector<string>out(g0);
  #pragma omp parallel for schedule(dynamic,1)
  for(size_t g=0;g<g0;g++){auto&A=F.G[g];int m=A.size();vector<int>p(m);iota(p.begin(),p.end(),0);function<int(int)>f=[&](int x){return p[x]==x?x:p[x]=f(p[x]);};for(auto&e:E[g])if(e[0]<=J)p[f(e[1])]=f(e[2]);map<int,int>S;for(int i=0;i<m;i++)S[f(i)]++;int b=-1;for(auto&e:S)if(b<0||e.second>S[b])b=e.first;
   if(J==dj){vector<int>H;vector<vector<int>>M(m);for(int i=0;i<m;i++){M[i]=D.ms(A[i]);if(f(i)==b)H.push_back(i);}for(int i=0;i<m;i++)if(f(i)!=b){int d=99;for(int h:H)d=min(d,D.d(A[i],M[i],A[h],M[h]));char s[200];sprintf(s,"%s %llu %d %d %zu %d\n",F.nm[g].c_str(),A[i],S[f(i)],m,H.size(),d);out[g]+=s;}}
   #pragma omp critical
   {in+=S[b];for(auto&e:S)if(e.first!=b)sz[e.second]++;if(S.size()==1)one++;double q=(double)S[b]/m;if(q<minsh)minsh=q,ms=F.nm[g];}}
  long k=0,big=0;for(auto&e:sz){k+=e.second;big=e.first;}printf(" J=%d home share %.5f, trees with one component %d, other components %ld (single %ld, pairs %ld, 3-9 ",J,(double)in/tot,one,k,sz[1],sz[2]);long t=0;for(auto&e:sz)if(e.first>2&&e.first<10)t+=e.second;printf("%ld, largest %ld), smallest share %.3f %s\n",t,big,minsh,ms.c_str());if(fo&&J==dj)for(auto&s:out)fputs(s.c_str(),fo);}
}
