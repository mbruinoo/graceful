// tipstart S mmax tmax : v on slot 0 with bare legs A (each of 2+ nodes, sum S or less, at least one leg) and a path of m nodes to q.  Exact search over all throat lines:
// least depth t of q such that the tip of some leg of A comes off alone and does not stand between q and the throat.  Prints A, m, and for each t 0..tmax: 1 / 0; a sample line for the least t.
// Leaves on v can be added afterwards at the far end, one by one.  g++ -O2 -o out/tipstart tipstart.cpp
#include <cstdio>
#include <vector>
#include <cstdlib>
using namespace std; typedef vector<int> V;
int n,lo,q,tm; int par[64],sd[64],sl[64]; bool S[64],L[64],tip[64]; vector<V> best; int need; long long nodes; const long long CAP=400000000LL; bool cut_;
void leafcheck(){
  int t=sd[q]==0? lo-1-sl[q] : sl[q]-lo; if(t>tm||best[t].size()) return;
  for(int y=1;y<n;y++) if(tip[y]){ int s=sl[y]; if(sd[y]==sd[q] && (sd[q]==0? s>sl[q] : s<sl[q])) continue;
    int d=abs(s-sl[par[y]]); bool ok=true;
    for(int u=1;u<n&&ok;u++) if(u!=y){ int a=sl[u],b=sl[par[u]]; if(a>b) swap(a,b); bool ov=a<s&&s<b; if(ov!=(b-a>d)) ok=false; }
    if(ok){ best[t]=V(sl,sl+n); need--; return; } } }
void go(int u){
  if(need==0||cut_) return; if(++nodes>CAP){cut_=true;return;}
  if(u==n){ leafcheck(); return; }
  int p=sl[par[u]],a=sd[u]?lo:0,b=sd[u]?n:lo;
  for(int x=a;x<b;x++){ int d=abs(x-p); if(S[x]||L[d]) continue; S[x]=L[d]=true; sl[u]=x; go(u+1); S[x]=L[d]=false; } }
void run(const V&A,int m){
  n=1; par[0]=-1; sd[0]=0; for(int i=0;i<64;i++) tip[i]=S[i]=L[i]=false;
  auto chain=[&](int k){int p=0; for(int i=0;i<k;i++){par[n]=p; sd[n]=1-sd[p]; p=n++;} return p;};
  q=chain(m); for(int a:A) tip[chain(a)]=true;
  lo=0; for(int i=0;i<n;i++) lo+=!sd[i];
  best.assign(tm+1,V()); need=tm+1; for(int t=0;t<=tm;t++) if(t>=(sd[q]==0?lo:n-lo)) need--;
  nodes=0; cut_=false; sl[0]=0; S[0]=true; go(1);
  printf("A"); for(int a:A) printf(" %d",a); printf(" | m %d | ",m); int f=-1; for(int t=0;t<=tm;t++){printf("%d",(int)!best[t].empty()); if(f<0&&best[t].size()) f=t;}
  printf(" | %s | least t %d |",cut_?"CAP":"exact",f); if(f>=0) for(int x:best[f]) printf(" %d",x); puts(""); fflush(stdout); }
void parts(int left,int hi,V&A,int M,int kmin,int kmax){ if(A.size()&&(int)A.size()>=kmin) for(int m=1;m<=M;m++) run(A,m);
  if((int)A.size()<kmax) for(int k=2;k<=hi&&k<=left;k++){A.push_back(k);parts(left-k,k,A,M,kmin,kmax);A.pop_back();} }
int main(int c,char**v){ int s=atoi(v[1]); tm=atoi(v[3]); V A; parts(s,s,A,atoi(v[2]),atoi(v[4]),atoi(v[5])); }
