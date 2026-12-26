// smallA N : complete search, every word of class K with n<=N nodes, both ends on side 0, p<q. Impossible pairs by gap q-p and margin min(p, A-1-q)
#include "lab.h"
int main(int c,char**v){int N=atoi(v[1]);for(int n=6;n<=N;n++){Build B;map<pair<int,int>,array<int,3>> T;map<int,string> ex;function<void(string)> go=[&](string w){int k=sz(w);if(k>n||!K(w))return;if(k==n){if(w.size()%2==0)return;int A=cnt(w,0,0);
   for(int p=0;p<A;p++)for(int q=p+1;q<A;q++){V o=B.small(w,p,q);int m=min(p,A-1-q),g=min(q-p,3);auto&t=T[{g,m}];t[0]++;if(o.empty()){t[1]++;if(!excluded(w,p,q)){t[2]++;ex[g*100+m]=w+" ("+to_string(p)+","+to_string(q)+")";}}else if(!check(w,p,q,o)){puts("WRONG");exit(1);}}return;}
   for(char ch='0';ch<'3';ch++)go(w+ch);};go("");
  for(auto&t:T)printf("n %d gap %s%d margin %d: pairs %d impossible %d of them not excluded %d %s\n",n,t.first.first==3?">=":"",t.first.first,t.first.second,t.second[0],t.second[1],t.second[2],t.second[2]?ex[t.first.first*100+t.first.second].c_str():"");}}
