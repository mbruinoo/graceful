// again.cpp: lines "O|I n word p q" on stdin, searched again with a budget; prints what is still not found. usage: again budget
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U;
#include "solve.h"
int main(int c,char**v){U b=atoll(v[1]);string k,w;int n,p,q;long y=0,im=0,par=0,op=0;mt19937 r(11);while(cin>>k>>n>>w>>p>>q){Tree g(w);Demand d;d.add(g.sp[0],p);d.add(g.sp.back(),q);if(!g.allowed(d)){par++;continue;}int z=solve(g,d,r,b);if(z==1)y++;else{(z?op:im)++;int A=g.sz[0],B=g.sz[(w.size()-1)&1];bool cor=(p<4&&q<4)||(A-1-p<4&&B-1-q<4);printf("%s %d %s %d %d%s\n",z?"open":"impossible",n,w.c_str(),p,q,cor?" corner":"");}}printf("found %ld, impossible %ld, excluded by the rule %ld, open %ld\n",y,im,par,op);}
