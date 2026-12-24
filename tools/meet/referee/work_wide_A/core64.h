// referee A, wide caterpillars: own code, written from the statement in WIDE.md (nothing included from src/catpos or notes/proofs)
#pragma once
#include <bits/stdc++.h>
using namespace std; typedef uint64_t u64; typedef uint64_t u32; typedef uint32_t w32; // here u32 is 64 bits wide on purpose
struct Word{ int L; u64 b; // letter i (0-based) = bit i
  int at(int i)const{return b>>i&1;} bool operator==(const Word&o)const{return L==o.L&&b==o.b;} bool operator<(const Word&o)const{return L!=o.L?L<o.L:b<o.b;} };
inline int nodes(const Word&w){return w.L+__builtin_popcountll(w.b);}
inline Word rev(const Word&w){Word r{w.L,0};for(int i=0;i<w.L;i++)if(w.at(i))r.b|=1ull<<(w.L-1-i);return r;}
inline Word sub(const Word&w,int i,int len){return {len,(w.b>>i)&((len>=64)?~0ull:((1ull<<len)-1))};}
inline string str(const Word&w){string s;for(int i=0;i<w.L;i++)s+=char('0'+w.at(i));return s;}
inline Word parse(const string&s){Word w{(int)s.size(),0};for(size_t i=0;i<s.size();i++)if(s[i]=='1')w.b|=1ull<<i;return w;}
// class U: no 000; some naming (E = steps of parity e) with every stretch of the interior having #0(O)-#0(E) <= 1
inline bool inU(const Word&w){ for(int i=0;i+2<w.L;i++)if(!w.at(i)&&!w.at(i+1)&&!w.at(i+2))return false;
  for(int e=0;e<2;e++){int m=0,mx=0;for(int i=1;i+1<w.L;i++)if(!w.at(i)){m=max(0,m+((i&1)==e?-1:1));mx=max(mx,m);}if(mx<=1)return true;}return false;}
inline void genrec(Word w,int left,int z,vector<Word>&out){ if(left==0){if(inU(w))out.push_back(w);return;} if(left<0)return;
  // prefix pruning: a prefix of a word of U, read as interior, must be in U apart from its last letter
  if(w.L>6&&!inU(w))return;
  if(z<2)genrec({w.L+1,w.b},left-1,z+1,out); genrec({w.L+1,w.b|(1ull<<w.L)},left-2,0,out);}
