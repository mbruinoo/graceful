// Referee A, cut statement: own code, written from MIDDLE.md sections 1-2 and README 43.1 before opening the writer's.
#pragma once
#include <bits/stdc++.h>
using namespace std; typedef vector<int> V; typedef long long ll;
struct G{int n=0;V side;vector<V> adj;vector<pair<int,int>> E;V first,last;int c[2]={0,0};
 int node(int s){side.push_back(s);adj.push_back({});c[s]++;return n++;}
 void edge(int a,int b){adj[a].push_back(b);adj[b].push_back(a);E.push_back({a,b});}
 void add(const string&w,int s){int pr=-1;for(size_t i=0;i<w.size();i++,s^=1){int v=node(s);if(pr>=0)edge(pr,v);else first.push_back(v);pr=v;
  if(w[i]>='1'){int m=node(s^1);edge(v,m);if(w[i]=='2')edge(m,node(s));}}last.push_back(pr);}};
inline int sz(const string&w){int k=0;for(char c:w)k+=c-'0'+1;return k;}
inline int cnt(const string&w,int s,int t){int k=0;for(char c:w){if(s==t)k+=c=='2'?2:1;else k+=c=='0'?0:1;s^=1;}return k;}
inline bool K(const string&w){return w.find("000")==string::npos;}
inline string rv(string w){reverse(w.begin(),w.end());return w;}
// complete search (unless limit hit): places fill both sides, edge sums exactly the set S
struct Dir{const G&g;V pl;vector<V> at;V used,want;int nS;ll lim;bool cut=false;mt19937*rg;
 Dir(const G&g,const V&S,ll lim,mt19937*rg=0):g(g),pl(g.n,-1),at(2),used(2*g.n+2,0),want(2*g.n+2,0),nS(S.size()),lim(lim),rg(rg){at[0].assign(g.c[0],-1);at[1].assign(g.c[1],-1);for(int s:S)want[s]=1;}
 bool put(int v,int p){if(p<0)return false;if(pl[v]==p)return true;int s=g.side[v];if(pl[v]>=0||p<0||p>=g.c[s]||at[s][p]>=0)return false;
  pl[v]=p;at[s][p]=v;size_t k=0;for(;k<g.adj[v].size();k++){int u=g.adj[v][k];if(pl[u]<0)continue;int t=pl[u]+p;if(!want[t]||used[t])break;used[t]=1;}
  if(k==g.adj[v].size())return true;while(k--){int u=g.adj[v][k];if(pl[u]>=0)used[pl[u]+p]=0;}pl[v]=-1;at[s][p]=-1;return false;}
 void del(int v){int p=pl[v];for(int u:g.adj[v])if(pl[u]>=0)used[pl[u]+p]=0;at[g.side[v]][p]=-1;pl[v]=-1;}
 void cand(int s,vector<array<int,4>>&o){for(int i=max(0,s-g.c[1]+1);i<=min(s,g.c[0]-1);i++){int a=at[0][i],b=at[1][s-i];if(a>=0&&b>=0)continue;
   if(a>=0){for(int u:g.adj[a])if(pl[u]<0)o.push_back({u,s-i,-1,0});}else if(b>=0){for(int u:g.adj[b])if(pl[u]<0)o.push_back({u,i,-1,0});}
   else for(auto&e:g.E){int x=e.first,y=e.second;if(g.side[x])swap(x,y);if(pl[x]<0&&pl[y]<0)o.push_back({x,i,y,s-i});}}}
 bool go(){if(--lim<0){cut=true;return false;}int lo=-1,hi=-1;for(int s=0;s<(int)want.size();s++)if(want[s]&&!used[s]){if(lo<0)lo=s;hi=s;}
  if(lo<0){for(int v=0;v<g.n;v++)if(pl[v]<0){for(int p=0;p<g.c[g.side[v]];p++)if(put(v,p)){if(go())return true;del(v);}return false;}return true;}
  vector<array<int,4>> A,B;cand(lo,A);if(hi!=lo){cand(hi,B);if(B.size()<A.size())A.swap(B);}if(rg)shuffle(A.begin(),A.end(),*rg);
  for(auto&m:A){if(!put(m[0],m[1]))continue;if(m[2]<0||put(m[2],m[3])){if(go())return true;if(m[2]>=0)del(m[2]);}del(m[0]);if(cut)return false;}return false;}};
