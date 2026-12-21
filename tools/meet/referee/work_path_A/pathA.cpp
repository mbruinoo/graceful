// Referee path_A. Own code; everything is tested from the bare definition
// "after the insert the bracket lengths are 1..M-1, each once"; the sorted-gap rule is never used.
//   pathA law M            path law + steps (2),1,3,4 of the argument, every graceful line on M dots, every dot
//   pathA inherit M        every move (1 leaf, or any 2 leaves on old dots) ending in a graceful line on M dots
//   pathA live N           every live line below every graceful line on N dots: depth bound, class A and class T
//   pathA wait N           per tree on N dots: least possible max number of waiting dots, against pathwidth
//   pathA common SEED CNT    annealed lines of 14 to 40 dots with a gap under every bracket
//   pathA rnd SEED CNT M   random big lines: grown by random moves (all moves at each step checked), and annealed
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef vector<pair<int,int>> Br;            // brackets (a<b), slots 0..m-1
typedef unsigned long long U;
static bool special(const Br&B,int m,int v){
  if(v==0||v==m-1) return true;
  int a1=-1; for(auto&e:B) if(e.second-e.first==1) a1=e.first;
  if(v!=a1&&v!=a1+1) return false;
  for(auto&e:B) if(!(e.first<=a1&&e.second>=a1+1)) return false;   // a common gap has to be this one
  return true;
}
static Br ins(const Br&B,int g,int v){        // new dot on slot g, hung on old slot v
  Br C; C.reserve(B.size()+1);
  for(auto e:B){ if(e.first>=g)e.first++; if(e.second>=g)e.second++; C.push_back(e);} 
  int w=v>=g?v+1:v; C.push_back({min(g,w),max(g,w)}); return C;
}
// gaps where a leaf on v keeps the line graceful
static vector<int> fits(const Br&B,int m,int v){
  vector<int> r; vector<char> s(m+2);
  for(int g=0;g<=m;g++){ fill(s.begin(),s.end(),0); bool ok=true;
    for(auto&e:B){int l=e.second-e.first+(e.first<g&&e.second>=g); if(s[l]){ok=false;break;} s[l]=1;}
    if(!ok) continue; int w=v>=g?v+1:v; int l=abs(w-g); if(!s[l]) r.push_back(g);} 
  return r;
}
static int depth(const Br&B,int m,int v,int lim){
  if(!lim) return 0; int best=0;
  for(int g:fits(B,m,v)){ best=max(best,1+depth(ins(B,g,v),m+1,g,lim-1)); if(best==lim) break;} 
  return best;
}
struct Law{ long long lines=0,dots=0,sp=0,h[4]={0,0,0,0},bad=0,step=0; void add(const Law&o){lines+=o.lines;dots+=o.dots;sp+=o.sp;for(int i=0;i<4;i++)h[i]+=o.h[i];bad+=o.bad;step+=o.step;} };
static void show(const Br&B){ for(auto&e:B) printf("%d-%d ",e.first,e.second); }
static void law(const Br&B,int m,Law&L,int lim){
  L.lines++;
  for(int v=0;v<m;v++){ L.dots++;
    if(special(B,m,v)){ L.sp++; if(depth(B,m,v,lim)<lim){L.bad++; 
      #pragma omp critical
      {printf("BAD special %d: ",v);show(B);puts("");}} continue; }
    int best=0;
    for(int g:fits(B,m,v)){ Br C=ins(B,g,v); int c=g,w=v>=g?v+1:v; best=max(best,1);
      if(special(C,m+1,c)) L.step++;                               // (2)
      for(int h:fits(C,m+1,c)){ best=max(best,2);
        bool btw=h>min(c,w)&&h<=max(c,w); if(!btw) L.step++;       // Step 1
        Br D=ins(C,h,c); int cc=c>=h?c+1:c; int DD=abs(cc-h); if(DD<2) L.step++;   // (4)
        // (3): shorter than DD with an end strictly between c and e stays there
        int lo=min(cc,h),hi=max(cc,h);
        for(auto&e:D) if(e.second-e.first<DD){ bool i1=e.first>lo&&e.first<hi,i2=e.second>lo&&e.second<hi; if(i1!=i2) L.step++; }
        if(!fits(D,m+2,h).empty()) best=3; } }
    L.h[best]++;
    if(best>2){ L.bad++;
      #pragma omp critical
      {printf("BAD buried %d: ",v);show(B);puts("");} }
  }
}
// all graceful lines: longest first, union-find by component masks
template<class F> static void rec(int m,int l,Br&B,array<int,20>&c,F&f){
  if(l==0){f(B);return;}
  for(int a=0;a+l<m;a++){ int x=c[a],y=c[a+l]; if(x==y) continue; array<int,20> d=c; for(int i=0;i<m;i++) if(d[i]==y) d[i]=x;
    B.push_back({a,a+l}); rec(m,l-1,B,d,f); B.pop_back(); }
}
template<class F> static void all(int m,F f){        // f(line, thread)
  vector<pair<Br,array<int,20>>> st; int cut=max(0,m-1-4);
  function<void(int,Br&,array<int,20>&)> pre=[&](int l,Br&B,array<int,20>&c){ if(l==cut){st.push_back({B,c});return;}
    for(int a=0;a+l<m;a++){int x=c[a],y=c[a+l]; if(x==y)continue; auto d=c; for(int i=0;i<m;i++) if(d[i]==y)d[i]=x; B.push_back({a,a+l}); pre(l-1,B,d); B.pop_back();} };
  Br B; array<int,20> c; for(int i=0;i<20;i++)c[i]=i; pre(m-1,B,c);
  #pragma omp parallel for schedule(dynamic,1)
  for(size_t i=0;i<st.size();i++){ int t=omp_get_thread_num(); auto g=[&](const Br&X){f(X,t);}; Br X=st[i].first; auto d=st[i].second; rec(m,cut,X,d,g);} 
}
// ---- sub-lines of a fixed final line, as masks of its dots
struct Sub{ int n; const Br&B; vector<int> adj; Sub(int n,const Br&B):n(n),B(B),adj(n,0){for(auto&e:B){adj[e.first]|=1<<e.second;adj[e.second]|=1<<e.first;}}
  bool graceful(int S)const{ int seen=0; for(auto&e:B) if((S>>e.first&1)&&(S>>e.second&1)){ int l=__builtin_popcount(S>>(e.first+1)&((1<<(e.second-e.first))-1)); if(seen>>l&1) return false; seen|=1<<l;} return true; }
  int spec(int S)const{ int r=(S&-S)|(1<<(31-__builtin_clz(S))); int a=-1,b=-1; 
    for(auto&e:B) if((S>>e.first&1)&&(S>>e.second&1)&&__builtin_popcount(S>>(e.first+1)&((1<<(e.second-e.first))-1))==1){a=e.first;b=e.second;}
    for(auto&e:B) if((S>>e.first&1)&&(S>>e.second&1)&&!(e.first<=a&&e.second>=b)) return r;
    return r|1<<a|1<<b; }
  int leaves(int S)const{int r=0; for(int i=0;i<n;i++) if(S>>i&1&&__builtin_popcount(adj[i]&S)==1) r|=1<<i; return r;}
  int dep(int v,int from)const{int d=0; for(int x=adj[v]&~(1<<from);x;x&=x-1) d=max(d,dep(__builtin_ctz(x),v)); return d+1;}
  int waiting(int S)const{int w=0; for(int i=0;i<n;i++) if(S>>i&1&&(adj[i]&~S)) w++; return w;}
  template<class F> void preds(int S,bool pairs,F f)const{ int L=leaves(S);
    for(int i=0;i<n;i++) if(L>>i&1){ if(__builtin_popcount(S)>2&&graceful(S&~(1<<i))) f(S&~(1<<i),1<<i);
      if(pairs&&__builtin_popcount(S)>3) for(int j=i+1;j<n;j++) if(L>>j&1){int Q=S&~(1<<i)&~(1<<j); if(graceful(Q)) f(Q,1<<i|1<<j);} } }
};
static int pwbrute(int n,const vector<int>&adj){ vector<signed char> b(1<<n,0); for(int S=1;S<1<<n;S++){int w=0;for(int v=0;v<n;v++)if(S>>v&1&&(adj[v]&~S))w++; int m=99; for(int v=0;v<n;v++)if(S>>v&1)m=min<int>(m,b[S&~(1<<v)]); b[S]=max(w,m);} return b[(1<<n)-1]; }
static string canon(int v,int p,const vector<int>&adj){vector<string>k; for(int x=adj[v];x;x&=x-1){int u=__builtin_ctz(x); if(u!=p)k.push_back(canon(u,v,adj));} sort(k.begin(),k.end()); string s="("; for(auto&t:k)s+=t; return s+")";}
static string canT(int n,const vector<int>&adj){string b; for(int v=0;v<n;v++){string s=canon(v,-1,adj); if(b.empty()||s<b)b=s;} return b;}
// ---- big lines
static bool grace(const Br&B,int m){vector<char>s(m+1);for(auto&e:B){int l=e.second-e.first;if(s[l])return false;s[l]=1;}return true;}
struct Mv{int k,g1,v1,g2,v2;};                 // final slots of new dots g1<g2, parents given by OLD slot
static Br ap(const Br&B,const Mv&q){auto f=[&](int s){ if(s>=q.g1)s++; if(q.k==2&&s>=q.g2)s++; return s;}; Br C; for(auto&e:B)C.push_back({f(e.first),f(e.second)}); int a=f(q.v1);C.push_back({min(a,q.g1),max(a,q.g1)}); if(q.k==2){a=f(q.v2);C.push_back({min(a,q.g2),max(a,q.g2)});} return C;}
static vector<Mv> moves(const Br&B,int m,bool pairs){ vector<Mv> R; for(int v=0;v<m;v++)for(int g:fits(B,m,v))R.push_back({1,g,v,0,0});
  if(!pairs)return R; int M=m+2; vector<char>s(M+1);
  for(int g1=0;g1<M;g1++)for(int g2=g1+1;g2<M;g2++){ vector<int> of(M,-1); int k=0; vector<int> to(m); for(int i=0;i<M;i++)if(i!=g1&&i!=g2){to[k]=i;of[i]=k++;}
    fill(s.begin(),s.end(),0); bool ok=true; for(auto&e:B){int l=to[e.second]-to[e.first]; if(s[l]){ok=false;break;} s[l]=1;} if(!ok)continue;
    int p[2],c=0; for(int l=1;l<M;l++)if(!s[l])p[c++]=l;
    for(int t=0;t<2;t++)for(int x:{g1-p[t],g1+p[t]})for(int y:{g2-p[1-t],g2+p[1-t]}) if(x>=0&&x<M&&y>=0&&y<M&&of[x]>=0&&of[y]>=0) R.push_back({2,g1,of[x],g2,of[y]}); }
  return R; }