inline vector<Word> allU(int n,bool canon=false){vector<Word>o;genrec({0,0},n,0,o);if(canon){vector<Word>p;for(auto&w:o){Word r=rev(w);if(!(r.b<w.b))p.push_back(w);}return p;}return o;}
struct Tree{ int L,n; Word w; int leaf[64]; vector<int> side,step; vector<vector<int>> nb; int sz[2]; vector<array<int,2>> edges; vector<int> two;
  Tree(const Word&W):w(W){L=W.L;n=nodes(W);side.resize(n);step.resize(n);nb.resize(n);int k=L;sz[0]=sz[1]=0;
    for(int i=0;i<L;i++){side[i]=i&1;step[i]=i;leaf[i]=-1;if(i)add(i-1,i);} for(int i=0;i<L;i++)if(W.at(i)){leaf[i]=k;side[k]=!(i&1);step[k]=i;add(i,k);k++;}
    for(int i=0;i<n;i++)sz[side[i]]++; for(int i=0;i<n;i++)if(nb[i].size()==2)two.push_back(i);}
  void add(int a,int b){nb[a].push_back(b);nb[b].push_back(a);if(side[a])swap(a,b);edges.push_back({a,b});}
  bool check(const int*p)const{ vector<char>u0(sz[0]),u1(sz[1]),s(n);for(int i=0;i<n;i++){auto&u=side[i]?u1:u0;if(p[i]<0||p[i]>=(int)u.size()||u[p[i]])return false;u[p[i]]=1;}
    for(auto&e:edges){int k=p[e[0]]+p[e[1]];if(k>n-2||s[k])return false;s[k]=1;}return true;}
};
// wish: k=0..3: bit0 = parity, bit1 = 0:"not on the first 5", 1:"not on the last 5"; k=-1 none
inline u32 wishmask(int size,int k){u64 all=(1ull<<size)-1;if(k<0)return all;u64 par=(k&1)?0xaaaaaaaaaaaaaaaaull:0x5555555555555555ull;u64 h=(k&2)?(size>5?((1ull<<(size-5))-1):0):(all&~31ull);return all&par&h;}
// Excluded by the rule of WIDE.md sect.1 (shapes A-D, remarks i, ii). k1,k2 wishes for first/last spine node.
struct Rule{ const Tree&T; int target; Rule(const Tree&t):T(t){long a=T.sz[0],b=T.sz[1],n=T.n;target=(a*(a-1)/2+b*(b-1)/2-(n-1)*(n-2)/2)&1;}
  // forced run at one end. dir=+1 left end, -1 right end. q-coordinates: distance from the extreme place on which v stands. Returns forced (node,q).
  void forced(int v,bool last,int k,int dir,vector<pair<int,int>>&f)const{ int L=T.L;auto P=[&](int i){return dir>0?i:L-1-i;};auto at=[&](int i){return T.w.at(P(i));};
    int st=dir>0?T.step[v]:L-1-T.step[v];bool lf=v>=L;if(st>1)return; 
    auto onlyrun=[&](int from,int r){for(int i=1;i+1<L;i++){bool in=i>=from&&i<from+r;if((at(i)==0)!=in)return false;}return true;};
    bool wodd=false,wnl=false; if(k>=0){int s=T.sz[T.side[P(0)]];int par=k&1;bool notlast=k&2;if(last){par=(s-1-par)&1;notlast=!notlast;}wodd=par;wnl=notlast;}
    if(st==0&&lf){for(int r=0;r<=2;r++)if(onlyrun(1,r)){f.push_back({P(0),0});for(int i=0;i<r;i++)f.push_back({P(1+i),1});return;}}
    if(st==0&&!lf&&at(0)==0){for(int r=1;r<=2;r++)if(onlyrun(1,r)){for(int i=0;i<r;i++)f.push_back({P(1+i),i});return;}}
    if(st==1&&lf){for(int r=1;r<=2;r++)if(onlyrun(2,r)){bool un=k>=0&&(r==1?(wodd&&wnl):wnl);if(!un)for(int i=0;i<r;i++)f.push_back({P(2+i),1});return;}}
    if(st==1&&!lf&&at(1)==0&&L>3&&onlyrun(1,2)){bool un=k>=0&&!wodd&&wnl;if(!un)f.push_back({P(2),0});}
  }
  bool shapeB0(int v)const{ int L=T.L;if(v!=0&&v!=L-1)return false;int d=v==0?1:-1;auto at=[&](int i){return T.w.at(d>0?i:L-1-i);};if(at(0)||at(L-1))return false;int i=1;while(i+1<L&&!at(i))i++;if(i==1||i>3)return false;for(;i+1<L;i++)if(!at(i))return false;return true;}
  bool excluded(int v,int t,int k1,int k2)const{ if(T.two.empty())return false; int L=T.L,R=T.sz[T.side[v]];
    vector<int> par(T.n,-1);par[v]=t&1;if(k1>=0&&T.w.at(0))par[0]=k1&1;if(k2>=0&&T.w.at(L-1))par[L-1]=k2&1;
    if(t==0||t==R-1){vector<pair<int,int>>f;bool last=t!=0;forced(v,last,k1,1,f);forced(v,last,k2,-1,f);for(auto&x:f){int s=T.sz[T.side[x.first]];int p=last?s-1-x.second:x.second;par[x.first]=p&1;} if(shapeB0(v))return false;}
    int sum=0;for(int x:T.two){if(par[x]<0)return false;sum^=par[x];}return sum!=target;}
};
struct Rng{u64 s;Rng(u64 x):s(x*0x9E3779B97F4A7C15ull+1){}u64 operator()(){s^=s<<13;s^=s>>7;s^=s<<17;return s*0x2545F4914F6CDD1Dull;}int below(int k){return (operator()()>>33)%k;}};
// Sum by sum search from the definition. allowed[node] = mask of places. Random order; node limit; complete when limit not reached.
struct Search{ const Tree&T; vector<u32> allow; int p[64]; int slot[2][64]; u64 used; long steps,limit; bool hit; Rng&rng; function<bool(const int*)> cb; int lo,hi;bool rnd;
  Search(const Tree&t,Rng&r):T(t),rng(r){allow.assign(T.n,0);for(int i=0;i<T.n;i++)allow[i]=wishmask(T.sz[T.side[i]],-1);}
  bool put(int x,int q){ if(!(allow[x]>>q&1))return false; int sd=T.side[x]; if(slot[sd][q]>=0)return false; u64 add=0;for(int y:T.nb[x])if(p[y]>=0){int k=q+p[y];if(((used|add)>>k)&1)return false;add|=1ull<<k;} used|=add;p[x]=q;slot[sd][q]=x;return true;}
  void unput(int x,u64 u){slot[T.side[x]][p[x]]=-1;p[x]=-1;used=u;}
  bool rec(int left){ // returns true to stop
    if(++steps>limit){hit=true;return true;} 
    int n=T.n; u64 full=(1ull<<(n-1))-1; if(used==full){if(left==0)return cb(p);}
    if(left==0)return false;
    u64 fr=full&~used; int s1=__builtin_ctzll(fr),s2=63-__builtin_clzll(fr); int s=(s1<=n-2-s2)?s1:s2;
    int a=T.sz[0],b=T.sz[1]; struct C{int x,q,y,r;};static thread_local vector<C> pool; size_t base=pool.size();
    for(int i=max(0,s-b+1);i<=min(s,a-1);i++){int j=s-i;int A=slot[0][i],B=slot[1][j]; if(A>=0&&B>=0)continue;
      if(A>=0){for(int y:T.nb[A])if(p[y]<0)pool.push_back({y,j,-1,0});} else if(B>=0){for(int y:T.nb[B])if(p[y]<0)pool.push_back({y,i,-1,0});}
      else for(auto&e:T.edges)if(p[e[0]]<0&&p[e[1]]<0)pool.push_back({e[0],i,e[1],j});}
    size_t end=pool.size(); if(rnd){for(size_t i=end;i>base+1;i--)swap(pool[i-1],pool[base+rng.below(i-base)]);
      stable_sort(pool.begin()+base,pool.begin()+end,[](const C&x,const C&y){return (x.y<0)>(y.y<0);});}
    bool stop=false; for(size_t i=base;i<end&&!stop;i++){C c=pool[i];u64 u=used;if(!put(c.x,c.q))continue; if(c.y>=0){u64 u2=used;if(put(c.y,c.r)){stop=rec(left-2);unput(c.y,u2);}} else stop=rec(left-1); unput(c.x,u);}
    pool.resize(base);return stop;}
  // fix: list of (node,place). returns 1 found/stopped by cb, 0 exhausted, -1 limit
  int run(vector<pair<int,int>> fix,long lim,bool random,function<bool(const int*)> f){cb=f;rnd=random;steps=0;limit=lim;hit=false;used=0;fill(p,p+64,-1);memset(slot,-1,sizeof slot);int left=T.n;for(auto&x:fix){if(!put(x.first,x.second))return 0;left--;}bool s=rec(left);return hit?-1:(s?1:0);}
};