inline V rng(int a,int b){V v;for(;a<b;a++)v.push_back(a);return v;}
// from the definition: returns true iff pl is an alpha-labelling of w with spine ends on p,q
inline bool check(const string&w,int p,int q,const V&pl){G g;g.add(w,0);if((int)pl.size()!=g.n)return false;set<int> lab,len;int n=g.n;
 for(int v=0;v<n;v++){if(pl[v]<0||pl[v]>=g.c[g.side[v]])return false;lab.insert(g.side[v]?n-1-pl[v]:pl[v]);}
 for(auto&e:g.E){auto L=[&](int v){return g.side[v]?n-1-pl[v]:pl[v];};len.insert(abs(L(e.first)-L(e.second)));}
 return (int)lab.size()==n&&(int)len.size()==n-1&&*len.begin()==1&&*len.rbegin()==n-1&&pl[g.first[0]]==p&&pl[g.last[0]]==q;}
inline bool stretch(const string&m){bool one=true,alt=true;for(size_t i=0;i<m.size();i++){if(m[i]!='1')one=false;if(m[i]=='1'||(i&&m[i]==m[i-1]))alt=false;}return one||alt;}
inline bool ptype(const string&w){return w.size()<=6||stretch(w.substr(3,w.size()-6));}
inline bool lowT(int p,int q,bool same){int a=min(p,q),b=max(p,q);return a>=0&&a<=4&&(a||b>=5)&&!(same&&p==q);}
// count mod 2 with forcing (lobster_anyletters section 2)
inline bool excluded(const string&w,int p,int q){G g;g.add(w,0);V k(g.n,-1);auto f=[&](int v,int P){k[v]=P;int s=g.side[v];if(g.adj[v].size()!=1)return;
  for(int top=0;top<2;top++){if(P!=(top?g.c[s]-1:0))continue;int u=g.adj[v][0];k[u]=top?g.c[s^1]-1:0;if(g.adj[u].size()==2){int x=g.adj[u][0]==v?g.adj[u][1]:g.adj[u][0];k[x]=top?g.c[s]-2:1;}}};
 f(g.first[0],p);f(g.last[0],q);ll tot=0;for(int s=0;s<2;s++){bool two=true,odd=true;ll a=0,b=0;for(int v=0;v<g.n;v++)if(g.side[v]==s){if(g.adj[v].size()==2){if(k[v]<0)two=false;a+=k[v];}else{if(k[v]<0)odd=false;b+=k[v];}}
  if(two)tot+=a;else if(odd)tot+=(ll)g.c[s]*(g.c[s]-1)/2-b;else return false;}
 return ((tot-(ll)(g.c[0]-1)*(g.c[1]-1))&1)!=0;}