static long long inhBad=0,inhCnt=0;
static void inhCheck(const Br&B,int m,const Mv&q){ Br C=ap(B,q); int M=m+q.k; if(!grace(C,M)){puts("generator error");exit(1);} auto f=[&](int s){ if(s>=q.g1)s++; if(q.k==2&&s>=q.g2)s++; return s;};
  inhCnt++; bool bad=false; for(int v=0;v<m;v++) if(special(C,M,f(v))&&!special(B,m,v))bad=true; if(special(C,M,q.g1)&&!special(B,m,q.v1))bad=true; if(q.k==2&&special(C,M,q.g2)&&!special(B,m,q.v2))bad=true;
  if(bad){inhBad++;printf("BAD inherit ");show(B);printf("| %d %d %d %d %d\n",q.k,q.g1,q.v1,q.g2,q.v2);} }
static Br anneal(int m,mt19937&R,int g=0){ // g>0: every bracket passes over gap g
  auto pick=[&](int l){ if(!g) return (int)(R()%(m-l)); int lo=max(0,g-l),hi=min(g-1,m-1-l); return lo+(int)(R()%(hi-lo+1)); };
  // one bracket per length, minimise number of pieces
  vector<int>p(m); for(int l=1;l<m;l++)p[l]=pick(l); auto cost=[&](){vector<int>u(m);iota(u.begin(),u.end(),0);function<int(int)>f=[&](int x){return u[x]==x?x:u[x]=f(u[x]);};int c=m;for(int l=1;l<m;l++){int a=f(p[l]),b=f(p[l]+l);if(a!=b){u[a]=b;c--;}}return c-1;};
  int c=cost(); for(long it=0;c&&it<4000000;it++){int l=1+R()%(m-1),o=p[l];p[l]=pick(l);int d=cost();if(d<=c||(R()%1000)<8)c=d;else p[l]=o;} Br B; if(c)return B; for(int l=1;l<m;l++)B.push_back({p[l],p[l]+l}); return B; }
