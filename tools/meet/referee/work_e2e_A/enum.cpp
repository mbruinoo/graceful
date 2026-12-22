// Referee A, e2e. Exhaustive enumeration of lines, longest arc first, from the definitions only.
//   enum slots N        every line on n<=N nodes having a gap under every arc: slot set of every rooted tree
//   enum wit N          the same, printing for each rooted tree and slot one line (n<=N)
//   enum zero N         every graceful line on n<=N nodes: which rooted trees can have the root on slot 0
//   enum two M maxdeg k0 k1   v, t empty slots, M new slots, arcs 1..M: which sets of k0..k1 branches fit at which t
//                       (maxdeg = largest degree allowed at a new node; 2 = bare legs hung by an end).  Also with a throat kept.
// Rooted trees are named by a 64-bit multiset hash; the Python side computes the same hash from its own list of trees.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u;
static u mix(u x){x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);}
int n,g,mode;int A[40],B[40];                 // arc of length l joins A[l]<B[l]
int par_[40][40];                             // component label per level (copied; small n)
unordered_map<u,pair<unsigned,int>> S;        // hash -> slot mask, far
map<pair<u,int>,string> W; 
vector<int> adj[40];
u H(int x,int p){u s=0;for(int y:adj[x])if(y!=p)s+=mix(H(y,x));return mix(s+7);}
void build(){for(int i=0;i<n;i++)adj[i].clear();for(int l=1;l<n;l++){adj[A[l]].push_back(B[l]);adj[B[l]].push_back(A[l]);}}
u D[40],F[40];u target=0;unsigned tmask=0;                                // rerooting
void down(int x,int p){D[x]=0;for(int y:adj[x])if(y!=p){down(y,x);D[x]+=mix(mix(D[y]+7));}}
void up(int x,int p,u add){F[x]=D[x]+add;for(int y:adj[x])if(y!=p)up(y,x,mix(mix(F[x]-mix(mix(D[y]+7))+7)));}
// gluing cut at m: the arcs shorter than m fill a block of m places, and exactly one longer-or-equal arc (that of length m) touches it
int bestp=99;string cutsof(int&big){string o;big=0;int last=0,lo=99,hi=-1;for(int m=1;m<n;m++){
    bool ok=false;if(m==1){int dA=adj[A[1]].size(),dB=adj[B[1]].size();ok=dA==1||dB==1;}
    else if(hi-lo+1==m){int k=0;for(int q=m;q<n;q++)k+=(A[q]>=lo&&A[q]<=hi)+(B[q]>=lo&&B[q]<=hi);ok=k==1;}
    if(ok){big=max(big,m-last);last=m;o+=" "+to_string(m);}lo=min(lo,A[m]);hi=max(hi,B[m]);}big=max(big,n-last);return o+" "+to_string(n);}
void rec(int l);
void rec(int l){
  int*c=par_[l];
  if(l==0){build();
    if(mode==3){down(0,-1);up(0,-1,0);for(int r=0;r<g;r++)if(mix(F[r]+7)==target){tmask|=1u<<r;
      if(r==0){int b;string o=cutsof(b);if(b<bestp){bestp=b;printf("root on 0, largest glued piece %d, blocks%s, arcs",b,o.c_str());for(int k=1;k<n;k++)printf(" %d-%d",A[k],B[k]);puts("");fflush(stdout);}}}return;}
    if(mode==2){for(int r:{0,n-1})S[H(r,-1)].first|=1;return;}
    down(0,-1);up(0,-1,0);
    for(int r=0;r<n;r++){u h=mix(F[r]+7);int s=r<g?r:n-1-r,f=r<g?g:n-g;auto&q=S[h];q.first|=1u<<s;q.second=f;
      if(mode==1&&!W.count({h,s})){string z=to_string(n)+" "+to_string(g)+" "+to_string(r)+" "+to_string(s);for(int k=1;k<n;k++)z+=" "+to_string(A[k])+" "+to_string(B[k]);W[{h,s}]=z;}}
    return;}
  int lo=0,hi=n-1-l;if(mode!=2){lo=max(0,g-l);hi=min(g-1,n-1-l);}
  for(int i=lo;i<=hi;i++){int a=c[i],b=c[i+l];if(a==b)continue;A[l]=i;B[l]=i+l;int*d=par_[l-1];for(int k=0;k<n;k++)d[k]=c[k]==a?b:c[k];rec(l-1);}
}
// ---- two at once: node 0 = v at place -(t+1); nodes 1..M at places 0..M-1
int M,T,K0,K1,md,deg_[40];map<u,pair<u,u>> fit; 
void rec2(int l){int*c=par_[l];
  if(l==0){ if(deg_[0]<K0)return; for(int i=0;i<=M;i++)adj[i].clear();int lo=-1000,hi=1000;
    for(int k=1;k<=M;k++){adj[A[k]].push_back(B[k]);adj[B[k]].push_back(A[k]);int x=A[k]?A[k]-1:-1,y=B[k]-1;lo=max(lo,x);hi=min(hi,y);}
    auto&q=fit[H(0,-1)];q.first|=1ull<<T;if(lo<hi)q.second|=1ull<<T;return;}
  auto go=[&](int i,int j){int a=c[i],b=c[j];if(a==b||deg_[j]>=md)return;if(i?deg_[i]>=md:deg_[0]>=K1)return;
    A[l]=i;B[l]=j;deg_[i]++;deg_[j]++;int*d=par_[l-1];for(int k=0;k<=M;k++)d[k]=c[k]==a?b:c[k];rec2(l-1);deg_[i]--;deg_[j]--;};
  if(l>=T+1)go(0,l-T);                        // place l-T-1 is node l-T
  for(int i=1;i+l<=M;i++)go(i,i+l);
}
int main(int c,char**v){string m=v[1];int N=atoi(v[2]);
  if(m=="two"){M=N;md=atoi(v[3]);K0=atoi(v[4]);K1=atoi(v[5]);for(T=0;T<=M;T++){for(int i=0;i<=M;i++)par_[M][i]=i,deg_[i]=0;rec2(M);}
    for(auto&q:fit)printf("%llu %llu %llu\n",q.first,q.second.first,q.second.second);return 0;}
  if(m=="one"){mode=3;n=N;g=atoi(v[3]);target=strtoull(v[4],0,10);for(int i=0;i<n;i++)par_[n-1][i]=i;rec(n-1);printf("n %d far %d slots:",n,g);for(int i=0;i<g;i++)putchar(tmask>>i&1?'y':'.');puts("");return 0;}   // enum one n far hash: all lines, root on the left
  mode=m=="slots"?0:m=="wit"?1:2;
  for(n=1;n<=N;n++){S.clear();W.clear();
    for(g=(mode==2?0:0);g<=(mode==2?0:n/2);g++){ if(mode<2&&n>1&&g==0)continue; for(int i=0;i<n;i++)par_[n-1][i]=i;rec(n-1);}   // g = nodes left of the gap; mirror covers g>n/2
    if(mode==1)for(auto&q:W)printf("%llu %s\n",q.first.first,q.second.c_str());
    else for(auto&q:S)printf("%d %llu %u %d\n",n,q.first,q.second.first,q.second.second);}
}
