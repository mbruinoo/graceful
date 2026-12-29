// short2.cpp: search for W = B u A (A not used in the proof when shorter than B): u on place t, far end of A at depth s.
// usage: short2 nB nA tries budget
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U; typedef unsigned u32;
#include "../solve.h"
static string rw(int n,mt19937&g){for(;;){string w;int c=0;while(c<n){char l='0'+g()%4;if(l=='0'&&w.size()>1&&w[w.size()-1]=='0'&&w[w.size()-2]=='0')continue;w+=l;c+=l-'0'+1;}if(c<=n+1)return w;}}
int main(int c,char**v){int nb=atoi(v[1]),na=atoi(v[2]),K=atoi(v[3]);U bud=atoll(v[4]);mt19937 g(5),rng(9);int yes=0,no=0,open_=0;
 while(yes+no+open_<K){string B=rw(nb,g),A=rw(na,g);string w=string(B.rbegin(),B.rend())+"0"+A;if(w.find("000")!=string::npos)continue;Tree t(w);if(t.n>62)continue;int u=t.sp[B.size()],x=t.sp.back();
  int tt=g()%5,s=g()%5,q=t.sz[t.side[x]]-1-s;if(t.side[u]==t.side[x]&&tt==q)continue;Demand d;d.add(u,tt);d.add(x,q);if(!t.allowed(d))continue;int z=solve(t,d,rng,bud);(z==1?yes:z==0?no:open_)++;}
 printf("arm %d, stretch %d: found %d, impossible %d, undecided %d\n",nb,na,yes,no,open_);}
