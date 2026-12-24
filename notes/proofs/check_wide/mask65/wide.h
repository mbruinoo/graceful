// Reader B, wide class. Written from the text of notes/proofs/wide_24dec.md only.
#pragma once
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
#include <algorithm>
#include <functional>
#include <random>
typedef uint64_t u64; typedef std::string str;
#ifndef MX
#define MX 66
#endif
struct Tree{ // steps 0..L-1; spine node i = node i; leaf of step i = node lf[i]
  str w; int L,n; int side[MX],step[MX],lf[MX],deg[MX],nb[MX][3],sz[2];
  bool isleaf(int x)const{return x>=L;}
  Tree(){}
  Tree(const str&s){ w=s;L=s.size();n=L;sz[0]=sz[1]=0;
    for(int i=0;i<L;i++){side[i]=i&1;step[i]=i;lf[i]=-1;deg[i]=0;}
    for(int i=0;i<L;i++)if(w[i]=='1'){lf[i]=n;side[n]=1-(i&1);step[n]=i;deg[n]=0;n++;}
    for(int i=0;i+1<L;i++){nb[i][deg[i]++]=i+1;nb[i+1][deg[i+1]++]=i;}
    for(int i=0;i<L;i++)if(lf[i]>=0){nb[i][deg[i]++]=lf[i];nb[lf[i]][deg[lf[i]]++]=i;}
    for(int x=0;x<n;x++)sz[side[x]]++; }
};
inline int nodes(const str&w){int n=w.size();for(char c:w)n+=c=='1';return n;}
// class U, from the definition. up[k] : largest surplus of an interior stretch if side k (parity of the 0-based step) is O
inline bool inclass(const str&w){
  if(w.find("000")!=str::npos)return false;
  for(int k=0;k<2;k++){int cur=0,best=0;
    for(int i=1;i+1<(int)w.size();i++)if(w[i]=='0'){cur=std::max(0,cur)+((i&1)==k?1:-1);best=std::max(best,cur);}
    if(best<=1)return true;}
  return false;}
// all words with n nodes up to mirroring
inline void words(int n,const std::function<void(const str&)>&f){
  str s; std::function<void(int)> go=[&](int left){
    if(left==0){str r(s.rbegin(),s.rend());if(s<=r&&inclass(s))f(s);return;}
    int k=s.size();
    if(!(k>=2&&s[k-1]=='0'&&s[k-2]=='0')){s.push_back('0');if(k<4||inclass(s))go(left-1);s.pop_back();}
    if(left>=2){s.push_back('1');go(left-2);s.pop_back();}
  }; go(n);}
// Tight shapes at the left end. Returns number of the shape 1..4 (A..D), 0 if none; r = length of the run; run starts at step st
inline int tightleft(const Tree&T,int v,int&st,int&r){
  const str&w=T.w;int L=T.L;
  auto rest=[&](int from){for(int i=from;i<=L-2;i++)if(w[i]=='0')return false;return true;};
  auto run=[&](int from){int k=0;while(from+k<=L-2&&w[from+k]=='0')k++;return k;};
  if(v==T.lf[0]&&v>=0){st=1;r=run(1);if(r<=2&&rest(1+r))return 1;}
  if(v==0&&w[0]=='0'){st=1;r=run(1);if((r==1||r==2)&&rest(1+r))return 2;}
  if(L>=3&&v==T.lf[1]&&v>=0){st=2;r=run(2);if((r==1||r==2)&&rest(2+r))return 3;}
  if(L>=4&&v==1&&w[1]=='0'&&w[2]=='0'){st=2;r=1;if(rest(3))return 4;}
  return 0;}
