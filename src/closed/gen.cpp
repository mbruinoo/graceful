// gen.cpp : ./gen N [K M] : all trees on N nodes, "a-b a-b ..." per line (only every M-th line, offset K), from ../treegen.h
#include <cstdio>
#include <cstdlib>
#include "../treegen.h"
int main(int c,char**a){int n=atoi(a[1]);long k=c>2?atol(a[2]):0,m=c>3?atol(a[3]):1,i=0;TreeGen g(n);std::vector<int>p;
 while(g.next()){if(i++%m!=k)continue;g.parents(p);for(int v=1;v<n;v++)printf("%d-%d ",p[v],v);puts("");}}
