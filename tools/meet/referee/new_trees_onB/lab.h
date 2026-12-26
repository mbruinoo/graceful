// Referee's own tools: words -> trees, complete search for alpha-labellings, all pairs (place of first spine node,
// place of last) reachable by cutting a word in two again and again (Kotzig's rule), with the labelling itself.
#pragma once
#include <cstdio>
#include <cstdlib>
#include <string>
#include <vector>
#include <bitset>
#include <unordered_map>
#include <map>
#include <functional>
#include <algorithm>
#include <random>
using namespace std; typedef long long ll; typedef bitset<96> BS;
static mt19937_64 rng(12345);
static int rnd(int a,int b){return a+(int)(rng()%(unsigned long long)(b-a+1));}
struct Tree{int n=0;vector<int> side;vector<vector<int>> ad;vector<int> sp;int sz[2]={0,0};
 int add(int s){side.push_back(s);ad.emplace_back();sz[s]++;return n++;}
 void edge(int u,int v){ad[u].push_back(v);ad[v].push_back(u);}};
static Tree wtree(const string&w){Tree t;for(size_t i=0;i<w.size();i++){int s=i&1;int u=t.add(s);if(i)t.edge(t.sp.back(),u);t.sp.push_back(u);
 if(w[i]=='1'){int l=t.add(s^1);t.edge(u,l);}if(w[i]=='2'){int m=t.add(s^1);t.edge(u,m);int e=t.add(s);t.edge(m,e);}}return t;}
// complete search: places 0.. on both sides, sums 0..n-2 once each, taken in increasing order. cb returns true to stop.
struct Search{const Tree&t;vector<int> pl;vector<int> at[2];vector<char> used;ll nodes=0,limit=-1;int last=-1;/*largest sum wanted*/bool shuf=false;bool out=false;function<bool(const vector<int>&)> cb;vector<int> want;/*want[v]>=0 fixed*/vector<int> wantat[2];
 Search(const Tree&T):t(T),pl(T.n,-1),want(T.n,-1){for(int s=0;s<2;s++){at[s].assign(t.sz[s],-1);wantat[s].assign(t.sz[s],-1);}used.assign(t.n+1,0);}
 void fix(int v,int p){want[v]=p;wantat[t.side[v]][p]=v;}
 vector<int> trail;
 bool place(int v,int p,int s0){int s=t.side[v];if(p<0||p>=t.sz[s]||at[s][p]>=0||pl[v]>=0)return false;if(want[v]>=0&&want[v]!=p)return false;if(wantat[s][p]>=0&&wantat[s][p]!=v)return false;
  size_t k=0;bool ok=true;for(;k<t.ad[v].size();k++){int u=t.ad[v][k];if(pl[u]<0)continue;int q=pl[u]+p;if(q<s0||used[q]){ok=false;break;}used[q]=1;}
  if(!ok){for(size_t j=0;j<k;j++){int u=t.ad[v][j];if(pl[u]>=0)used[pl[u]+p]=0;}return false;}
  pl[v]=p;at[s][p]=v;return true;}
 void unplace(int v){int p=pl[v];pl[v]=-1;at[t.side[v]][p]=-1;for(int u:t.ad[v])if(pl[u]>=0)used[pl[u]+p]=0;}
 bool go(int s){if(limit>=0&&nodes++>limit){out=true;return true;}while(s<=(last>=0?last:t.n-2)&&used[s])s++;if(s>(last>=0?last:t.n-2))return cb(pl);
  vector<int> is;for(int i=max(0,s-(t.sz[1]-1));i<=min(s,t.sz[0]-1);i++)is.push_back(i);if(shuf)shuffle(is.begin(),is.end(),rng);
  for(int i:is){int j=s-i,u=at[0][i],v=at[1][j];if(u>=0&&v>=0)continue;
   if(u>=0||v>=0){int c=u>=0?u:v,p=u>=0?j:i;auto nb=t.ad[c];if(shuf)shuffle(nb.begin(),nb.end(),rng);bool leafdone=false;
    for(int x:nb)if(pl[x]<0){bool lf=t.ad[x].size()==1&&want[x]<0;if(lf&&leafdone)continue;if(lf)leafdone=true;if(place(x,p,s)){if(go(s+1))return true;unplace(x);}}}
   else {vector<pair<int,int>> es;for(int x=0;x<t.n;x++)if(t.side[x]==0&&pl[x]<0)for(int y:t.ad[x])if(pl[y]<0)es.push_back({x,y});if(shuf)shuffle(es.begin(),es.end(),rng);
    for(auto&e:es){if(place(e.first,i,s)){if(place(e.second,j,s)){if(go(s+1))return true;unplace(e.second);}unplace(e.first);}}}}
  return false;}};
