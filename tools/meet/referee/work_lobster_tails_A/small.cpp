// (c): for every tail word (both reading directions), p<=2, q>=4, not excluded: search a labelling; test it from the definition.
// a quick search only: what is left ("OPEN") goes to rest.cpp, which cuts first.
// usage: small n1 n2 QMAX(0=all) SAMPLE(0=all) threads
#include "common.h"
#include <thread>
#include <atomic>
#include <mutex>
struct Solver{ const Tree&T; int n; vector<int> pl; u64 occ[2]; vector<char> used; mt19937&rng; long lim,cnt; int left; int D=99;
 Solver(const Tree&t,mt19937&r):T(t),n(t.n),rng(r){}
 // place v at x; returns false if clash; log marks
 bool put(int v,int x,int t,vector<int>&mk){ pl[v]=x; occ[T.side[v]]|=1ull<<x; left--; for(int u:T.nb[v]) if(pl[u]>=0){int s=x+pl[u]; if(s<t||s>n-2||used[s]) {return false;} used[s]=1; mk.push_back(s);} return true;}
 void unput(int v,vector<int>&mk){ occ[T.side[v]]&=~(1ull<<pl[v]); pl[v]=-1; left++; for(int s:mk) used[s]=0; mk.clear(); }
 bool rec(int t){ while(t<n-1&&used[t]) t++; if(t==n-1) return left==0; if(++cnt>lim) return false;
  int a0=__builtin_ctzll(~occ[0]), b0=__builtin_ctzll(~occ[1]);
  if(a0<T.S[0]&&a0+T.S[1]-1<t) return false; if(b0<T.S[1]&&b0+T.S[0]-1<t) return false;
  struct C{int v,x,u,y; int key;}; vector<C> c;
  for(int x=0;x<n;x++) if(pl[x]>=0) for(int y:T.nb[x]) if(pl[y]<0){ int z=t-pl[x]; if(z<0||z>=T.S[T.side[y]]||(occ[T.side[y]]>>z&1)||z>(T.side[y]?b0:a0)+D) continue; c.push_back({y,z,-1,0,(int)(rng()%100)}); }
  for(auto&e:T.ed) if(pl[e[0]]<0&&pl[e[1]]<0){ int A=T.side[e[0]]==0?e[0]:e[1],B=e[0]^e[1]^A; 
    for(int i=a0;i<T.S[0]&&t-i>=b0;i++) if(!(occ[0]>>i&1)&&t-i<T.S[1]&&!(occ[1]>>(t-i)&1)&&i<=a0+D&&t-i<=b0+D){ bool near=false; for(int z:{A,B}) for(int u:T.nb[z]) if(pl[u]>=0) near=true; for(int z:{A,B}) for(int u:T.nb[z]) for(int r:T.nb[u]) if(pl[r]>=0) near=true;
      c.push_back({A,i,B,t-i,(near?60:130)+(int)(rng()%100)}); } }
  sort(c.begin(),c.end(),[](const C&a,const C&b){return a.key<b.key;}); if(c.size()>12) c.resize(12);
  for(auto&k:c){ vector<int> m1,m2; bool ok=put(k.v,k.x,t,m1);
    if(ok&&k.u>=0){ if(put(k.u,k.y,t,m2)&&rec(t+1)) return true; unput(k.u,m2); }
    else if(ok&&rec(t+1)) return true;
    unput(k.v,m1); if(cnt>lim) return false; }
  return false; }
 bool run(int p,int q,long lim_,int tries){ assert(T.S[0]<=63&&T.S[1]<=63);
  for(int i=0;i<tries;i++){ pl.assign(n,-1); occ[0]=occ[1]=0; used.assign(n,0); left=n; cnt=0; lim=lim_; {static const int q_[]={6,8,99,7,10,99}; D=q_[i%6];} vector<int> m; if(!put(T.sp[0],p,0,m)||!put(T.sp.back(),q,0,m)) return false; if(rec(0)) return true; } return false; }
};
int main(int c,char**v){ int n1=atoi(v[1]),n2=atoi(v[2]),QM=atoi(v[3]),SM=atoi(v[4]),th=atoi(v[5]);
 for(int n=n1;n<=n2;n++){ auto W=tailwords(n); struct J{int w,p,q;}; vector<J> js; vector<Tree> T; long ex=0; for(auto&w:W) T.emplace_back(w);
  for(int i=0;i<(int)W.size();i++) for(int p=0;p<=2;p++) for(int q=4;q<T[i].S[T[i].side[T[i].sp.back()]];q++){ if(QM&&q>QM) break; if(excluded(T[i],p,q)) ex++; else js.push_back({i,p,q}); }
  size_t all=js.size(); mt19937 g(n); if(SM&&(int)js.size()>SM){ shuffle(js.begin(),js.end(),g); js.resize(SM);}
  atomic<size_t> nx{0}; atomic<long> ok{0},op{0}; mutex mu; vector<thread> ts;
  for(int t=0;t<th;t++) ts.emplace_back([&,t]{ mt19937 r(1000*n+t); while(true){ size_t k=nx++; if(k>=js.size()) break; auto&j=js[k]; const Tree&X=T[j.w]; Solver s(X,r); bool f=false; f=s.run(j.p,j.q,300,12);
     if(f&&good(X,s.pl,j.p,j.q)&&graceful(X,s.pl)) ok++; else { op++; lock_guard<mutex> l(mu); printf("OPEN %d %s %d %d%s\n",n,X.w.c_str(),j.p,j.q,f?" BAD LABELLING":""); fflush(stdout);} } });
  for(auto&x:ts) x.join(); printf("n=%d words %zu (both directions) allowed %zu excluded %ld asked %zu found %ld open %ld\n",n,W.size(),all,ex,js.size(),(long)ok,(long)op); fflush(stdout); } }
