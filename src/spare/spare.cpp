// Second program (shares no code with src/pairs). Tree, root v = node 0 with number 0; other nodes get different
// numbers from 1..m+1 (m edges); edge lengths must be exactly {1..m+1} minus b.
// Input lines: "tag m p1 ... pm bmin bmax" (p_i = parent of node i, p_i < i). Output: one line per failure / give-up,
// then a summary. Two searches: growth (longest remaining length first, on an edge leaving the placed part) and
// a complete search node by node. "no" is only printed by the complete search when it ran to the end.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <bitset>
#include <vector>
#include <string>
#include <random>
#include <algorithm>
typedef std::bitset<256> B;
static int m,N,par[256],f[256],kids[256],openk[256],twin[256];  // twin: previous sibling with the same subtree
static int mode;                              // growth: which choices are tried first (random, branching, leaves, outer)
static long long cnt,lim; static std::mt19937 rng(1);
static B fre,len_,opn;
// every remaining length still has somewhere to go (all of them must be used)
static bool feas(){ B s=fre|opn; for(int d=N;d>=1;d--) if(len_[d]){ if(!((s<<d)&fre).any() && !((s>>d)&fre).any()) return false; } return true; }
static std::vector<int> frontier;
static int grow(int placed){                 // 1 found, 0 exhausted, -1 limit
  if(placed==m) return 1;
  if(++cnt>lim) return -1;
  int d=N; while(!len_[d]) d--;
  std::vector<std::pair<int,int> > op;
  for(int c: frontier){ if(f[c]>=0||(twin[c]&&f[twin[c]]<0)) continue; int x=f[par[c]];   // equal branches in order
    if(x+d<=N&&fre[x+d]) op.push_back({c,x+d});
    if(x-d>=1&&fre[x-d]) op.push_back({c,x-d}); }
  std::shuffle(op.begin(),op.end(),rng);
  if(mode) std::stable_sort(op.begin(),op.end(),[](const std::pair<int,int>&a,const std::pair<int,int>&b){
      auto k=[](const std::pair<int,int>&o){ return mode==1? -kids[o.first] : mode==2? kids[o.first] : std::min(o.second,N-o.second); };
      return k(a)<k(b); });
  for(auto&o:op){ int c=o.first,y=o.second,p=par[c];
    f[c]=y; fre[y]=0; len_[d]=0; openk[p]--; bool was=opn[f[p]]; if(!openk[p]) opn[f[p]]=0;
    openk[c]=kids[c]; if(kids[c]) opn[y]=1;
    size_t sz=frontier.size(); for(int k=c+1;k<=m;k++) if(par[k]==c) frontier.push_back(k);
    int r= feas()? grow(placed+1):0;
    if(r==1) return 1;
    frontier.resize(sz); opn[y]=0; openk[p]++; opn[f[p]]=was; f[c]=-1; fre[y]=1; len_[d]=1;
    if(r<0) return -1; }
  return 0;
}
static int node(int i){                       // complete: nodes 1..m in order
  if(i>m) return 1;
  if(++cnt>lim) return -1;
  int p=par[i],x=f[p];
  std::vector<int> op;
  for(int d=N;d>=1;d--) if(len_[d]){ if(x+d<=N&&fre[x+d]) op.push_back(x+d); if(x-d>=1&&fre[x-d]) op.push_back(x-d); }
  for(int y: op){ int d=abs(y-x);
    if(twin[i]&&y>f[twin[i]]) continue;                    // equal branches, first numbers decreasing
    f[i]=y; fre[y]=0; len_[d]=0; openk[p]--; bool was=opn[x]; if(!openk[p]) opn[x]=0;
    openk[i]=kids[i]; if(kids[i]) opn[y]=1;
    int r= feas()? node(i+1):0;
    if(r==1) return 1;
    opn[y]=0; openk[p]++; opn[x]=was; f[i]=-1; fre[y]=1; len_[d]=1;
    if(r<0) return -1; }
  return 0;
}
static void reset(int b){ fre.reset(); len_.reset(); opn.reset(); for(int l=1;l<=N;l++){fre[l]=1; len_[l]=(l!=b);}
  for(int i=0;i<=m;i++){f[i]=-1; openk[i]=kids[i];} f[0]=0; if(m) opn[0]=1; cnt=0; }
static bool check(int b){ B u,w; for(int i=1;i<=m;i++){ int y=f[i],d=abs(y-f[par[i]]);
    if(y<1||y>N||u[y]||d<1||d>N||d==b||w[d]) return false;
    u[y]=1; w[d]=1; }
  return f[0]==0; }
static int solve(int b,int tries){
  for(int t=0;t<tries;t++){
    reset(b); mode=t%4; lim= 2000LL<<std::min(t/8,8); frontier.clear(); for(int k=1;k<=m;k++) if(par[k]==0) frontier.push_back(k);
    int r=grow(0); if(r==1){ if(!check(b)){puts("BAD CHECK");exit(1);} return 1; }
    reset(b); lim= t%4==3? (2000LL<<std::min(t/4,14)) : 2000; r=node(1);
    if(r==1){ if(!check(b)){puts("BAD CHECK");exit(1);} return 1; }
    if(r==0) return 0; }
  return -1;
}
int main(int argc,char**argv){
  int tries= argc>1? atoi(argv[1]):60; int show= argc>2;
  char tag[200]; long long inst=0,no=0,open_=0,trees=0;
  while(scanf("%199s %d",tag,&m)==2){ N=m+1; memset(kids,0,sizeof kids);
    for(int i=1;i<=m;i++){ if(scanf("%d",&par[i])!=1) return 1; kids[par[i]]++; }
    { std::vector<std::string> code(m+1);                      // shape of the subtree at each node
      for(int i=m;i>=0;i--){ std::vector<std::string> c; for(int k=i+1;k<=m;k++) if(par[k]==i) c.push_back(code[k]);
        std::sort(c.begin(),c.end()); code[i]="("; for(auto&x:c) code[i]+=x; code[i]+=")"; }
      for(int i=1;i<=m;i++){ twin[i]=0; for(int j=i-1;j>0;j--) if(par[j]==par[i]&&code[j]==code[i]){twin[i]=j;break;} } }
    int lo,hi; if(scanf("%d %d",&lo,&hi)!=2) return 1; trees++;
    for(int b=lo;b<=hi;b++){ inst++; int r=solve(b,tries);
      if(r==0){no++; printf("NO %s m=%d b=%d\n",tag,m,b);}
      if(r<0){open_++; printf("OPEN %s m=%d b=%d\n",tag,m,b);}
      if(r==1&&show){ printf("SOL %s b=%d :",tag,b); for(int i=0;i<=m;i++)printf(" %d",f[i]); printf("\n"); }
      fflush(stdout); } }
  printf("trees %lld, instances %lld, no %lld, gave up %lld\n",trees,inst,no,open_);
}
