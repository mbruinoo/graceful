// Rule 2 where it has least slack: rooted trees with every node of odd degree. Method 2 (solve.h),
// L(T) and L(T planted) both counted directly; no parity lemma is used.
//   odd all N1 N2 ...     every such rooted tree with N nodes (N even)
//   odd big MAXN          named families with equal parts counted together, n <= MAXN
#include <set>
#include <string>
#include <chrono>
#include "solve.h"
static Forest F; static Solver S;
static std::map<int,long double> memo;
static long double L(int t,u64 lim){ auto it=memo.find(t); if(it!=memo.end()) return it->second;
  std::vector<int> c=F.ch[t]; c.push_back(0); long double v=S.run(F,F.make(c),lim); if(v>=0) memo[t]=v; return v; }
static std::string show(int t){ std::string s="("; int l=0; for(int c:F.ch[t]) if(c==0) l++; else s+=show(c); if(l) s+=std::to_string(l); return s+")"; }
static double now(){ return std::chrono::duration<double>(std::chrono::steady_clock::now().time_since_epoch()).count(); }
int main(int argc,char**argv){
  std::string mode=argv[1]; F.make({});
  if(mode=="all"){
    int N=0; for(int a=2;a<argc;a++) N=std::max(N,atoi(argv[a]));
    // branch[s]: subtrees of s nodes in which every node has an even number of children
    std::vector<std::vector<int>> br(N); br[1]={0}; std::vector<int> pool={0};
    auto multi=[&](int total,int parity,std::vector<int>&out){ std::vector<int> cur;
      auto rec=[&](auto&&self,int rem,int maxi)->void{
        if(!rem){ if((int)cur.size()%2==parity) out.push_back(F.make(cur)); return; }
        for(int i=0;i<=maxi;i++){ int t=pool[i]; if(F.sz[t]>rem) break; cur.push_back(t); self(self,rem-F.sz[t],i); cur.pop_back(); } };
      rec(rec,total,(int)pool.size()-1); };
    for(int s=3;s<N;s+=2){ multi(s-1,0,br[s]); for(int t:br[s]) pool.push_back(t); }
    for(int a=2;a<argc;a++){ int n=atoi(argv[a]); std::vector<int> ts; multi(n-1,1,ts);
      double t0=now(); std::vector<std::pair<long double,int>> low; long below=0,done=0;
      // most symmetric first: these are the fast ones and the ones near stars
      std::stable_sort(ts.begin(),ts.end(),[&](int a,int b){return S.autL(F,a)>S.autL(F,b);});
      long double worstAut=0;
      for(int t:ts){ worstAut=S.autL(F,t); long double x=L(t,0), y=L(F.make({t}),0); long double r=x==0?1e30L:n*y/x; if(x>0 && n*y<x*(1-1e-12L)) below++; done++;
        low.push_back({r,t}); std::sort(low.begin(),low.end()); if(low.size()>5) low.pop_back(); memo.clear();
        if(now()-t0>480) break; }
      printf("n=%d: odd-degree rooted trees %zu, done %ld, below %ld, %.0fs (symmetries of last one done %.0Lf); least:",n,ts.size(),done,below,now()-t0,worstAut);
      for(auto&p:low) printf("  %.5Lf %s",p.first,show(p.second).c_str()); printf("\n"); fflush(stdout);
    }
  } else {
    int N=atoi(argv[2]);
    auto star=[&](int k){ return k?F.make(std::vector<int>(k,0)):0; };
    std::set<int> seen; std::map<std::string,std::vector<std::pair<long double,int>>> res; long skipped=0,below=0; double t0=now();
    auto test=[&](const char*fam,std::vector<int> kids){ int t=F.make(kids); int n=F.sz[t]; if(n>N||!seen.insert(t).second) return;
      if(now()-t0>500){skipped++;return;}
      long double x=L(t,30000000ULL); if(x<0){skipped++;return;} long double y=L(F.make({t}),30000000ULL); if(y<0){skipped++;return;}
      if(x==0) return; long double r=n*y/x; if(r<1-1e-12L){below++; printf("BELOW %s %.8Lf\n",show(t).c_str(),r);} res[fam].push_back({r,t}); fflush(stdout); };
    // sizes first, so that a time cut drops only the largest
    for(int n=4;n<=N;n++){
      // root between r stars with j leaves each, plus p leaves at the root
      for(int r=2;r<=9;r++) for(int j=1;j<=30;j++) for(int p=0;p<=30;p++) if(1+r*(j+1)+p==n){ std::vector<int> c(r,star(j)); for(int i=0;i<p;i++) c.push_back(0); test("r equal stars + p leaves",c); }
      // three stars of different sizes
      for(int a=1;a<=20;a++) for(int b=a;b<=20;b++) for(int d=b;d<=20;d++) if(4+a+b+d==n) test("three stars",{star(a),star(b),star(d)});
      // five stars, sizes 2 or 4
      for(int q=0;q<=5;q++){ std::vector<int> c; for(int i=0;i<5;i++) c.push_back(star(i<q?4:2)); int s=1; for(int u:c) s+=F.sz[u]; if(s==n) test("five stars of 2 or 4",c); }
      // stars of stars: root - s copies of (node with r stars of j leaves)
      for(int s=1;s<=5;s+=1) for(int r=2;r<=4;r++) for(int j=1;j<=8;j++) for(int p=0;p<=6;p++) if(1+s*(1+r*(j+1))+p==n){
        std::vector<int> mid=std::vector<int>(r,star(j)); int m=F.make(mid); std::vector<int> c(s,m); for(int i=0;i<p;i++) c.push_back(0); test("stars of stars",c); }
      // a node with leaves between root and stars
      for(int r=2;r<=5;r++) for(int j=1;j<=6;j++) for(int q=1;q<=12;q++) for(int p=0;p<=12;p++) if(2+r*(j+1)+q+p==n){
        std::vector<int> mid(r,star(j)); for(int i=0;i<q;i++) mid.push_back(0); std::vector<int> c={F.make(mid)}; for(int i=0;i<p;i++) c.push_back(0); test("stars under a second node",c); }
    }
    for(auto&f:res){ auto&v=f.second; std::sort(v.begin(),v.end()); int top=0; for(auto&q:v) top=std::max(top,F.sz[q.second]);
      printf("%-28s tested %5zu, largest n %d; least:",f.first.c_str(),v.size(),top); for(int i=0;i<6&&i<(int)v.size();i++) printf("  %.5Lf %s",v[i].first,show(v[i].second).c_str()); printf("\n"); }
    printf("below %ld, not run (limit) %ld\n",below,skipped);
  }
}
