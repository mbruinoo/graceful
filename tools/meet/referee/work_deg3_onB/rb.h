// Referee on reader B, Statement D. Common part, written from the text of lobster_deg3_27dec.md only.
#pragma once
#include <bits/stdc++.h>
#include <thread>
#include <mutex>
#include <atomic>
using namespace std; typedef unsigned long long u64; typedef unsigned __int128 u128;
typedef vector<int> W;                                   // letters 0..3
inline W sw(const string&s){W w;for(char c:s)w.push_back(c-'0');return w;}
inline string ws(const W&w){string s;for(int c:w)s+=char('0'+c);return s;}
inline W rv(W w){reverse(w.begin(),w.end());return w;}
const int NN[4]={1,2,3,4}, OWN[4]={1,1,2,3}, OTH[4]={0,1,1,1};   // nodes; on the side of the spine node; on the other side
inline int nodes(const W&w){int n=0;for(int c:w)n+=NN[c];return n;}
struct T{int n=0;vector<int>side,sp;vector<pair<int,int>>e;vector<vector<int>>ad;int cnt[2]={0,0};
  int add(int s){side.push_back(s);ad.push_back({});cnt[s]++;return n++;}
  void ed(int a,int b){e.push_back({a,b});ad[a].push_back(b);ad[b].push_back(a);}
  vector<int> strand(const W&w,int s0){vector<int>r;for(size_t i=0;i<w.size();i++){int s=(s0+i)&1,v=add(s);if(i)ed(r.back(),v);r.push_back(v);
      if(w[i]==1)ed(v,add(!s));if(w[i]==2){int m=add(!s);ed(v,m);ed(m,add(s));}if(w[i]==3){int m=add(!s);ed(v,m);ed(m,add(s));ed(m,add(s));}}return r;}
  T(){} T(const W&w){sp=strand(w,0);} };
// definition: places fill both sides, edge sums are 0..n-2 once each
inline bool isalpha(const T&t,const vector<int>&pl,int comps=1){if((int)pl.size()!=t.n)return false;vector<char>u[2];u[0].assign(t.cnt[0],0);u[1].assign(t.cnt[1],0);
  for(int v=0;v<t.n;v++){int s=t.side[v];if(pl[v]<0||pl[v]>=t.cnt[s]||u[s][pl[v]])return false;u[s][pl[v]]=1;}
  vector<char>z(t.n,0);if((int)t.e.size()!=t.n-comps)return false;for(auto&x:t.e){int q=pl[x.first]+pl[x.second];if(q>=(int)t.e.size()||z[q])return false;z[q]=1;}return true;}
// the count mod 2 with forcing, on the whole tree (section 2 of the text). Q may be the top place, so may P
inline bool excl(const T&t,int P,int Q){vector<int>k(t.n,-1);int a=t.sp[0],b=t.sp.back();k[a]=P;k[b]=Q;
  for(int h=0;h<2;h++){int v=h?b:a,p=h?Q:P;if(t.ad[v].size()!=1)continue;for(int top=0;top<2;top++){int A=t.cnt[t.side[v]],C=t.cnt[!t.side[v]];if(p!=(top?A-1:0))continue;
      int u=t.ad[v][0];k[u]=top?C-1:0;if(t.ad[u].size()==2){int x=t.ad[u][0]==v?t.ad[u][1]:t.ad[u][0];k[x]=top?A-2:1;}}}
  long tot=0;for(int s=0;s<2;s++){bool u2=false,uo=false;long s2=0,so=0;for(int v=0;v<t.n;v++)if(t.side[v]==s){bool two=t.ad[v].size()==2;if(k[v]<0)(two?u2:uo)=true;else (two?s2:so)+=k[v];}
    long A=t.cnt[s];if(!u2)tot+=s2;else if(!uo)tot+=A*(A-1)/2-so;else return false;}
  return ((tot^((long)(t.cnt[0]-1)*(t.cnt[1]-1)))&1)!=0;}
inline bool no000(const W&w){for(size_t i=2;i<w.size();i++)if(!w[i]&&!w[i-1]&&!w[i-2])return false;return true;}
inline bool pairD(int P,int Q,bool same){if(P<0||Q<0||(same&&P==Q))return false;int a=min(P,Q),b=max(P,Q);return a<=4&&(a||b>=5);}
inline bool lone(const W&w,int P,int Q){static const W e1=sw("3131313"),e2=sw("313101313");int a=min(P,Q),b=max(P,Q);
  if(w==e1)return (a==2&&b==4)||(a==3&&b==5);if(w==e2)return a==2&&b==3;return false;}