static bool find_lab(const Tree&t,const vector<pair<int,int>>&fx,vector<int>&out,int tries=600,ll lim=2000){for(int k=0;k<tries;k++){Search S(t);S.shuf=true;S.limit=lim;for(auto&f:fx)S.fix(f.first,f.second);bool ok=false;S.cb=[&](const vector<int>&p){out=p;ok=true;return true;};bool r=S.go(0);if(ok)return true;if(!r)return false;lim+=lim/30;}return false;}
// pairs (first,last) of short words, by complete search; one labelling kept per pair
struct Base{vector<BS> m;map<pair<int,int>,vector<int>> lab;};
static unordered_map<string,Base> cache;static int BMAX=12;
static Base& base(const string&w){auto it=cache.find(w);if(it!=cache.end())return it->second;Base b;Tree t=wtree(w);b.m.assign(t.sz[0],BS());int L=w.size();
 if(t.n==1){b.m[0][0]=1;b.lab[{0,0}]={0};}else{Search S(t);S.cb=[&](const vector<int>&p){int a=p[t.sp[0]],c=p[t.sp[L-1]];if(!b.m[a][c]){b.m[a][c]=1;b.lab[{a,c}]=p;}return false;};S.go(0);}
 return cache[w]=b;}
struct Word{string w;int L;vector<vector<vector<BS>>> M;vector<vector<int>> c0,c1;/*prefix counts by parity of position*/vector<int> P0,P1;
 // cnt(i,j,s): nodes of letters i..j on the side of spine positions = s mod 2
 int cnt(int i,int j,int s)const{return s?P1[j+1]-P1[i]:P0[j+1]-P0[i];}
 int nodes(int i,int j)const{return cnt(i,j,0)+cnt(i,j,1);}
 Word(const string&W,bool prefixonly=false):w(W),L(W.size()){P0.assign(L+1,0);P1=P0;for(int i=0;i<L;i++){int o=w[i]=='2'?2:1,x=w[i]=='0'?0:1;P0[i+1]=P0[i]+((i&1)?x:o);P1[i+1]=P1[i]+((i&1)?o:x);}
  M.assign(L,vector<vector<BS>>(L));for(int len=1;len<=L;len++)for(int i=0;i+len<=L;i++)calc(i,i+len-1);}
 void calc(int i,int j){int A=cnt(i,j,i&1),fs=i&1,ls=j&1;auto&R=M[i][j];R.assign(A,BS());if(nodes(i,j)<=BMAX){R=base(w.substr(i,j-i+1)).m;return;}
  for(int c=i;c<j;c++){auto&X=M[i][c];auto&Y=M[c+1][j];int z=cnt(i,c,c&1),g=cnt(i,c,ls),u=cnt(c+1,j,(c+1)&1),h=cnt(c+1,j,fs);
   for(size_t p=0;p<X.size();p++){for(size_t e=X[p]._Find_first();e<96;e=X[p]._Find_next(e)){int d=z-1-(int)e;if(d<(int)Y.size())R[p]|=Y[d]<<g; /*x outside*/
      int f=u-1-(int)e;if(f>=0&&f<(int)Y.size())R[p+h]|=Y[f]; /*y outside, first of y at depth e*/}}}}
 // places for letters i..j, order of nodes as in wtree(w.substr(i,..))
 bool trace(int i,int j,int p,int q,vector<int>&out,int depth=0){if(!M[i][j][p][q])return false;if(nodes(i,j)<=BMAX){out=base(w.substr(i,j-i+1)).lab[{p,q}];return true;}
  int fs=i&1,ls=j&1;vector<int> cs;for(int c=i;c<j;c++)cs.push_back(c);shuffle(cs.begin(),cs.end(),rng);
  for(int c:cs){auto&X=M[i][c];auto&Y=M[c+1][j];int z=cnt(i,c,c&1),g=cnt(i,c,ls),u=cnt(c+1,j,(c+1)&1),h=cnt(c+1,j,fs);
   for(int e=0;e<z;e++){int d=z-1-e;vector<int>a,b;
    if(p<(int)X.size()&&X[p][e]&&d<(int)Y.size()&&q>=g&&Y[d][q-g]){trace(i,c,p,e,a);trace(c+1,j,d,q-g,b);join(i,c,j,a,b,true,out);return true;}
    int f=u-1-e;if(p>=h&&p-h<(int)X.size()&&X[p-h][e]&&f>=0&&Y[f][q]){trace(i,c,p-h,e,a);trace(c+1,j,f,q,b);join(i,c,j,a,b,false,out);return true;}}}
  return false;}
 void join(int i,int c,int j,const vector<int>&a,const vector<int>&b,bool xout,vector<int>&out){Tree x=wtree(w.substr(i,c-i+1)),y=wtree(w.substr(c+1,j-c));out=a;for(int k=0;k<y.n;k++)out.push_back(b[k]);
  if(xout){for(int k=0;k<y.n;k++){int s=(y.side[k]+c+1)&1;out[x.n+k]+=cnt(i,c,s);}}else for(int k=0;k<x.n;k++){int s=(x.side[k]+i)&1;out[k]+=cnt(c+1,j,s);}}};
