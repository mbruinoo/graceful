// met.cpp: which places (p,q) of the first and last spine node some alpha-labelling takes (complete search).
// stdin: one lobster per line, letters joined by '|', a letter = leaf counts of its branches (0 = bare leaf), '-' = none.
// stdout: word n A B s, then A*B (or A, one spine node) characters: 1 met, 0 impossible by complete search, x excluded by counting (parity, forced places, same place), ? budget used up.
#include <bits/stdc++.h>
#include <thread>
#include <atomic>
using namespace std; typedef unsigned long long U; typedef unsigned u32;
#include "../solve.h"
int main(int c,char**v){U budget=c>1?atoll(v[1]):20000000;vector<string> W;string s;while(cin>>s)W.push_back(s);vector<string> out(W.size());atomic<int> nx(0);
 auto work=[&](int th){mt19937 rng(th+7);for(;;){int id=nx++;if(id>=(int)W.size())return;const string&w=W[id];Tree t("");int prev=-1;
  stringstream ss(w);string L;while(getline(ss,L,'|')){int sp=t.nw(prev);t.sp.push_back(sp);prev=sp;if(L=="-")continue;sort(L.begin(),L.end());int last=-1;char lc=0;
    for(char ch:L){int m=t.nw(sp);if(ch==lc)t.twin[m]=last;last=m;lc=ch;int pl=-1;for(int k=0;k<ch-'0';k++){int x=t.nw(m);if(pl>=0)t.twin[x]=pl;pl=x;}}}
  t.fin();int f=t.sp[0],e=t.sp.back();bool one=f==e;int sf=t.side[f],se=t.side[e];int A=t.sz[sf],B=one?1:t.sz[se];vector<char> r(A*B,0);
  for(int p=0;p<A;p++)for(int q=0;q<B;q++){if(r[p*B+q])continue;Demand d;d.add(f,p);if(!one)d.add(e,q);int z=0;
    bool al=!(!one&&sf==se&&p==q)&&(t.n<4||t.allowed(d));if(al)z=solve(t,d,rng,budget);char ch=!al?'x':z==1?'1':z==0?'0':'?';r[p*B+q]=ch;
    int p2=A-1-p,q2=one?0:B-1-q;r[p2*B+q2]=ch;}
  char b[100];snprintf(b,100," %d %d %d %d ",t.n,A,B,one?1:0);out[id]=w+b+string(r.begin(),r.end());}};
 vector<thread> h;for(int k=0;k<4;k++)h.emplace_back(work,k);for(auto&x:h)x.join();for(auto&x:out)puts(x.c_str());}
