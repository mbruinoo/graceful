// fam.cpp: words (letters 0,1,2, no 000) with some demand (first step on p, last on q) that parity excludes. usage: fam NMAX
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U;
#include "solve.h"
static void gen(int n,string&w,vector<string>&o){if(!n){o.push_back(w);return;}for(int l=0;l<3&&l<n;l++){int L=w.size();if(!l&&L>1&&w[L-1]=='0'&&w[L-2]=='0')continue;w+=char('0'+l);gen(n-1-l,w,o);w.pop_back();}}
int main(int c,char**v){int N=atoi(v[1]);for(int n=2;n<=N;n++){string e;vector<string> o;gen(n,e,o);int k=0;for(auto&w:o){Tree g(w);int L=w.size();if(L<2)continue;int A=g.sz[0],B=g.sz[(L-1)&1];int par=0;for(int p=0;p<A;p++)for(int q=0;q<B;q++){if((L&1)&&p==q)continue;Demand d;d.add(g.sp[0],p);d.add(g.sp[L-1],q);par+=g.reason(d)==1;}if(par){k++;if(n>=N-1)printf("%s ",w.c_str());}}printf("\nn=%d words=%zu parity-bound=%d\n",n,o.size(),k);}}