// wish: bit0 = parity asked, bit1 = 0 "not on the first 5", 1 "not on the last 5". -1: none
struct Allow{ Tree T,M; std::vector<int> mir; int shL,stL,rL,shR,stR,rR,v; 
  Allow(const str&w,int v_):T(w),M(str(w.rbegin(),w.rend())),mir(T.n),v(v_){
    for(int x=0;x<T.n;x++)mir[x]=x<T.L?T.L-1-x:M.lf[T.L-1-T.step[x]];
    shL=tightleft(T,v,stL,rL);shR=tightleft(M,mir[v],stR,rR);}
  bool tight()const{return shL||shR;}
  bool ok(int t,int fw,int lw)const{
    int S=T.sz[T.side[v]];int L=T.L;
    int kn[66];for(int i=0;i<L;i++)kn[i]=-1;
    // interior 0s and end letters 1 are the two-nodes (all on the spine)
    if(v<L)kn[v]=t&1;
    if(fw>=0)kn[0]=fw&1; if(lw>=0)kn[L-1]=lw&1;
    for(int e=0;e<2;e++){int sh=e?shR:shL,st=e?stR:stL,r=e?rR:rL;if(!sh)continue;
      const Tree&U=e?M:T;int wi=e?lw:fw;
      for(int io=0;io<2;io++){ if((io?S-1-t:t)!=0)continue;
        int par=0,late=0; if(wi>=0){par=(wi&1);late=wi>>1; if(io){par=(par+U.sz[0]-1)&1;late=!late;}}
        // par, late: the wish as seen after turning; U.sz[0]: side of its first spine node
        int pl[3]={-1,-1,-1};bool forced=true;
        if(sh==1){pl[0]=1;pl[1]=1;}
        if(sh==2){pl[0]=0;pl[1]=1;}
        if(sh==3){pl[0]=pl[1]=1;if(r==1?(par==1&&late):late)forced=false;}
        if(sh==4){pl[0]=0;if(par==0&&late)forced=false;}
        if(!forced)continue;
        auto put=[&](int stp,int p){int q=(io?U.sz[stp&1]-1-p:p)&1;int orig=e?L-1-stp:stp;kn[orig]=q;};
        if(sh==1)put(0,0);
        for(int i=0;i<r;i++)put(st+i,pl[i]); } }
    int D=((T.sz[0]-1)*(T.sz[1]-1))&1;
    for(int i=0;i<L;i++){bool two=(i==0||i==L-1)?T.w[i]=='1':T.w[i]=='0';if(!two)continue;if(kn[i]<0)return true;D^=kn[i];}
    return D==0;}
};
// 16-bit masks: bit fw*4+lw; without a wish only index 0 is used
inline uint16_t allowmask(const Allow&A,int t){
  bool nf=A.T.step[A.v]==0,nl=A.T.step[A.v]==A.T.L-1;uint16_t m=0;
  for(int f=0;f<(nf?1:4);f++)for(int l=0;l<(nl?1:4);l++)if(A.ok(t,nf?-1:f,nl?-1:l))m|=1<<(f*4+l);
  return m;}
