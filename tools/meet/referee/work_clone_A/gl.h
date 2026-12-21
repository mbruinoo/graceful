// Referee A (clone lemma): shared helpers, written from the bare definitions.
// A line = list of brackets (l<r) on slots 0..m-1. Graceful = lengths are 1..m-1 once each, brackets form a tree.
#pragma once
#include <bits/stdc++.h>
using namespace std;
typedef pair<int,int> pii; typedef vector<pii> Line;           // m = size()+1
inline int dots(const Line&L){return (int)L.size()+1;}
inline void norm(Line&L){for(auto&e:L)if(e.first>e.second)swap(e.first,e.second);sort(L.begin(),L.end(),[](const pii&a,const pii&b){return a.second-a.first!=b.second-b.first?a.second-a.first<b.second-b.first:a<b;});}
inline bool graceful(const Line&L){ // full test: lengths and tree
  int m=dots(L); vector<char> s(m,0); vector<int> p(m); iota(p.begin(),p.end(),0);
  function<int(int)> f=[&](int x){while(p[x]!=x)x=p[x]=p[p[x]];return x;};
  for(auto&e:L){int d=abs(e.first-e.second);if(d<1||d>=m||s[d]||min(e.first,e.second)<0||max(e.first,e.second)>=m)return false;s[d]=1;int a=f(e.first),b=f(e.second);if(a==b)return false;p[a]=b;}
  return true;}
inline vector<int> degs(const Line&L){vector<int> d(dots(L),0);for(auto&e:L){d[e.first]++;d[e.second]++;}return d;}
inline int parent(const Line&L,int y){for(auto&e:L){if(e.first==y)return e.second;if(e.second==y)return e.first;}return -1;}
inline bool over(const pii&e,int x){return min(e.first,e.second)<x&&x<max(e.first,e.second);}
inline int len(const pii&e){return abs(e.first-e.second);}
inline Line take(const Line&L,vector<int> D){ // remove leaves D, close up
  int m=dots(L);vector<int> up(m,0);int k=0;vector<char> in(m,0);for(int d:D)in[d]=1;for(int i=0;i<m;i++){if(in[i])k++;up[i]=i-k;}
  Line R;for(auto&e:L)if(!in[e.first]&&!in[e.second])R.push_back({up[e.first],up[e.second]});norm(R);return R;}
inline bool clean(const Line&L,const vector<int>&D){
  vector<int> l;for(int d:D)l.push_back(abs(d-parent(L,d)));
  for(auto&e:L){int c=0,r=0;for(size_t i=0;i<D.size();i++){c+=over(e,D[i]);r+=l[i]<len(e);}if(c!=r)return false;}return true;}
// clone: copies all at once. returns new line; pos[x]=new slot of old dot x; cp[i]=slot of copy of D[i]
inline Line clone(const Line&L,const vector<int>&D,vector<int>&pos,vector<int>&cp){
  int m=dots(L);vector<double> key(m);vector<pair<double,int>> all;for(int i=0;i<m;i++)all.push_back({i,i});
  for(size_t i=0;i<D.size();i++){int w=parent(L,D[i]);all.push_back({D[i]+(D[i]<w?-0.25:0.25),m+(int)i});}
  sort(all.begin(),all.end());pos.assign(m,0);cp.assign(D.size(),0);for(size_t s=0;s<all.size();s++){if(all[s].second<m)pos[all[s].second]=s;else cp[all[s].second-m]=s;}
  Line R;for(auto&e:L)R.push_back({pos[e.first],pos[e.second]});for(size_t i=0;i<D.size();i++)R.push_back({cp[i],pos[parent(L,D[i])]});norm(R);return R;}
inline string keyof(const Line&L){string s;for(auto&e:L){s+=(char)e.first;s+=(char)e.second;}return s;}
// class A, dot on slot 0 pinned: some leaf, or two leaves neither hanging on the other, come off leaving a graceful buildable line
struct Builder{unordered_map<string,char> M;
 bool ok(Line L){norm(L);if(L.size()<=1)return true;string k=keyof(L);auto it=M.find(k);if(it!=M.end())return it->second;
  auto d=degs(L);vector<int> lv;for(int i=1;i<(int)d.size();i++)if(d[i]==1)lv.push_back(i);bool r=false;
  for(int y:lv){Line R=take(L,{y});if(graceful(R)&&ok(R)){r=true;break;}}
  if(!r)for(size_t i=0;i<lv.size()&&!r;i++)for(size_t j=i+1;j<lv.size();j++){Line R=take(L,{lv[i],lv[j]});if(R.size()&&graceful(R)&&ok(R)){r=true;break;}}
  M[k]=r;return r;}};
