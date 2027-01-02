// deputy's own count: T = r - x - {s1 (a leaves), s2 (b leaves)}; L counts with leaves told apart, divided by a!b!
#include <bits/stdc++.h>
using namespace std;
int main(){ int a=6,b=8; for(int planted=0;planted<2;planted++){
 int inner=planted?5:4, N=inner+a+b+1, m=N-1; unsigned long long tot=0; vector<int>p(inner,0);
 // order: planted: u,r,x,s1,s2 ; else r,x,s1,s2 ; root gets 0
 vector<pair<int,int>>E; int root=0,s1,s2; if(planted){E={{0,1},{1,2},{2,3},{2,4}};s1=3;s2=4;}else{E={{0,1},{1,2},{1,3}};s1=2;s2=3;}
 function<void(int,int,long long)> rec=[&](int i,int used,long long lens){
  if(i<inner){ for(int v=1;v<N;v++){ if(used>>v&1)continue; p[i]=v; long long l=lens; bool ok=1;
      for(auto&e:E) if(e.second==i){int d=abs(p[e.first]-v); if(l>>d&1)ok=0; l|=1LL<<d;}
      if(ok) rec(i+1,used|1<<v,l);} return; }
  map<array<int,3>,unsigned long long> S,T; S[{(int)lens,0,0}]=1; int left=0;
  for(int v=0;v<N;v++){ if(used>>v&1)continue; T.clear();
    for(auto&kv:S){ int mask=kv.first[0],nz=kv.first[1],na=kv.first[2], nb=left-nz-na;
      int c[3]={p[root],p[s1],p[s2]}, have[3]={nz,na,nb}, cap[3]={1,a,b};
      for(int g=0;g<3;g++){ if(have[g]>=cap[g])continue; int d=abs(v-c[g]); if(mask>>d&1)continue;
        T[{mask|1<<d,nz+(g==0),na+(g==1)}]+=kv.second; } }
    S.swap(T); left++; }
  for(auto&kv:S) tot+=kv.second; };
 p[0]=0; rec(1,1,0);
 printf("%s L/(a!b!) = %llu\n",planted?"planted":"T",tot);
}}
