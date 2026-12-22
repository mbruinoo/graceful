// exact: all half-combs on n nodes, by total number of leaves on F nodes: share of (slot, depth) pairs (same-slot pairs left out) with no throat line
#include "lines.h"
int main(int c,char**v){int n=atoi(v[1]);vector<string>a;words(n,2,a);map<int,array<long,3>>st;
#pragma omp parallel for schedule(dynamic,1)
 for(size_t i=0;i<a.size();i++){auto&w=a[i];if(nn(w)!=n)continue;Lines L(w);bool same=w.size()%2;int cy=same?L.o:L.c,lv=n-w.size();long m=0,t=0;for(int s=0;s<L.o;s++)for(int e=0;e<cy;e++){if(same&&e==L.o-1-s)continue;t++;m+=!(L.T[s]>>e&1);}
#pragma omp critical
  {auto&x=st[lv];x[0]++;x[1]+=m;x[2]+=t;}}
 printf("n=%d leaves:words:missed/pairs ",n);for(auto&x:st)printf(" %d:%ld:%ld/%ld",x.first,x.second[0],x.second[1],x.second[2]);puts("");}