static bool alphaplaces(const Tree&t,const vector<int>&p){vector<char> s0(t.sz[0]),s1(t.sz[1]),e(t.n);for(int v=0;v<t.n;v++){auto&s=t.side[v]?s1:s0;if(p[v]<0||p[v]>=t.sz[t.side[v]]||s[p[v]])return false;s[p[v]]=1;}
 for(int v=0;v<t.n;v++)for(int u:t.ad[v])if(u>v){int q=p[u]+p[v];if(q>t.n-2||e[q])return false;e[q]=1;}return true;}
static string rword(int n,bool cat=false){for(;;){string w;int r=n;while(r>0){int c=rnd(0,cat?1:2);if(c+1>r)continue;if(c==0&&w.size()>=2&&w[w.size()-1]=='0'&&w[w.size()-2]=='0'){if(r==1){w="";r=n;}continue;}w.push_back('0'+c);r-=c+1;}return w;}}
static int KMAX=12;
// any pair: cuts, then direct search for short words, then a block off both ends (longest arcs), recursively
static bool solve(const string&w,int p,int q,vector<int>&out,int depth=0,Word*W0=nullptr){int L=w.size();Tree t=wtree(w);if(p<0||q<0||p>=t.sz[0]||q>=t.sz[(L-1)&1]||(L%2&&L>1&&p==q))return false;
 Word*W=W0?W0:new Word(w);if(W->M[0][L-1][p][q]){bool r=W->trace(0,L-1,p,q,out);if(!W0)delete W;return r;}if(!W0)delete W;
 if(t.n<=22&&find_lab(t,{{t.sp[0],p},{t.sp[L-1],q}},out,40,2000))return true;if(t.n<=22||depth>3)return false;
 for(int k=L-1;k>=1;k--){string x=w.substr(0,k),y=w.substr(k);Tree tx=wtree(x);if(tx.n>12||t.n-tx.n<12)continue; // short beginning outside, rest recursively
  Base&b=base(x);if(p>=(int)b.m.size())continue;int z=tx.sz[(k-1)&1],g=tx.sz[(L-1)&1];for(int d=0;d<z&&d<=5;d++)if(b.m[p][z-1-d]&&q>=g){vector<int>r;if(!solve(y,d,q-g,r,depth+1))continue;out=b.lab[{p,z-1-d}];Tree ty=wtree(y);for(int v=0;v<ty.n;v++)out.push_back(r[v]+tx.sz[(ty.side[v]+k)&1]);if(!alphaplaces(t,out)||out[t.sp[0]]!=p||out[t.sp[L-1]]!=q){puts("CUT BUG");return false;}return true;}}
 vector<pair<int,int>> c;for(int i=1;i<L;i++)for(int j=1;i+j<L;j++){int k=wtree(w.substr(0,i)).n+wtree(w.substr(L-j)).n;if(k<=KMAX&&k>=6&&t.n-k>=12)c.push_back({i,j});}shuffle(c.begin(),c.end(),rng);
 for(auto&ij:c){int i=ij.first,j=ij.second;Tree f;vector<int>px,py;for(int e=0;e<2;e++){int lo=e?L-j:0,hi=e?L:i,pr=-1;for(int a=lo;a<hi;a++){int s=a&1,u=f.add(s);if(pr>=0)f.edge(pr,u);pr=u;(e?py:px).push_back(u);if(w[a]=='1')f.edge(u,f.add(s^1));if(w[a]=='2'){int m=f.add(s^1);f.edge(u,m);f.edge(m,f.add(s));}}}
  int k=f.n;if(p>=f.sz[0]||q>=f.sz[(L-1)&1]||!f.sz[0]||!f.sz[1])continue;string mid=w.substr(i,L-i-j);vector<vector<int>> sol;Search S(f);S.last=k-3;S.limit=KMAX>12?200000:20000;S.shuf=true;S.fix(px[0],p);S.fix(py.back(),q);S.cb=[&](const vector<int>&a){for(int v:a)if(v<0)return false;sol.push_back(a);return sol.size()>=6;};S.go(0);
  for(auto&a:sol){int sx=(i-1)&1,sy=(L-j)&1;int da=f.sz[sx]-1-a[px.back()],db=f.sz[sy]-1-a[py[0]];for(int z=0;z<2;z++){int P=z?da:da-1,Q=z?db-1:db;vector<int>r;if(P<0||Q<0||!solve(mid,P,Q,r,depth+1))continue;
    Tree m=wtree(mid);out.clear();int nx=wtree(w.substr(0,i)).n;for(int v=0;v<nx;v++)out.push_back(a[v]);for(int v=0;v<m.n;v++)out.push_back(r[v]+f.sz[(m.side[v]+i)&1]);for(int v=nx;v<k;v++)out.push_back(a[v]);if(!alphaplaces(t,out)||out[t.sp[0]]!=p||out[t.sp[L-1]]!=q){puts("BLOCK BUG");return false;}return true;}}}
 return false;}
