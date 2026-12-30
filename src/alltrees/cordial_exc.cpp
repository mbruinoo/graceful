// Exact A-cordiality for every tree on n nodes.  A = Z_{m1} x ... ; edge value f(u)+f(v); node and edge counts differ by <=1.
// Usage: cordial_exc n m1 [m2 ...] [-t threads]   -> prints "n trees T fails F" and one line "FAIL p1 p2 ..." per failing tree (parents).
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <thread>
#include <mutex>
#include <random>
#include "../treegen.h"
using namespace std;
static int k; static int ADD[64][64]; static bool REP[64]; // REP: one element per orbit of Aut(A)
static bool E2=false; // A = Z2^m: an element outside the span of those used so far may be taken to be the next basis vector
struct Solver{
  int n; vector<int> order,par,f,rem; int vc[64],ec[64]; int vq,vr,eq,er,vf,ef; long long nodes,limit; mt19937 rng{12345};
  vector<int> twin; // earlier sibling leaf, interchangeable: labels non-decreasing
  // every node after the first has its parent earlier in order
  bool rec(int i,int span){
    if(i==n) return true;
    if(limit && ++nodes>limit) return false;
    int v=order[i]; int c[64],m=0;
    for(int x=0;x<k;x++){
      if(i==1 && !REP[x]) continue;
      if(E2 && x>span) continue;
      if(twin[v]>=0 && x<f[twin[v]]) continue;
      if(vc[x]>vq || (vc[x]==vq && (vr==0 || vf==vr))) continue;
      int e=ADD[x][f[par[v]]];
      if(ec[e]>eq || (ec[e]==eq && (er==0 || ef==er))) continue;
      c[m++]=x; }
    if(limit){ shuffle(c,c+m,rng); }
    // least used edge value first, then least used node value
    if(m>1) stable_sort(c,c+m,[&](int a,int b){int ea=ec[ADD[a][f[par[v]]]],eb=ec[ADD[b][f[par[v]]]]; if(ea!=eb) return ea<eb; return vc[a]<vc[b];});
    for(int j=0;j<m;j++){
      int x=c[j], e=ADD[x][f[par[v]]];
      f[v]=x; bool a=(vc[x]==vq), b=(ec[e]==eq); vc[x]++; ec[e]++; vf+=a; ef+=b;
      bool ok=rec(i+1,(E2 && x==span)?2*span:span);
      vc[x]--; ec[e]--; vf-=a; ef-=b;
      if(ok) return true;
      if(limit && nodes>limit) return false; }
    return false; }
  bool run(){ memset(vc,0,sizeof vc); memset(ec,0,sizeof ec); vf=ef=0; nodes=0;
    int r=order[0]; f[r]=0; vc[0]++; if(vq==0){ if(!vr) return false; vf++; }   // translation: root gets 0
    return rec(1,1); }
  bool quick=false, gaveup=false; // quick: random restarts only, no exhaustive proof
  // local search: flat node numbers, swap two (or move one) until the edge counts are flat; finds labellings only
  bool anneal(const vector<int>&p,int tries){
    int n=p.size(); vector<vector<int>> adj(n); for(int i=1;i<n;i++){adj[i].push_back(p[i]); adj[p[i]].push_back(i);}
    int q=n/k,r=n%k,q2=(n-1)/k,r2=(n-1)%k;
    for(int t=0;t<tries;t++){
      vector<int> lab(n); vector<int> perm(k); for(int i=0;i<k;i++) perm[i]=i; shuffle(perm.begin(),perm.end(),rng);
      for(int i=0;i<n;i++) lab[i]=perm[i%k]; shuffle(lab.begin(),lab.end(),rng);
      int c[64]={0}; for(int i=1;i<n;i++) c[ADD[lab[i]][lab[p[i]]]]++;
      auto cost=[&](){int s=0,over=0; for(int e=0;e<k;e++){ if(c[e]<q2) s+=q2-c[e]; else if(c[e]>q2){ over++; s+=c[e]-q2-1; } } if(over>r2) s+=over-r2; return s;};
      int cur=cost();
      auto bump=[&](int v,int skip,int d){ for(int w:adj[v]) if(w!=skip) c[ADD[lab[v]][lab[w]]]+=d; };
      for(int it=0;it<400000 && cur;it++){
        int a=rng()%n,b=rng()%n; if(lab[a]==lab[b]) continue;
        auto sw=[&](){ bump(a,-1,-1); bump(b,a,-1); swap(lab[a],lab[b]); bump(a,-1,1); bump(b,a,1); };
        sw(); int nw=cost(); if(nw<=cur || rng()%2000<1) cur=nw; else sw(); }
      if(!cur) return true; }
    return false; }
  bool solve(const vector<int>&p){
    n=p.size(); par=p; f.assign(n,0); vq=n/k; vr=n%k; eq=(n-1)/k; er=(n-1)%k;
    vector<vector<int>> adj(n); for(int i=1;i<n;i++){adj[i].push_back(p[i]); adj[p[i]].push_back(i);}
    // greedy connected order from a max degree node: highest degree frontier node first
    int root=0; for(int i=1;i<n;i++) if(adj[i].size()>adj[root].size()) root=i;
    order.assign(1,root); par.assign(n,-1); vector<int> fr; vector<char> seen(n,0); seen[root]=1;
    int last=root;
    while((int)order.size()<n){ for(int w:adj[last]) if(!seen[w]){seen[w]=1;par[w]=last;fr.push_back(w);}
      int b=0; for(int j=1;j<(int)fr.size();j++) if(adj[fr[j]].size()>adj[fr[b]].size()) b=j;
      last=fr[b]; fr.erase(fr.begin()+b); order.push_back(last); }
    twin.assign(n,-1); { vector<int> lastleaf(n,-1); for(int v:order) if(v!=root && adj[v].size()==1){ int q=par[v]; twin[v]=lastleaf[q]; lastleaf[q]=v; } }
    // randomized restarts, then exhaustive
    for(long long lim: {2000LL,2000LL,5000LL,20000LL,50000LL}){ limit=lim; if(run()) return true; if(nodes<=limit) return false; }
    if(quick){ for(int t=0;t<400;t++){ limit=20000; if(run()) return true; if(nodes<=limit) return false; } gaveup=true; return false; }
    limit=0; return run(); }
};
int main(int argc,char**argv){
  int n=atoi(argv[1]); vector<int> mods; int nt=4; bool quickmode=false;
  for(int i=2;i<argc;i++){ if(!strcmp(argv[i],"-t")) nt=atoi(argv[++i]); else if(!strcmp(argv[i],"-q")) quickmode=true; else mods.push_back(atoi(argv[i])); }
  k=1; E2=true; for(int m:mods){ k*=m; if(m!=2) E2=false; }
  for(int a=0;a<k;a++) for(int b=0;b<k;b++){ int x=a,y=b,z=0,s=1; for(int m:mods){ z+=((x%m+y%m)%m)*s; x/=m;y/=m;s*=m;} ADD[a][b]=z; }
  // orbit representatives under Aut(A): elements with the same (order, divisibility pattern) are equivalent
  { auto times=[&](int x,int t){int r=0; for(int i=0;i<t;i++) r=ADD[r][x]; return r;};
    vector<vector<int>> seen; for(int x=0;x<k;x++){ vector<int> inv; for(int t=1;t<=k;t++){ inv.push_back(times(x,t)==0);
        bool d=false; for(int y=0;y<k;y++) if(times(y,t)==x) d=true; inv.push_back(d); 
        for(int u=2;u<=k;u*=2){ bool d2=false; for(int y=0;y<k;y++) if(times(y,u)==times(x,t)) d2=true; inv.push_back(d2);} 
        for(int u=3;u<=k;u*=3){ bool d2=false; for(int y=0;y<k;y++) if(times(y,u)==times(x,t)) d2=true; inv.push_back(d2);} }
      bool nw=true; for(auto&s:seen) if(s==inv) nw=false; REP[x]=nw; if(nw) seen.push_back(inv); } }
  if(n==0){ Solver S; S.quick=quickmode; int m; while(scanf("%d",&m)==1){ vector<int>p(m,-1); for(int i=1;i<m;i++) if(scanf("%d",&p[i])!=1) return 1; S.gaveup=false; bool ok=(S.quick && S.anneal(p,20)) || S.solve(p); puts(ok?"YES":S.gaveup?"UNDECIDED":"NO"); fflush(stdout); } return 0; }
  TreeGen g(n); mutex mu; long long total=0,fails=0;
  auto work=[&](){ Solver S; vector<vector<int>> batch; 
    for(;;){ batch.clear(); { lock_guard<mutex> l(mu); vector<int>p; while(batch.size()<200 && g.next()){ g.parents(p); batch.push_back(p); } total+=batch.size(); }
      if(batch.empty()) break;
      for(auto&p:batch) if(!S.solve(p)){ lock_guard<mutex> l(mu); fails++; printf("FAIL"); for(int i=1;i<n;i++) printf(" %d",p[i]); printf("\n"); fflush(stdout); } } };
  if(n==1){puts("n 1 trees 1 fails 0");return 0;}
  vector<thread> th; for(int i=0;i<nt;i++) th.emplace_back(work); for(auto&t:th) t.join();
  printf("n %d trees %lld fails %lld\n",n,total,fails);
}
