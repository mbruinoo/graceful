// Both rules near stars, by method 2.
//   families pile J K1 K2 ...   rule 2: a pile of K leaves and at most J other nodes, every root
//   families two  N             rule 2: two piles joined by a path of 1..4 nodes-steps, all a,b with a+b<=N, every root
//   families glue N             rule 1: named sides with the glued tree up to N nodes
#include <set>
#include <string>
#include "solve.h"
static Forest F; static Solver S; static std::map<int,long double> memo; static long unsettled=0; static u64 LIM=400000000ULL;
static long double L(int t){ auto it=memo.find(t); if(it!=memo.end()) return it->second;
  std::vector<int> c=F.ch[t]; c.push_back(0); long double v=S.run(F,F.make(c),LIM); if(v<0) unsettled++; memo[t]=v; return v; }
typedef std::vector<std::vector<int>> G;
static int rootat(const G&g,int v,int p){ std::vector<int> c; for(int w:g[v]) if(w!=p) c.push_back(rootat(g,w,v)); return F.make(c); }
static int addv(G&g,int p){ int v=g.size(); g.push_back({}); if(p>=0){g[p].push_back(v);g[v].push_back(p);} return v; }
// rooted shape as text, leaves collected: "k*o"
static std::string show(int t){ std::string s="("; int leaves=0; for(int c:F.ch[t]) if(c==0) leaves++; else s+=show(c);
  if(leaves) s+=std::to_string(leaves); return s+")"; }
struct Low{ std::vector<std::pair<long double,int>> v; long below=0,count=0;
  void add(long double r,int t){ count++; if(r<1-1e-12) below++; v.push_back({r,t}); std::sort(v.begin(),v.end());
    v.erase(std::unique(v.begin(),v.end(),[](auto&a,auto&b){return a.second==b.second;}),v.end()); if(v.size()>6) v.pop_back(); } };
static void rule2(int t,Low&low){ long double a=L(t), b=L(F.make({t})); if(a<0||b<0) return;
  if(a==0){ if(b==0) return; low.add(1e30L,t); return; } low.add(F.sz[t]*b/a,t); }
static void report(const char*name,Low&low){ printf("%s: tested %ld below %ld unsettled so far %ld; least:",name,low.count,low.below,unsettled);
  for(auto&p:low.v) printf("  %.5Lf %s",p.first,show(p.second).c_str()); printf("\n"); fflush(stdout); }
