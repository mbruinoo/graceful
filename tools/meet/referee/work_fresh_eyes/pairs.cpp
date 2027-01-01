// Referee A: pairs of edges of different lengths that no graceful tree on m nodes holds together.
// pairs m [show]   -- lists all graceful labelled trees; prints the exceptions and compares with Lemma 1.
#include <bits/stdc++.h>
using namespace std;
int m,L; int par[32]; vector<int>E; bitset<400> co[400]; long long cnt;
int id(int a,int b){return a*m+b;}
int f(int x){while(par[x]!=x)x=par[x];return x;}
void rec(int l){
  if(l==0){cnt++;bitset<400>s;for(int e:E)s.set(e);for(int e:E)co[e]|=s;return;}
  for(int a=0;a+l<m;a++){int x=f(a),y=f(a+l);if(x!=y){par[x]=y;E.push_back(id(a,a+l));rec(l-1);E.pop_back();par[x]=x;}}
}
int main(int c,char**v){
  m=atoi(v[1]);L=m-1;for(int i=0;i<m;i++)par[i]=i;rec(L);
  set<pair<int,int>>found,claimed;
  auto key=[&](int a,int b,int cc,int d){int x=id(a,b),y=id(cc,d);return make_pair(min(x,y),max(x,y));};
  for(int a=0;a<m;a++)for(int b=a+1;b<m;b++)for(int cc=0;cc<m;cc++)for(int d=cc+1;d<m;d++)
    if(b-a>d-cc && !co[id(a,b)][id(cc,d)]) found.insert(key(a,b,cc,d));
  auto add=[&](int a,int b,int cc,int d){if(a<b&&cc<d&&b-a!=d-cc)claimed.insert(key(a,b,cc,d));};
  for(int e=1;e<L;e++)add(0,e,e,L);
  if(L>=3){add(0,1,1,L-1);add(1,L-1,L-1,L);}
  printf("m=%d trees=%lld exceptions=%zu claimed=%zu %s\n",m,cnt,found.size(),claimed.size(),found==claimed?"SAME":"DIFFER");
  if(c>2)for(auto&p:found)printf("  {%d,%d} {%d,%d}\n",p.first/m,p.first%m,p.second/m,p.second%m);
}