inline bool loneT(const W&w,int P,int Q){static const W e1=sw("3131313"),e2=sw("313101313");if(lone(w,P,Q))return true;if(w==e1)return lone(w,14-P,14-Q);if(w==e2)return lone(w,16-P,16-Q);return false;}
// is (P,Q) promised by D for w (n>=22), places from the bottom or both from the top
inline bool promised(const W&w,const T&t,int P,int Q){if(t.n<22)return false;int A=t.cnt[0],s=t.side[t.sp.back()],C=t.cnt[s];if(P<0||Q<0||P>=A||Q>=C)return false;bool same=!s;
  if(!pairD(P,Q,same)&&!pairD(A-1-P,C-1-Q,same))return false;return !loneT(w,P,Q)&&!excl(t,P,Q);}
inline u64 code(const W&w){u64 c=1;for(int x:w)c=c<<2|x;return c;}
inline u64 key(u64 c,int p,int q){return c<<10|(u64)p<<5|q;}
struct Rnd{u64 s;Rnd(u64 x):s(x*0x9E3779B97F4A7C15ull+1){}u64 operator()(){s^=s<<13;s^=s>>7;s^=s<<17;return s;}int k(int n){return (*this)()%n;}};
// direct search: edge sums 0,1,2,... in turn, random order, restarts. returns 1 found, 0 none (complete), -1 cap
struct Solver{const T&t;int n;vector<int>pl;vector<int>at[2];vector<char>used;u64 cap,cnt;Rnd r;bool capd;
  Solver(const T&t,u64 seed):t(t),n(t.n),r(seed+7){}
  bool put(int v,int p,vector<int>&tr){int s=t.side[v];if(p<0||p>=t.cnt[s]||at[s][p]>=0)return false;at[s][p]=v;pl[v]=p;tr.push_back(v);bool ok=true;
    for(int u:t.ad[v])if(pl[u]>=0){int q=pl[u]+p;if(q>n-2||used[q])ok=false;if(q<=n-2)used[q]++;}return ok;}
  void undo(vector<int>&tr){while(tr.size()){int v=tr.back();tr.pop_back();int p=pl[v];for(int u:t.ad[v])if(pl[u]>=0){int q=pl[u]+p;if(q<=n-2)used[q]--;}at[t.side[v]][p]=-1;pl[v]=-1;}}
  int go(int s){if(++cnt>cap){capd=true;return -1;}while(s<n-1&&used[s])s++;if(s==n-1)return 1;
    struct M{int u,pu,v,pv;};vector<M>m;for(auto&e:t.e){int u=e.first,v=e.second;if(pl[u]>=0&&pl[v]>=0)continue;if(pl[v]>=0)swap(u,v);
      if(pl[u]>=0){int q=s-pl[u];if(q>=0&&q<t.cnt[t.side[v]]&&at[t.side[v]][q]<0)m.push_back({v,q,-1,0});}
      else for(int i=0;i<=s;i++)if(i<t.cnt[t.side[u]]&&s-i<t.cnt[t.side[v]]&&at[t.side[u]][i]<0&&at[t.side[v]][s-i]<0)m.push_back({u,i,v,s-i});}
    for(int i=m.size()-1;i>0;i--)swap(m[i],m[r.k(i+1)]);
    for(auto&x:m){vector<int>tr;bool ok=put(x.u,x.pu,tr);if(ok&&x.v>=0)ok=put(x.v,x.pv,tr);
      if(ok){bool low=true;for(int q=0;q<s;q++)if(!used[q])low=false;int g=low?go(s+1):0;if(g)return g;}undo(tr);}
    return 0;}
  int solve(int P,int Q,u64 c,int tries){for(int i=0;i<tries;i++){pl.assign(n,-1);at[0].assign(t.cnt[0],-1);at[1].assign(t.cnt[1],-1);used.assign(n,0);cap=c;cnt=0;capd=false;vector<int>tr;
      if(!put(t.sp[0],P,tr)||!put(t.sp.back(),Q,tr))return 0;int g=go(0);if(g>=0)return g;}return -1;} };