int main(int ac,char**av){ string md=av[1]; int M=atoi(av[2]); int T=omp_get_max_threads();
  if(md=="law"){ vector<Law>L(T); all(M,[&](const Br&B,int t){law(B,M,L[t],5);}); Law s;for(auto&x:L)s.add(x);
    printf("law m=%d lines %lld dots %lld special %lld buried with longest path 0/1/2/3+: %lld %lld %lld %lld exceptions %lld step failures %lld\n",M,s.lines,s.dots,s.sp,s.h[0],s.h[1],s.h[2],s.h[3],s.bad,s.step); }
  if(md=="inherit"){ vector<array<long long,3>>c(T,{0,0,0}); all(M,[&](const Br&B,int t){ Sub s(M,B); int F=(1<<M)-1,sp=s.spec(F);
      s.preds(F,true,[&](int S,int nw){ c[t][__builtin_popcount(nw)-1]++; int q=s.spec(S); bool bad=(sp&S&~q)!=0; for(int x=nw&sp;x;x&=x-1) if(!(s.adj[__builtin_ctz(x)]&q))bad=true; if(bad){c[t][2]++;
        #pragma omp critical
        {printf("BAD ");show(B);printf("| old mask %d\n",S);} } }); });
    long long a=0,b=0,d=0;for(auto&x:c)a+=x[0],b+=x[1],d+=x[2]; printf("inherit final m=%d single moves %lld pair moves %lld exceptions %lld\n",M,a,b,d); }
  if(md=="live") for(int pairs=0;pairs<2;pairs++){ vector<vector<int>>mx(T,vector<int>(M+1,0)); vector<array<long long,2>>c(T,{0,0});
    all(M,[&](const Br&B,int t){ Sub s(M,B); set<int>seen; vector<int>q{(1<<M)-1}; while(q.size()){int S=q.back();q.pop_back(); s.preds(S,pairs,[&](int Q,int){if(seen.insert(Q).second)q.push_back(Q);});}
      for(int S:seen){int r=M-__builtin_popcount(S),bu=S&~s.spec(S),h=0; for(int v=0;v<M;v++)if(bu>>v&1)for(int x=s.adj[v]&~S;x;x&=x-1)h=max(h,s.dep(__builtin_ctz(x),v)); c[t][0]++; mx[t][r]=max(mx[t][r],h); if(pairs?4*h>3*r+2:3*h>2*r+2)c[t][1]++; } });
    long long a=0,b=0; for(auto&x:c)a+=x[0],b+=x[1]; printf("live n=%d class %s lines %lld exceptions %lld; r: deepest seen/bound:",M,pairs?"A":"T",a,b); for(int r=1;r<=M-2;r++){int k=0;for(auto&x:mx)k=max(k,x[r]);printf(" %d:%d/%d",r,k,min(r,pairs?(3*r+2)/4:(2*r+2)/3));} puts(""); }
  if(md=="wait") for(int pairs=0;pairs<2;pairs++){ vector<map<string,int>>b(T); all(M,[&](const Br&B,int t){ Sub s(M,B); map<int,int,greater<int>>dummy; vector<unordered_map<int,int>>lay(M+1); lay[M][(1<<M)-1]=0; int best=99;
      for(int k=M;k>=2;k--)for(auto&kv:lay[k]){int S=kv.first,w=max(kv.second,s.waiting(S)); if(k==2){best=min(best,w);continue;} s.preds(S,pairs,[&](int Q,int){int z=__builtin_popcount(Q);auto it=lay[z].find(Q); if(it==lay[z].end())lay[z][Q]=w; else it->second=min(it->second,w);});}
      string c=canT(M,s.adj); auto it=b[t].find(c); if(it==b[t].end())b[t][c]=best; else it->second=min(it->second,best); });
    map<string,int>a; for(auto&x:b)for(auto&kv:x){auto it=a.find(kv.first); if(it==a.end())a[kv.first]=kv.second; else it->second=min(it->second,kv.second);}
    map<pair<int,int>,int>tab; map<pair<int,int>,string>ex; for(auto&kv:a){ vector<int>adj(M,0),st;int n=0; for(char ch:kv.first){if(ch=='('){if(st.size()){adj[st.back()]|=1<<n;adj[n]|=1<<st.back();}st.push_back(n++);}else st.pop_back();} pair<int,int>k{pwbrute(M,adj),kv.second}; tab[k]++; ex[k]=kv.first; }
    printf("wait n=%d class %s trees %zu:",M,pairs?"A":"T",a.size()); for(auto&x:tab)printf(" [pw %d wait %d: %d trees, e.g. %s]",x.first.first,x.first.second,x.second,ex[x.first].c_str()); puts(""); }
  if(md=="common"){ int cnt=atoi(av[3]),got=0; mt19937 R(M); Law A;
    for(int i=0;i<cnt;i++){ int m=14+R()%27,g=1+R()%(m-1); Br B=anneal(m,R,g); if(B.empty())continue; got++; law(B,m,A,6); if(m<=26)for(auto&q:moves(B,m,true))inhCheck(B,m,q); }
    printf("common-gap lines %d of %d dots %lld special %lld buried 0/1/2/3+: %lld %lld %lld %lld exceptions %lld step failures %lld; moves %lld inheritance exceptions %lld\n",got,cnt,A.dots,A.sp,A.h[0],A.h[1],A.h[2],A.h[3],A.bad,A.step,inhCnt,inhBad); }
  if(md=="rnd"){ int cnt=atoi(av[3]),top=atoi(av[4]); mt19937 R(M); Law L,A; int an=0; long long spineBad=0,burLong=0;
    for(int i=0;i<cnt;i++){ Br B{{0,1}}; int m=2; vector<int> lab{0,1}; vector<int> par{-1,0}; vector<char> ever{1,1}; // labels by slot
      while(m<top){ bool pr=m<=40||R()%6==0; auto mv=moves(B,m,pr); for(auto&q:mv)inhCheck(B,m,q); if(mv.empty())break; vector<Mv> two; for(auto&q:mv)if(q.k==2)two.push_back(q); vector<Mv> one; for(auto&q:mv)if(q.k==1&&q.g1>0&&q.g1<m)one.push_back(q);
        Mv q= (two.size()&&R()%2)?two[R()%two.size()]:(one.size()&&R()%5)?one[R()%one.size()]:mv[R()%mv.size()];
        int id=par.size(); par.push_back(lab[q.v1]); if(q.k==2)par.push_back(lab[q.v2]); lab.insert(lab.begin()+q.g1,id); if(q.k==2)lab.insert(lab.begin()+q.g2,id+1);
        B=ap(B,q); m+=q.k; ever.resize(par.size(),0); for(int v=0;v<m;v++)if(special(B,m,v)){ if(!ever[lab[v]]&&lab[v]<id)spineBad++; ever[lab[v]]=1; }
        if(m%7==0||m>=top)law(B,m,L,6); }
      for(size_t x=2;x<par.size();x++) if(ever[x]&&!ever[par[x]])spineBad++; }
    for(int i=0;i<cnt*5;i++){ int m=14+R()%27; Br B=anneal(m,R); if(B.empty())continue; an++; law(B,m,A,6); if(m<=26) for(auto&q:moves(B,m,true))inhCheck(B,m,q); }
    for(auto*x:{&L,&A}) printf("%s lines %lld dots %lld special %lld buried 0/1/2/3+: %lld %lld %lld %lld exceptions %lld step failures %lld\n",x==&L?"grown":"annealed",x->lines,x->dots,x->sp,x->h[0],x->h[1],x->h[2],x->h[3],x->bad,x->step);
    printf("moves checked %lld inheritance exceptions %lld; spine exceptions %lld\n",inhCnt,inhBad,spineBad); }
}
