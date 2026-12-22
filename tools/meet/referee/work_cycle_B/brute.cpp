// brute n: least longest cycle for every spider with its centre v on slot 0, from the list of all graceful lines on n slots
#include <bits/stdc++.h>
using namespace std;int N,uf[32];vector<pair<int,int>>E;map<vector<int>,int>B;
void leaf(){int d[32]={0};vector<int>A[32];for(auto&e:E){d[e.first]++;d[e.second]++;A[e.first].push_back(e.second);A[e.second].push_back(e.first);}for(int i=1;i<=N;i++)if(d[i]>2)return;
 int pi[32];vector<int>L;for(int y:A[0]){int a=0,x=y,l=1;while(1){pi[x]=abs(x-a);int nx=-1;for(int z:A[x])if(z!=a)nx=z;if(nx<0)break;a=x;x=nx;l++;}L.push_back(l);}sort(L.begin(),L.end());int m=0;for(int c=1;c<=N;c++){int x=c,l=0;do{x=pi[x];l++;}while(x!=c);m=max(m,l);}auto it=B.find(L);if(it==B.end())B[L]=m;else it->second=min(it->second,m);}
void rec(int d){if(!d){leaf();return;}int s[32];memcpy(s,uf,sizeof s);for(int u=0;u+d<=N;u++){int a=uf[u],b=uf[u+d];if(a==b)continue;for(int i=0;i<=N;i++)if(uf[i]==b)uf[i]=a;E.push_back({u,u+d});rec(d-1);E.pop_back();memcpy(uf,s,sizeof s);}}
int main(int c,char**v){N=atoi(v[1])-1;iota(uf,uf+32,0);rec(N);for(auto&b:B){for(int l:b.first)printf("%d ",l);printf(": %d\n",b.second);}}
