// Reader B's check of the hole lemmas. No tree list: it builds every labelled holed tree straight from
// the two sets (numbers allowed, lengths to be used), one edge per length, keeping a forest.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <functional>
#include <numeric>
#include <set>
#include <string>
#include <vector>
using namespace std;
typedef vector<pair<int,int>> E;
static long long bad=0;
#define FAIL(msg) do{ if(bad++<10) printf("FAIL %s (line %d)\n",msg,__LINE__);}while(0)

// all trees whose node numbers are S and whose edge lengths are D, each once
static void trees(const vector<int>&S,const vector<int>&D,const function<bool(const E&)>&f){
  if(S.size()!=D.size()+1){FAIL("count");return;}
  vector<char> in(64,0); for(int x:S) in[x]=1;
  vector<int> par(64); iota(par.begin(),par.end(),0);
  E ed; bool go=true;
  function<void(int)> rec=[&](int i){
    if(!go) return;
    if(i<0){go=f(ed);return;}
    int d=D[i];
    for(int x:S){ int y=x+d; if(y>=64||!in[y]) continue;
      int a=x,b=y; while(par[a]!=a)a=par[a]; while(par[b]!=b)b=par[b];
      if(a==b) continue;
      par[a]=b; ed.push_back({x,y}); rec(i-1); ed.pop_back(); par[a]=a;
      if(!go) return; }
  };
  rec((int)D.size()-1);
}
// E is a tree on exactly the numbers 0..N-1 with lengths 1..N-1
static bool graceful(const E&e,int N){
  if((int)e.size()!=N-1) return false;
  vector<int> par(N); iota(par.begin(),par.end(),0); vector<char> len(N,0);
  for(auto&q:e){ int x=q.first,y=q.second; if(x<0||y<0||x>=N||y>=N) return false;
    int d=abs(x-y); if(d==0||len[d]) return false; len[d]=1;
    while(par[x]!=x)x=par[x]; while(par[y]!=y)y=par[y]; if(x==y) return false; par[x]=y; }
  return true;   // N-1 edges, no cycle: connected on N nodes
}
struct Hole{int k,c,s,t; bool has(int z)const{int d=(z-c)*s; return d>0&&d%k==0&&d/k<=t;}
  bool len(int d)const{return d%k==0&&d/k<=t;} bool fits(int N)const{int far=c+s*k*t; return c>=0&&c<N&&far>=0&&far<N;}};
static void sets(int N,const vector<Hole>&h,vector<int>&S,vector<int>&D){
  S.clear();D.clear();
  for(int z=0;z<N;z++){bool o=0; for(auto&q:h) o|=q.has(z); if(!o) S.push_back(z);}
  for(int d=1;d<N;d++){bool o=0; for(auto&q:h) o|=q.len(d); if(!o) D.push_back(d);}
}
static bool disjoint(const Hole&a,const Hole&b){ // numbers, lengths, and neither joint inside the other hole
  for(int x=1;x<=a.t;x++){ if(b.len(a.k*x)) return false; if(b.has(a.c+a.s*a.k*x)) return false; }
  return !a.has(b.c)&&!b.has(a.c);
}
static vector<vector<E>> G; // G[t]: every graceful labelled tree with t edges

// rooted shape of a tree given by edges, from root number r
static string shape(const E&e,int r,int from){
  vector<string> ch; for(auto&q:e){ int o=q.first==r?q.second:q.second==r?q.first:-1; if(o>=0&&o!=from) ch.push_back(shape(e,o,r)); }
  sort(ch.begin(),ch.end()); string s="("; for(auto&x:ch) s+=x; return s+")";
}

