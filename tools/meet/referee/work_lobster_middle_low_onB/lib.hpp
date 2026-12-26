// Referee on reader B (M32/M23): own library, written from the text of the proof only.
#pragma once
#include <bits/stdc++.h>
using namespace std;
typedef vector<int> V;
static thread_local mt19937_64 rng(12345);
static inline bool irr(const string&w){return w.find("000")==string::npos&&w.find("111111")==string::npos&&w.find("202020")==string::npos&&w.find("020202")==string::npos;}
static inline int own(char c){return c=='2'?2:1;}      // nodes on the side of the spine node
static inline int oth(char c){return c=='0'?0:1;}      // nodes on the other side
static inline int on(char c,int spine,int z){return spine==z?own(c):oth(c);}
static inline int cnt(const string&w,int first,int z){int r=0;for(size_t i=0;i<w.size();i++)r+=on(w[i],(first+i)&1,z);return r;}
static inline int nodes(const string&w){int r=0;for(char c:w)r+=c-'0'+1;return r;}
// forest to be labelled in one layer. node numbering: letters in order, per letter spine, (leaf | middle,end)
struct Forest{vector<int> side,par,id;int N=0;int sz[2]={0,0};
  void add(const string&w,int first,bool backwards){ // appends the piece; backwards = processing order from the last letter
    int m=w.size();V off(m);int o=N;for(int i=0;i<m;i++){off[i]=o;o+=w[i]-'0'+1;}
    int prev=-1;
    for(int k=0;k<m;k++){int i=backwards?m-1-k:k;int s=(first+i)&1;
      int me=side.size();side.push_back(s);par.push_back(prev);id.push_back(off[i]);prev=me;
      if(w[i]!='0'){side.push_back(!s);par.push_back(me);id.push_back(off[i]+1);}
      if(w[i]=='2'){side.push_back(s);par.push_back(me+1);id.push_back(off[i]+2);}}
    N=o;sz[0]+=cnt(w,first,0);sz[1]+=cnt(w,first,1);}
};
struct Dfs{Forest f;V fix;V pl;long budget=0;bool rnd=false;bool out=false;uint64_t full0,full1,allsums;int slack;vector<array<uint64_t,2>> pend;vector<V> open;
  // fix[id] = place or -1
  template<class T> bool rec(size_t k,uint64_t u0,uint64_t u1,uint64_t sums,T&term){
    if(k==f.side.size())return term(pl,sums);
    if(--budget<0){out=true;return false;}
    { // every sum but slack many must still be possible
      uint64_t f0=(full0&~u0)|pend[k][0],f1=(full1&~u1)|pend[k][1],o0=0,o1=0;
      for(int j:open[k])(f.side[j]?o1:o0)|=1ull<<pl[f.id[j]];
      uint64_t pos=0,g1=f1|o1;for(uint64_t x=f0;x;x&=x-1)pos|=g1<<__builtin_ctzll(x);for(uint64_t x=o0;x;x&=x-1)pos|=f1<<__builtin_ctzll(x);
      if(__builtin_popcountll(allsums&~sums&~pos)>slack)return false;}
    int s=f.side[k],p=f.par[k];uint64_t used=s?u1:u0;
    int pp=p<0?-1:pl[f.id[p]];
    int c=f.sz[s],a=0,b=c;int fx=fix[f.id[k]];if(fx>=0){a=fx;b=fx+1;}
    int st=rnd&&fx<0?rng()%c:0;
    for(int t=a;t<b;t++){int x=t;if(st){x=t+st;if(x>=c)x-=c;}
      if(fx<0&&(used>>x&1))continue;
      uint64_t ns=sums;if(pp>=0){if(sums>>(pp+x)&1)continue;ns|=1ull<<(pp+x);}
      pl[f.id[k]]=x;
      if(rec(k+1,s?u0:u0|1ull<<x,s?u1|1ull<<x:u1,ns,term))return true;
      if(out)return false;}
    return false;}
  template<class T> bool run(T&term,long bud){budget=bud;out=false;pl.assign(f.N,-1);uint64_t u[2]={0,0};
    size_t K=f.side.size();full0=(1ull<<f.sz[0])-1;full1=(1ull<<f.sz[1])-1;allsums=(1ull<<(K-1))-1;int comp=0;for(int p:f.par)comp+=p<0;slack=comp-1;
    if(open.size()!=K){V last(K,-1);for(size_t k=0;k<K;k++)if(f.par[k]>=0)last[f.par[k]]=k;open.assign(K,V());for(size_t k=0;k<K;k++)for(size_t j=0;j<k;j++)if(last[j]>=(int)k)open[k].push_back(j);}
    pend.assign(K,{0,0});for(size_t k=0;k<K;k++)for(size_t j=k;j<K;j++){int x=fix[f.id[j]];if(x>=0&&x<63)pend[k][f.side[j]]|=1ull<<x;}
    for(size_t k=0;k<f.side.size();k++){int x=fix[f.id[k]];if(x>=0){if(x>=f.sz[f.side[k]])return false;if(u[f.side[k]]>>x&1)return false;u[f.side[k]]|=1ull<<x;}}
    return rec(0,u[0],u[1],0,term);}
  // random restarts with growing budgets; out stays true if nothing was found and the search was not complete
  template<class T> bool luby(T&term,long total){rnd=true;long b=1500;while(total>0){if(run(term,b))return true;if(!out)return false;total-=b;b=b*5/4;}return false;}
};
static inline bool lowpair(int x,int y,bool same){if(x<0||y<0)return false;if(same&&x==y)return false;int a=min(x,y),b=max(x,y);return a<=4&&(a>0||b>=5);}
