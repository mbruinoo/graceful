// holes.cpp N [k [first F mask only]]: for every F (subset of 0..N, |F|=k, hub = the rest, nonempty) number of components of the jump graph, brackets 1..k.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef vector<signed char> P;
int N,k; vector<P> all; unordered_map<u64,int> id; int F; vector<int> uf; int f(int x){while(uf[x]!=x)x=uf[x]=uf[uf[x]];return x;}
u64 key(const P&a){u64 h=0;for(int d=1;d<=k;d++)h=h*(N+1)+a[d];return h;} P cur;
void rec(int d,const array<signed char,16>&cm){if(!d){id[key(cur)]=all.size();all.push_back(cur);return;}for(int x=0;x+d<=N;x++){int a=cm[x],b=cm[x+d];if(a==b)continue;auto c=cm;for(auto&v:c)if(v==b)v=a;cur[d]=x;rec(d-1,c);}}
int main(int c,char**v){N=atoi(v[1]);int only=c>2?atoi(v[2]):0;map<int,map<string,int>> H;map<int,vector<string>> ex;
 for(F=1;F<(1<<(N+1))-1;F++){k=__builtin_popcount(F);if(only&&k!=only)continue;int rv=0;for(int i=0;i<=N;i++)if(F>>i&1)rv|=1<<(N-i);if(rv<F)continue;all.clear();id.clear();cur.assign(k+1,0);array<signed char,16>cm;for(int i=0;i<16;i++)cm[i]=(F>>i&1)?i:15;rec(k,cm);int T=all.size();uf.resize(T);iota(uf.begin(),uf.end(),0);
  for(int i=0;i<T;i++){P a=all[i];for(int d=1;d<=k;d++){int o=a[d];for(int x=o+1;x+d<=N;x++){a[d]=x;auto it=id.find(key(a));if(it!=id.end())uf[f(i)]=f(it->second);}a[d]=o;}}
  int comp=0;for(int i=0;i<T;i++)comp+=f(i)==i;bool e0=!(F&1),e1=!(F>>N&1);string cl=string(e0&&e1?"both ends hub":e0||e1?"one end hub":"no end hub")+(comp==0?" none":comp==1?" conn":" SPLIT");H[k][cl]++;if(comp!=1&&ex[k].size()<4){string s;for(int i=0;i<=N;i++)s+=(F>>i&1)?'o':'H';ex[k].push_back(s+":"+to_string(comp)+"/"+to_string(T));}}
 for(auto&x:H){printf("N %d k %d:",N,x.first);for(auto&y:x.second)printf(" [%s %d]",y.first.c_str(),y.second);for(auto&s:ex[x.first])printf(" %s",s.c_str());puts("");}}
