// recipe.cpp lam L R e rule [show]: as slide_e, but only some brackets may jump at each state. Unlimited jumps; counts states that cannot win.
// rule bits: 1 bracket 1; 2 brackets on the way from slot e-1 to the hub; 4 brackets on the way from any low slot; 8 brackets d<=e; 16 top brackets (uplinks) of blocks; 32 uplink of lowslot block only
// 64: brackets on the way from the owner of 1 to the hub ; 128: all brackets < lam
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef vector<signed char> P;
int l,L,R,E,rule; vector<P> all; unordered_map<u64,int> id;
u64 key(const P&a){u64 h=0;for(int d=1;d<l;d++)h=h*(l+L+R)+a[d]+L;return h;}
int sl(int x){return x<0||x>=l?l:x;} P cur;
void rec(int d,const vector<int>&cm){if(!d){id[key(cur)]=all.size();all.push_back(cur);return;}
  for(int x=-L;x+d<=l-1+R;x++){int a=cm[sl(x)],b=cm[sl(x+d)];if(a==b)continue;vector<int>c=cm;for(int&v:c)if(v==b)v=a;cur[d]=x;rec(d-1,c);}}
struct T{int par[24],own[24],who[25];};
void tree(const P&a,T&t){ static vector<pair<int,int>> g[25];for(int i=0;i<=l;i++)g[i].clear();for(int d=1;d<=l;d++){int u=sl(a[d]),v=sl(a[d]+d);g[u].push_back({v,d});g[v].push_back({u,d});}
  int q[25],n=0;bool s[25]={};q[n++]=l;s[l]=1;for(int h=0;h<n;h++)for(auto&e:g[q[h]])if(!s[e.first])s[e.first]=1,t.par[e.first]=q[h],t.own[e.first]=e.second,t.who[e.second]=e.first,q[n++]=e.first;}
int main(int c,char**v){l=atoi(v[1]);L=atoi(v[2]);R=atoi(v[3]);E=atoi(v[4]);rule=atoi(v[5]);int show=c>6?atoi(v[6]):0,cnt=0;cur.assign(l+1,0);cur[l]=E;vector<int>cm(l+1);iota(cm.begin(),cm.end(),0);cm[E]=l;rec(l-1,cm);int N=all.size();
  vector<vector<int>> rb(N);vector<int> D(N,-1),q;
  for(int i=0;i<N;i++){T t;tree(all[i],t);auto top=[&](int z){while(t.par[z]!=l)z=t.par[z];return z;};bool g=0;for(int z=0;z<E;z++)g|=top(z)==E;if(g){D[i]=0;q.push_back(i);continue;}
    int al=0;auto way=[&](int z){while(z!=l&&z!=E){al|=1<<t.own[z];z=t.par[z];}};if(rule&1)al|=2;if(rule&2)way(E-1);if(rule&4)for(int z=0;z<E;z++)way(z);if(rule&8)for(int d=1;d<=E;d++)al|=1<<d;if(rule&16)for(int z=0;z<l;z++)if(t.par[z]==l)al|=1<<t.own[z];if(rule&32)al|=1<<t.own[top(E-1)];if(rule&64)way(t.who[1]);if(rule&128)al=~0;
    P a=all[i];for(int d=1;d<l;d++)if(al>>d&1){int o=a[d];for(int x=-L;x+d<=l-1+R;x++)if(x!=o){a[d]=x;auto it=id.find(key(a));if(it!=id.end())rb[it->second].push_back(i);}a[d]=o;}}
  for(size_t h=0;h<q.size();h++)for(int j:rb[q[h]])if(D[j]<0)D[j]=D[q[h]]+1,q.push_back(j);
  map<int,long>H;for(int i=0;i<N;i++){H[D[i]]++;if(D[i]<0&&cnt++<show){printf("  stuck:");for(int d=l;d;d--)printf(" %d:%d~%d",d,all[i][d],all[i][d]+d);puts("");}}
  printf("lam %d L %d R %d e %d rule %d:",l,L,R,E,rule);for(auto&x:H)printf(" %d:%ld",x.first,x.second);puts("");}