struct Build{mt19937 rg{1};map<string,V> memo;ll fails=0;
 V direct(const G&g,const V&S,vector<pair<int,int>> fx,ll lim,bool rnd=false){Dir D(g,S,lim,rnd?&rg:0);for(auto&f:fx)if(!D.put(f.first,f.second))return {};return D.go()?D.pl:V();}
 V small(const string&w,int p,int q){string key=w+","+to_string(p)+","+to_string(q);auto it=memo.find(key);if(it!=memo.end())return it->second;G g;g.add(w,0);return memo[key]=direct(g,rng(0,g.n-1),{{g.first[0],p},{g.last[0],q}},3000000);}
 V block(const string&x,const string&y,int sy,int p,int q,int a,int b){string key=x+"|"+y+","+to_string(sy)+","+to_string(p)+","+to_string(q)+","+to_string(a)+","+to_string(b);auto it=memo.find(key);if(it!=memo.end())return it->second;
  G g;g.add(x,0);g.add(y,sy);int lx=g.last[0],fy=g.first[1];return memo[key]=direct(g,rng(0,g.n-2),{{g.first[0],p},{g.last[1],q},{lx,g.c[g.side[lx]]-1-a},{fy,g.c[g.side[fy]]-1-b}},20000);}
 // turns: 1 backwards, 2 inside out
 V turnback(const string&w,V r){V o;int k=0;string b=rv(w);V sb;for(char c:b){sb.push_back(k);k+=c-'0'+1;}for(size_t i=0;i<w.size();i++){int s=sb[w.size()-1-i];for(int j=0;j<=w[i]-'0';j++)o.push_back(r[s+j]);}return o;}
 V inside(const string&w,V r){G g;g.add(w,0);for(int v=0;v<g.n;v++)r[v]=g.c[g.side[v]]-1-r[v];return r;}
 bool okT(const string&w,int p,int q){int L=(w.size()-1)&1;int A=cnt(w,0,0),C=cnt(w,0,L);if(p<0||q<0||p>=A||q>=C)return false;if(!lowT(p,q,!L)&&!lowT(A-1-p,C-1-q,!L))return false;return !excluded(w,p,q);}
 V solve(const string&w,int p,int q){int n=sz(w);if(n<=16)return small(w,p,q);int L=(w.size()-1)&1,A=cnt(w,0,0),C=cnt(w,0,L);
  if(n<=30)for(int r=0;r<(n<=25?40:4);r++){G g;g.add(w,0);V o=direct(g,rng(0,n-1),{{g.first[0],p},{g.last[0],q}},n<=25?20000:5000,true);if(o.size())return o;}
  for(int t=0;t<4;t++){string W=t&1?rv(w):w;int P=t&1?q:p,Q=t&1?p:q;int a=t&1?C:A,c=t&1?A:C;if(t&2)P=a-1-P,Q=c-1-Q;if(!lowT(P,Q,!L)||P>4)continue;V o=tools(W,P,Q);if(o.empty())continue;if(t&2)o=inside(W,o);if(t&1)o=turnback(w,o);return o;}
  if(n<=37)for(int r=0;r<200;r++){G g;g.add(w,0);V o=direct(g,rng(0,n-1),{{g.first[0],p},{g.last[0],q}},100000,true);if(o.size())return o;}
  fails++;return {};}
 V join(const string&x,const V&lx,const string&y,const V&ly){int off[2]={cnt(x,0,0),cnt(x,0,1)};G g;g.add(y,x.size()&1);V o=lx;for(int v=0;v<g.n;v++)o.push_back(ly[v]+off[g.side[v]]);return o;}
 V tools(const string&w,int p,int q){int n=sz(w),L=(w.size()-1)&1;
  for(size_t i=1;i<w.size();i++){string x=w.substr(0,i),y=w.substr(i);if(sz(x)>16||sz(y)<19)break;int sx=(i-1)&1,z=cnt(x,0,sx),gg=cnt(x,0,L);if(p>=cnt(x,0,0)||q<gg)continue;
   for(int d=0;d<=5&&d<z;d++){if(!okT(y,d,q-gg))continue;V a=small(x,p,z-1-d);if(a.empty())continue;V b=solve(y,d,q-gg);if(b.size())return join(x,a,y,b);}}
  for(int k=4;k<=min(19,n-19);k++)for(size_t i=1;i<w.size();i++){string x=w.substr(0,i);int kx=sz(x);if(kx>=k)break;size_t j=1;while(j<w.size()&&sz(w.substr(w.size()-j))<k-kx)j++;string y=w.substr(w.size()-j);if(sz(y)!=k-kx||i+j>=w.size())continue;
   string M=w.substr(i,w.size()-i-j);int sy=(w.size()-j)&1;int u[2];for(int s=0;s<2;s++)u[s]=cnt(x,0,s)+cnt(y,sy,s);if(p>=u[0]||q>=u[L])continue;
   for(int a=0;a<7;a++)for(int b=0;b<7;b++)for(int t=0;t<2;t++){int P=t?a:a-1,Q=t?b-1:b;if(P<0||Q<0||!okT(M,P,Q))continue;V B=block(x,y,sy,p,q,a,b);if(B.empty())continue;V m=solve(M,P,Q);if(m.empty())continue;
    V o(B.begin(),B.begin()+kx);G g;g.add(M,i&1);for(int v=0;v<g.n;v++)o.push_back(m[v]+u[g.side[v]]);o.insert(o.end(),B.begin()+kx,B.end());return o;}}
  return {};}};
