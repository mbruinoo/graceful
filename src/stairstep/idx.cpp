// idx.cpp lam L R [show]: inner model. Every tree on slots 0..lam-1 plus O (all outer slots), brackets 1..lam.
// Least number of single jumps to lower (A) the owner index i, (B) min(i, mirror i), (C) the number of blocks or reach the goal, (G) reach the goal.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef vector<signed char> P;
int l, L, R; vector<P> all; unordered_map<u64,int> id;
u64 key(const P&a){u64 h=0;for(int d=1;d<=l;d++)h=h*(l+L+R)+a[d]+L;return h;}
int sl(int x){return x<0||x>=l?l:x;}
P cur; void rec(int d,vector<int> cm){ if(!d){id[key(cur)]=all.size();all.push_back(cur);return;}
  for(int x=-L;x+d<=l-1+R;x++){int a=cm[sl(x)],b=cm[sl(x+d)];if(a==b)continue;vector<int>c=cm;for(int&v:c)if(v==b)v=a;cur[d]=x;rec(d-1,c);}}
struct T{int par[24],own[24],who[25];}; // own[slot]=length, who[length]=slot
void tree(const P&a,T&t){ vector<pair<int,int>> g[25];for(int d=1;d<=l;d++){int u=sl(a[d]),v=sl(a[d]+d);g[u].push_back({v,d});g[v].push_back({u,d});}
  vector<int> q{l};vector<char> s(l+1);s[l]=1;for(size_t h=0;h<q.size();h++)for(auto&e:g[q[h]])if(!s[e.first])s[e.first]=1,t.par[e.first]=q[h],t.own[e.first]=e.second,t.who[e.second]=e.first,q.push_back(e.first);}
bool below(T&t,int z,int u){while(z!=l){if(z==u)return 1;z=t.par[z];}return 0;}
int ind(T&t,bool mir){int z=mir?l-1:0,len=l,i=1;while(1){int e=t.who[len];if(below(t,z,e))return i;len=mir?l-1-e:e;i++;}}
int blocks(T&t){int c=0;for(int i=0;i<l;i++)c+=t.par[i]==l;return c;}
int main(int c,char**v){l=atoi(v[1]);L=atoi(v[2]);R=atoi(v[3]);int show=c>4?atoi(v[4]):99,cnt=0;cur.assign(l+1,0);vector<int>cm(l+1);iota(cm.begin(),cm.end(),0);rec(l,cm);int N=all.size();
  vector<int> I(N),J(N),B(N);for(int i=0;i<N;i++){T t;tree(all[i],t);I[i]=ind(t,0);J[i]=ind(t,1);B[i]=blocks(t);}
  vector<vector<int>> nb(N);for(int i=0;i<N;i++){P a=all[i];for(int d=1;d<=l;d++){int o=a[d];for(int x=-L;x+d<=l-1+R;x++)if(x!=o){a[d]=x;auto it=id.find(key(a));if(it!=id.end())nb[i].push_back(it->second);}a[d]=o;}}
  const char*nm="ABCG";printf("lam %d L %d R %d states %d\n",l,L,R,N);vector<int> seen(N,-1),dist(N),fr(N);int st=0;
  for(int w=0;w<4;w++){map<int,long>H;for(int i=0;i<N;i++){if(min(I[i],J[i])==1||(w==0&&I[i]==1))continue;
      auto ok=[&](int j){bool g=I[j]==1||J[j]==1;if(w==0)return I[j]<I[i];if(w==1)return min(I[j],J[j])<min(I[i],J[i]);if(w==2)return g||B[j]<B[i];return g;};
      vector<int> q{i};seen[i]=++st;dist[i]=0;fr[i]=-1;int r=-1,f=-1;for(size_t h=0;h<q.size()&&r<0;h++)for(int j:nb[q[h]])if(seen[j]!=st){seen[j]=st;dist[j]=dist[q[h]]+1;fr[j]=q[h];q.push_back(j);if(ok(j)){r=dist[j];f=j;break;}}
      H[r]++;if(w==1&&(r>=show||r<0)&&cnt++<12){printf("  i=%d j=%d jumps %d:",I[i],J[i],r);for(int d=l;d;d--)printf(" %d:%d~%d",d,all[i][d],all[i][d]+d);vector<int>p;for(int x=f;x>=0;x=fr[x])p.push_back(x);reverse(p.begin(),p.end());for(size_t k=1;k<p.size();k++)for(int d=1;d<=l;d++)if(all[p[k]][d]!=all[p[k-1]][d])printf(" | %d to %d~%d",d,all[p[k]][d],all[p[k]][d]+d);puts("");}}
    printf("  %c:",nm[w]);for(auto&x:H)printf(" %d:%ld",x.first,x.second);puts("");}}
