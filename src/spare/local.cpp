// Third method, for trees the searches give up on: local search. v = node 0 keeps number 0; the other m nodes and one
// spare slot hold 1..m+1; a move swaps two of them; cost = clashes of edge lengths and uses of length b, with weights
// that grow where the search is stuck. Same input as spare.cpp. A "yes" is re-checked; there is no "no".
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <algorithm>
static int m,N,b; static std::vector<int> par,f,at,adj[300]; static int cnt[300]; static long long w[300];
static std::mt19937 rng(7);
static long long pen(int d){ int c=cnt[d]; return w[d]*(d==b? c : (c>1? c-1:0)); }
static long long shift(int d,int by){ long long a=pen(d); cnt[d]+=by; return pen(d)-a; }
// swap the numbers of slots x and y (slot m+1 is the spare); returns change of cost
static long long swp(int x,int y){
  long long D=0; int e[64*8],k=0;
  auto add=[&](int s){ if(s>m) return; for(int c:adj[s]){ int edge= par[c]==s? c : s; bool seen=false; for(int i=0;i<k;i++) if(e[i]==edge) seen=true; if(!seen) e[k++]=edge; } };
  add(x); add(y);
  for(int i=0;i<k;i++) D+=shift(abs(f[e[i]]-f[par[e[i]]]),-1);
  std::swap(f[x],f[y]);
  for(int i=0;i<k;i++) D+=shift(abs(f[e[i]]-f[par[e[i]]]),1);
  return D;
}
static bool solve(long long iters){
  f.assign(m+2,0); std::vector<int> p; for(int l=1;l<=N;l++) p.push_back(l); std::shuffle(p.begin(),p.end(),rng);
  for(int i=1;i<=m;i++) f[i]=p[i-1]; f[m+1]=p[m];
  for(int d=0;d<=N;d++){cnt[d]=0;w[d]=1;} for(int i=1;i<=m;i++) cnt[abs(f[i]-f[par[i]])]++;
  std::vector<long long> tabu(m+2,0); std::vector<int> bad,best;
  for(long long it=1;it<=iters;it++){
    bad.clear(); for(int i=1;i<=m;i++){ int d=abs(f[i]-f[par[i]]); if(d==b||cnt[d]>1) bad.push_back(i); }
    if(bad.empty()) return true;
    int c=bad[rng()%bad.size()]; int x= (par[c]!=0 && rng()%2)? par[c]:c;
    long long bd=1LL<<60; best.clear();
    for(int y=1;y<=m+1;y++) if(y!=x && tabu[y]<=it){ long long D=swp(x,y); swp(x,y); if(D<bd){bd=D;best.clear();} if(D==bd) best.push_back(y); }
    if(best.empty()) continue;
    if(bd>=0){ for(int d=1;d<=N;d++) if(d==b? cnt[d]>0 : cnt[d]>1) w[d]++; }
    if(bd>0 && rng()%4) continue;
    int y=best[rng()%best.size()]; swp(x,y); tabu[x]=it+3+rng()%8; tabu[y]=it+3+rng()%8;
    if(it%20000==0) for(int d=1;d<=N;d++) w[d]=1+w[d]/2;
  }
  return false;
}
int main(int argc,char**argv){
  long long iters= argc>1? atoll(argv[1]):200000; int tries= argc>2? atoi(argv[2]):4;
  char tag[200]; long long yes=0,open_=0;
  while(scanf("%199s %d",tag,&m)==2){ N=m+1; par.assign(m+1,0); for(int i=0;i<=m;i++) adj[i].clear();
    for(int i=1;i<=m;i++){ if(scanf("%d",&par[i])!=1) return 1; adj[i].push_back(i); adj[par[i]].push_back(i); }
    int lo,hi; if(scanf("%d %d",&lo,&hi)!=2) return 1;
    for(b=lo;b<=hi;b++){ bool ok=false; for(int t=0;t<tries&&!ok;t++) ok=solve(iters);
      if(ok){ std::vector<char> u(N+1,0),l(N+1,0); for(int i=1;i<=m;i++){ int y=f[i],d=abs(y-f[par[i]]);
            if(y<1||y>N||d<1||d==b||u[y]||l[d]){puts("BAD CHECK");return 1;} u[y]=l[d]=1; } yes++; printf("YES %s b=%d\n",tag,b); }
      else { open_++; printf("OPEN %s m=%d b=%d\n",tag,m,b); } fflush(stdout); } }
  printf("yes %lld, gave up %lld\n",yes,open_);
}