int main(){
  const int PMAX=8, TFILL=6, TMAX=8;
  G.resize(TMAX+1);
  for(int t=0;t<=TMAX;t++){vector<int>S,D; sets(t+1,{},S,D); trees(S,D,[&](const E&e){ if(t<=TFILL) G[t].push_back(e); return true;});}
  // alpha rooted shapes with the root next to the gap
  vector<set<string>> alpha(PMAX+2);
  for(int p=1;p<=PMAX+1;p++){vector<int>S,D; sets(p+1,{},S,D); trees(S,D,[&](const E&e){
      for(int g=0;g<p;g++){bool all=1; for(auto&q:e) all&=(q.first<=g&&q.second>g); if(all){alpha[p].insert(shape(e,g,-1)); alpha[p].insert(shape(e,g+1,-1));}}
      return true;});}
  // 1. Lemma H, the sizes, and H2
  long long holed=0,whole=0,low=0,h2=0,starlike=0,notalpha=0; vector<int> cross_t(TMAX+1,0);
  for(int p=1;p<=PMAX;p++) for(int t=1;t<=TMAX;t++) for(int k=1;k*t<=p+t;k++) for(int c=0;c<=p+t;c++) for(int s:{1,-1}){
    Hole h{k,c,s,t}; int N=p+t+1; if(!h.fits(N)) continue;
    vector<int>S,D; sets(N,{h},S,D); long long here=0;
    trees(S,D,[&](const E&e){
      holed++; here++;
      if(k==1){ bool cross=1; for(auto&q:e){ int x=q.first,y=q.second;
            auto below=[&](int z){return s==1? z<=c : z<c;}; cross&=(below(x)!=below(y)); }
        if(p<=t+1){low++; if(!cross) FAIL("k=1, p<=t+1, an edge does not cross");}
        if(p==t+2 && !cross) cross_t[t]=1; }
      else if(p<=t+1){ starlike++; if(!alpha[p].count(shape(e,c,-1))) notalpha++; }
      // fill
      if(t<=TFILL && (p<=5 || here%7==1)) for(auto&g:G[t]){ E w=e; for(auto&q:g) w.push_back({c+s*k*q.first,c+s*k*q.second}); whole++; if(!graceful(w,N)) FAIL("filled tree"); }
      // H2: T' holed, t2 edges left, w on 0
      if(p<=4 && t<=5 && here%3==1) for(int t2=1;t2<=t;t2++){ int a=t-t2; // T' has a edges
          for(int k2=1;k2*t2<=a+t2;k2++) for(int c2=0;c2<=t;c2++) for(int s2:{1,-1}){ Hole g{k2,c2,s2,t2}; if(!g.fits(t+1)||g.has(0)) continue;
            vector<int>S2,D2; sets(t+1,{g},S2,D2);
            trees(S2,D2,[&](const E&f){ E w=e; for(auto&q:f) w.push_back({c+s*k*q.first,c+s*k*q.second});
              Hole r{k*k2,c+s*k*c2,s*s2,t2}; if(!r.fits(N)) FAIL("H2 hole outside");
              vector<int>S3,D3; sets(N,{r},S3,D3); set<int> got,ls; for(auto&q:w){got.insert(q.first);got.insert(q.second);ls.insert(abs(q.first-q.second));}
              if(w.empty()) got.insert(c);
              if(vector<int>(got.begin(),got.end())!=S3 || vector<int>(ls.begin(),ls.end())!=D3 || w.size()!=D3.size()) FAIL("H2 sets");
              h2++; return true; }); } }
      return true; });
  }
  printf("one hole: p<=%d t<=%d holed=%lld filled=%lld  k=1,p<=t+1: %lld  H2=%lld\n",PMAX,TMAX,holed,whole,low,h2);
  printf("p=t+2 with an edge not crossing, t:"); for(int t=1;t<=TMAX-2;t++) if(cross_t[t]) printf(" %d",t); printf("\n");
  printf("k>=2 and p<=t+1: %lld labellings, of which (tree,w) with no alpha labelling putting w next to the gap: %lld\n",starlike,notalpha);
  // the star with k=2, p=t
  for(int t=1;t<=20;t++){ E e; for(int i=0;i<t;i++) e.push_back({0,2*i+1}); vector<int>S,D; sets(2*t+1,{Hole{2,0,1,t}},S,D);
    for(int i=0;i<t;i++) if(S[i+1]!=2*i+1||D[i]!=2*i+1) FAIL("star"); }
  // the double star at p=t+2
  for(int t=1;t<=20;t++){ E e={{0,t+1}}; for(int i=0;i<=t;i++) e.push_back({i,2*t+2}); vector<int>S,D; sets(2*t+3,{Hole{1,t+1,1,t}},S,D);
    set<int> got,ls; for(auto&q:e){got.insert(q.first);got.insert(q.second);ls.insert(q.second-q.first);}
    if(vector<int>(got.begin(),got.end())!=S||vector<int>(ls.begin(),ls.end())!=D||ls.size()!=e.size()) FAIL("double star"); }
  // 2. two holes, by trees
  long long two=0,twof=0; for(int t1=1;t1<=3;t1++) for(int t2=t1;t2<=3;t2++){
    int minp=-1; for(int p=1;p<=8;p++){ int N=p+t1+t2+1; long long found=0;
      for(int k1=1;k1*t1<N;k1++) for(int k2=1;k2*t2<N;k2++) for(int c1=0;c1<N;c1++) for(int c2=0;c2<N;c2++) for(int s1:{1,-1}) for(int s2:{1,-1}){
        Hole a{k1,c1,s1,t1},b{k2,c2,s2,t2}; if(!a.fits(N)||!b.fits(N)||!disjoint(a,b)) continue;
        vector<int>S,D; sets(N,{a,b},S,D); long long here=0;
        trees(S,D,[&](const E&e){ found++; two++; if(here++%11==0) for(auto&g:G[t1]) for(auto&f:G[t2]){ E w=e;
              for(auto&q:g) w.push_back({c1+s1*k1*q.first,c1+s1*k1*q.second}); for(auto&q:f) w.push_back({c2+s2*k2*q.first,c2+s2*k2*q.second});
              twof++; if(!graceful(w,N)) FAIL("two filled"); }
            return here<2000; });   // at most 2000 per case: existence is what matters
      }
      if(found && minp<0) minp=p; }
    printf("two holes (%d,%d): smallest p with one = %d, bound %d\n",t1,t2,minp,t1*t2-max(t1,t2));
    if(minp>=0 && minp<t1*t2-max(t1,t2)) FAIL("below bound");
  }
  printf("two holes: labellings seen=%lld filled=%lld\n",two,twof);
  // 3. arithmetic
  for(int t1=1;t1<=60;t1++) for(int t2=1;t2<=60;t2++){ int best=1<<30;
    for(int k1=1;k1<=130;k1++) for(int k2=1;k2<=130;k2++){ int g=gcd(k1,k2),a=k1/g,b=k2/g; if(!(b>t1||a>t2)) continue;
      int p=max(k1*t1,k2*t2)-t1-t2; best=min(best,p); }
    if(max(0,best)!=t1*t2-max(t1,t2)) FAIL("arithmetic"); }
  // j holes of t edges: smallest longest length minus jt
  for(int j=2;j<=4;j++) for(int t=1;t<=7;t++){ int top=t*(t+j-1); bool under=false; // is there a set of j stretches with p < t(t-1)?
    vector<int> ks; function<void(int)> rec=[&](int from){ if((int)ks.size()==j){ if(ks.back()*t-j*t < t*(t-1)) under=true; return; }
      for(int k=from;k*t<=top+t && !under;k++){ bool ok=1; for(int q:ks){ int g=gcd(k,q); ok&=(k/g>t||q/g>t);} if(ok){ks.push_back(k);rec(k+1);ks.pop_back();} } };
    rec(1); if(under) FAIL("j holes"); }
  printf("arithmetic: two holes t<=60; j=2,3,4 holes t<=7\n");
  printf(bad?"FAILURES %lld\n":"no failure\n",bad); return bad!=0;
}