inline int wishset(int p,int size){int s=0;if(p>=5)s|=1<<(p&1);if(p<size-5)s|=1<<(2|(p&1));return s;}
// ---------- plain search: always decide the node, place or sum with fewest options
// EXACT: exact sumsets; VAR: branch on the outermost open sum when it has at most FAC times as many choices as the best node
#ifndef EXACT
#define EXACT 1
#endif
#ifndef VAR
#define VAR 1
#endif
#ifndef LIM
#define LIM 2
#endif
#ifndef FAC
#define FAC 2
#endif
struct Search{ const Tree*T; u64 base[66]; int pl[66]; long budget; std::mt19937_64 rng; 
  Search():rng(12345){}
  bool rec(u64 f0,u64 f1,u64 sums,int left){
    if(!left)return true; if(--budget<0)return false;
    const Tree&t=*T;u64 fr[2]={f0,f1};u64 dom[66];
    u64 o[2]={0,0},tw[2]={0,0},th[2]={0,0};int best=-1,bc=9999;unsigned rr=rng();
    for(int x=0;x<t.n;x++)if(pl[x]<0){u64 d=fr[t.side[x]]&base[x];for(int i=0;i<t.deg[x];i++){int p=pl[t.nb[x][i]];if(p>=0)d&=sums>>p;}
      if(!d)return false;dom[x]=d;int s=t.side[x];th[s]|=tw[s]&d;tw[s]|=o[s]&d;o[s]|=d;
      int c=__builtin_popcountll(d)*8+((x+rr)&7);if(c<bc*1){bc=c;best=x;}
    }else dom[x]=1ull<<pl[x];
    if((f0&~o[0])||(f1&~o[1]))return false;
    u64 so=0,st=0,sth=0;
    auto emask=[&](int a,int b)->u64{ if(pl[a]>=0&&pl[b]>=0)return 0; if(pl[a]>=0)return dom[b]<<pl[a];if(pl[b]>=0)return dom[a]<<pl[b];
      if(EXACT){u64 A=dom[a],B=dom[b],m=0;if(__builtin_popcountll(A)>__builtin_popcountll(B))std::swap(A,B);for(;A;A&=A-1)m|=B<<__builtin_ctzll(A);return m;}
      int lo=__builtin_ctzll(dom[a])+__builtin_ctzll(dom[b]),hi=126-__builtin_clzll(dom[a])-__builtin_clzll(dom[b]);
      return ((hi>=63?~0ull:((2ull<<hi)-1)))&~((1ull<<lo)-1);};
    for(int x=0;x+1<t.L;x++){u64 m=emask(x,x+1);sth|=st&m;st|=so&m;so|=m;}
    for(int x=0;x<t.L;x++)if(t.lf[x]>=0){u64 m=emask(x,t.lf[x]);sth|=st&m;st|=so&m;so|=m;}
    if(sums&~so)return false;
    auto place=[&](int x,int p)->bool{ u64 ns=sums;pl[x]=p;bool ok=true;
      for(int i=0;i<t.deg[x]&&ok;i++){int q=pl[t.nb[x][i]];if(q>=0){u64 b=1ull<<(p+q);if(!(ns&b))ok=false;ns&=~b;}}
      if(ok&&rec(t.side[x]==0?f0&~(1ull<<p):f0,t.side[x]==1?f1&~(1ull<<p):f1,ns,left-1))return true;
      pl[x]=-1;return false;};
    int nopt=bc/8;
    if(nopt>1){
      // place with one or two candidates
      for(int s=0;s<2;s++){u64 q=fr[s]&~tw[s];if(!q&&nopt>LIM)q=fr[s]&~th[s];if(!q)continue;
        int p=__builtin_ctzll(q);int c[3],k=0;for(int x=0;x<t.n&&k<3;x++)if(pl[x]<0&&t.side[x]==s&&(dom[x]>>p&1))c[k++]=x;
        if(k==2&&(rr>>5&1))std::swap(c[0],c[1]);
        for(int i=0;i<k;i++){if(place(c[i],p))return true;if(budget<0)return false;}
        return false;}
      u64 q=sums&~st;if(!q&&nopt>LIM)q=sums&~sth;
      if(q){int s=__builtin_ctzll(q);if(rr>>7&1)s=63-__builtin_clzll(q);
        int ea[3],eb[3],k=0;
        for(int x=0;x+1<t.L&&k<3;x++)if(emask(x,x+1)>>s&1){ea[k]=x;eb[k++]=x+1;}
        for(int x=0;x<t.L&&k<3;x++)if(t.lf[x]>=0&&(emask(x,t.lf[x])>>s&1)){ea[k]=x;eb[k++]=t.lf[x];}
        if(k==2&&(rr>>5&1)){std::swap(ea[0],ea[1]);std::swap(eb[0],eb[1]);}
        for(int i=0;i<k;i++){int a=ea[i],b=eb[i];
          if(pl[b]>=0)std::swap(a,b);
          if(pl[a]>=0){if(place(b,s-pl[a]))return true;if(budget<0)return false;continue;}
          // both open: all pairs of places with this sum, random start
          int ps[64],m=0;for(u64 d=dom[a];d;d&=d-1){int p=__builtin_ctzll(d);if(p<=s&&s-p<64&&(dom[b]>>(s-p)&1))ps[m++]=p;}
          int off=m?rng()%m:0;
          for(int j=0;j<m;j++){int p=ps[(j+off)%m];u64 sv=base[b];base[b]=1ull<<(s-p);bool g=place(a,p);base[b]=sv;if(g)return true;if(budget<0)return false;}
        }
        return false;}
    }
    if(nopt>1&&VAR>=1){ struct C{int a,b,p;};static thread_local C cand[2][4000];int k[2]={0,0};int ss[2]={__builtin_ctzll(sums),63-__builtin_clzll(sums)};
      for(int h=0;h<2;h++){int s=ss[h];auto add=[&](int a,int b){if(pl[a]>=0&&pl[b]>=0)return;if(pl[b]>=0)std::swap(a,b);
          if(pl[a]>=0){int q=s-pl[a];if(q>=0&&q<64&&(dom[b]>>q&1))cand[h][k[h]++]={a,b,-1};return;}
          for(u64 d=dom[a];d;d&=d-1){int p=__builtin_ctzll(d);if(p<=s&&s-p<64&&(dom[b]>>(s-p)&1))cand[h][k[h]++]={a,b,p};}};
        for(int x=0;x+1<t.L;x++)add(x,x+1);for(int x=0;x<t.L;x++)if(t.lf[x]>=0)add(x,t.lf[x]);
        if(!k[h])return false; if(ss[0]==ss[1]){k[1]=9999;break;}}
      int h=k[0]<=k[1]?0:1; if(k[h]<=nopt*FAC){int s=ss[h],m=k[h];std::vector<C>v(cand[h],cand[h]+m);
        while(m){int j=rng()%m;C c=v[j];v[j]=v[--m];
          if(c.p<0){if(place(c.b,s-pl[c.a]))return true;}else{u64 sv=base[c.b];base[c.b]=1ull<<(s-c.p);bool g=place(c.a,c.p);base[c.b]=sv;if(g)return true;}
          if(budget<0)return false;}
        return false;}
      }
    u64 d=dom[best];int c=__builtin_popcountll(d);
    while(c){int k=c>1?rng()%c:0;u64 e=d;while(k--)e&=e-1;int p=__builtin_ctzll(e);d&=~(1ull<<p);c--;
      if(place(best,p))return true;if(budget<0)return false;}
    return false;}
  // v on t (v<0: free), wishes; 1 found, 0 impossible (search finished), -1 gave up
  int run(const Tree&t,int v,int tt,int fw,int lw,long bud,int tries){T=&t;
    u64 full[2]={(1ull<<t.sz[0])-1,(1ull<<t.sz[1])-1};
    for(int x=0;x<t.n;x++)base[x]=full[t.side[x]];
    auto wish=[&](int x,int wi){if(wi<0)return;int S=t.sz[t.side[x]];u64 m=(wi&1)?0xAAAAAAAAAAAAAAAAull:0x5555555555555555ull;
      if(wi>>1)m&=S>=5?(1ull<<(S-5))-1:0;else m&=~31ull;base[x]&=m;};
    wish(0,fw);wish(t.L-1,lw);if(v>=0)base[v]&=1ull<<tt;
    for(int i=0;i<tries;i++){for(int x=0;x<t.n;x++)pl[x]=-1;budget=bud;
      if(rec(full[0],full[1],(~0ull>>(65-t.n)),t.n))return 1;
      if(budget>=0)return 0;}
    return -1;}
  bool valid()const{const Tree&t=*T;u64 a[2]={0,0},s=0;for(int x=0;x<t.n;x++){if(pl[x]<0||pl[x]>=t.sz[t.side[x]])return false;a[t.side[x]]|=1ull<<pl[x];}
    if(a[0]!=(1ull<<t.sz[0])-1||a[1]!=(1ull<<t.sz[1])-1)return false;
    for(int x=0;x+1<t.L;x++)s|=1ull<<(pl[x]+pl[x+1]);for(int x=0;x<t.L;x++)if(t.lf[x]>=0)s|=1ull<<(pl[x]+pl[t.lf[x]]);
    return s==(~0ull>>(65-t.n));}
};