int main(int argc,char**argv){
  std::string mode=argv[1]; F.make({}); // id 0 = single node
  if(mode=="pile"){
    int J=atoi(argv[2]);
    // cores: pile node 0 plus up to J nodes, each attached to an earlier one (all trees occur)
    std::vector<G> cores; std::set<int> seen;
    std::vector<int> parv;
    auto rec=[&](auto&&self,int j)->void{
      G g; addv(g,-1); for(int p:parv) addv(g,p);
      if(seen.insert(rootat(g,0,-1)).second) cores.push_back(g);
      if((int)parv.size()<J) for(int p=0;p<=(int)parv.size();p++){ parv.push_back(p); self(self,j+1); parv.pop_back(); }
    };
    rec(rec,0);
    for(int a=3;a<argc;a++){ int k=atoi(argv[a]); Low low; std::set<int> done;
      for(auto g:cores){ for(int i=0;i<k;i++) addv(g,0);
        for(int r=0;r<(int)g.size();r++){ int t=rootat(g,r,-1); if(done.insert(t).second) rule2(t,low); } }
      std::string nm="pile "+std::to_string(k)+" + at most "+std::to_string(J); report(nm.c_str(),low); memo.clear(); }
  } else if(mode=="two"){
    int N=atoi(argv[2]);
    for(int dist=1;dist<=4;dist++){ Low low; std::set<int> done;
      for(int a=1;a<=N;a++) for(int b=a;a+b<=N;b++){ G g; int p=addv(g,-1),q=p; for(int i=0;i<dist;i++) q=addv(g,q);
          for(int i=0;i<a;i++) addv(g,p); for(int i=0;i<b;i++) addv(g,q);
          for(int r=0;r<(int)g.size();r++){ int t=rootat(g,r,-1); if(done.insert(t).second) rule2(t,low); }
          memo.clear(); }
      std::string nm="two piles, "+std::to_string(dist)+" edges apart, a+b<="+std::to_string(N); report(nm.c_str(),low); }
  } else if(mode=="glue2"){
    // rule 1: A = every rooted tree of 2..4 nodes but the edge and the middle stars; B = pile of K leaves + at most J nodes, every root
    int J=atoi(argv[2]); F.all(4);
    std::vector<int> As; for(int n=3;n<=4;n++) for(int t:F.by[n]){ bool st=true; for(int q:F.ch[t]) if(q!=0) st=false; if(!st) As.push_back(t); }
    std::vector<G> cores; std::set<int> seen; std::vector<int> parv;
    auto rec=[&](auto&&self)->void{ G g; addv(g,-1); for(int p:parv) addv(g,p); if(seen.insert(rootat(g,0,-1)).second) cores.push_back(g);
      if((int)parv.size()<J) for(int p=0;p<=(int)parv.size();p++){ parv.push_back(p); self(self); parv.pop_back(); } };
    rec(rec);
    for(int a=3;a<argc;a++){ int k=atoi(argv[a]); std::vector<Low> low(As.size()); std::set<int> done;
      for(auto g:cores){ for(int i=0;i<k;i++) addv(g,0);
        for(int r=0;r<(int)g.size();r++){ int b=rootat(g,r,-1); if(!done.insert(b).second) continue;
          bool st=true; for(int q:F.ch[b]) if(q!=0) st=false; if(st) continue;
          long double y=L(b); if(y<0) continue;
          for(size_t i=0;i<As.size();i++){ std::vector<int> c=F.ch[As[i]]; c.insert(c.end(),F.ch[b].begin(),F.ch[b].end()); int t=F.make(c);
            long double x=L(As[i]), z=L(t); if(x<0||z<0) continue; low[i].add((x==0||y==0)?1e30L:z/(x*y),b); } } }
      for(size_t i=0;i<As.size();i++){ std::string nm="k="+std::to_string(k)+" side "+show(As[i]); report(nm.c_str(),low[i]); }
      memo.clear(); }
  } else if(mode=="formula"){
    // rule 2 on "pile of k leaves and a child with j leaves", ratio n*L(up)/L for all j, k
    int K=atoi(argv[2]), J=atoi(argv[3]);
    for(int j=1;j<=J;j++) for(int k=1;k<=K;k++){ std::vector<int> c(k,0); c.push_back(F.make(std::vector<int>(j,0))); int t=F.make(c);
      long double a=L(t), b=L(F.make({t})); long double fk=1; for(int i=2;i<=k;i++) fk*=i; long double fj=1; for(int i=2;i<=j;i++) fj*=i;
      printf("j=%d k=%d n=%d  L/(k!j!)=%.2Lf  Lup/(k!j!)=%.2Lf  ratio=%.6Lf\n",j,k,F.sz[t],a/(fk*fj),b/(fk*fj),F.sz[t]*b/a); }
  } else {
    int N=atoi(argv[2]);
    int e=0; int P=F.make({F.make({e})}); // path of 3 nodes rooted at an end
    auto star=[&](int k){ return F.make(std::vector<int>(k,e)); };
    auto up=[&](int t){ return F.make({t}); };
    std::vector<std::pair<std::string,int>> small={{"edge",up(e)},{"path3-end",P},{"path4-end",up(P)},{"planted2",up(star(2))},{"planted3",up(star(3))},
      {"fork(leaf+edge)",F.make({e,up(e)})},{"twiceplanted2",up(up(star(2)))}};
    std::map<std::string,std::vector<std::pair<long double,std::string>>> res;
    auto pairt=[&](std::string fam,int a,int b){
      std::vector<int> c=F.ch[a]; c.insert(c.end(),F.ch[b].begin(),F.ch[b].end()); int t=F.make(c);
      if(F.sz[t]>N) return; long double x=L(a),y=L(b),z=L(t); if(x<0||y<0||z<0) return;
      long double r= (x==0||y==0)?1e30L:z/(x*y); res[fam].push_back({r,show(a)+"+"+show(b)+" n="+std::to_string(F.sz[t])}); };
    for(auto&s:small){
      for(int k=1;k<=N;k++){
        for(int h=1;h<=3;h++){ int t=star(k); for(int i=0;i<h;i++) t=up(t); if(F.sz[t]+F.sz[s.second]-1<=N) pairt(s.first+" v star planted "+std::to_string(h),s.second,t); }
        // near stars: star plus a few more, planted once or twice
        int near[4]={F.make([&]{std::vector<int> c(k,e); c.push_back(up(e)); return c;}()),
                     F.make([&]{std::vector<int> c(k,e); c.push_back(star(2)); return c;}()),
                     F.make([&]{std::vector<int> c(k,e); c.push_back(up(up(e))); return c;}()),
                     F.make([&]{std::vector<int> c(k,e); c.push_back(up(e)); c.push_back(up(e)); return c;}())};
        for(int q=0;q<4;q++) for(int h=0;h<=2;h++){ int t=near[q]; for(int i=0;i<h;i++) t=up(t); if(F.sz[t]+F.sz[s.second]-1<=N) pairt(s.first+" v near star",s.second,t); }
      }
      for(int a=1;a<=N;a++) for(int b=a;a+b+3<=N;b++){ int d=F.make({up(star(a)==0?e:star(a)),up(star(b))}); d=F.make({star(a),star(b)});
          pairt(s.first+" v D(a,b)",s.second,d); pairt(s.first+" v planted D(a,b)",s.second,up(d)); }
      printf("[%s done, unsettled %ld]\n",s.first.c_str(),unsettled); fflush(stdout);
    }
    // two planted stars glued (the result is D(a,b) on its middle node)
    for(int a=1;a<=N;a++) for(int b=a;a+b+3<=N;b++){ pairt("planted star v planted star",up(star(a)),up(star(b))); pairt("planted star v twice planted",up(star(a)),up(up(star(b)))); }
    long below=0;
    for(auto&f:res){ auto&v=f.second; std::sort(v.begin(),v.end()); long b=0; for(auto&p:v) if(p.first<1-1e-12) b++; below+=b;
      printf("%-42s pairs %5zu below %ld least",f.first.c_str(),v.size(),b); for(int i=0;i<3&&i<(int)v.size();i++) printf("  %.4Lf %s",v[i].first,v[i].second.c_str()); printf("\n"); }
    printf("total below %ld, unsettled %ld\n",below,unsettled);
  }
}
