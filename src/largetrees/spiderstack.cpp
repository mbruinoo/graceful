// Alpha-labellings of spiders with long bare legs by stacking (30 Dec 2026).
// Each leg is one bare path, or two (split after node a). Pieces and the centre are placed in an order; each boundary
// between neighbours gets exactly one cut edge. A bare path's end places add to floor((n-1)/2), so everything is exact.
// Search: annealing over (order, splits); the matching of cut edges to boundaries is solved exactly (min cost).
//   ./spiderstack l1 l2 ... lk            -> prints a certificate or the best cost found
//   ./spiderstack -s k nmin nmax trials mode seed   random spiders; mode 0 comparable (max<=1.3 min), 1 any
#include <bits/stdc++.h>
using namespace std;
struct State{ vector<int> ord; vector<int> a; };   // ids: 0 centre, 2i+1 near piece of leg i, 2i+2 far piece
static int K; static vector<int> L;
static int len(const State&s,int id){ if(!id) return 1; int i=(id-1)/2, f=(id-1)&1; return f? L[i]-s.a[i] : (s.a[i]?s.a[i]:L[i]); }
static int MU=0; // margin asked of every place (env MARGIN)
static int out(int p,int hi,int mu=-1){ if(mu<0) mu=MU; return p<mu?mu-p:(p>hi-mu?p-(hi-mu):0); }
static int exc(int n,int p){ return (n%4==1 && n>1 && p==n/4)?1:0; }
struct Geo{ int N[40],N0[40],pos[40],M[40],n; };
static int evalS(const State&s, vector<pair<int,int>>*cert){
  Geo g; int N=0,N0=0, B=(int)s.ord.size()-1;
  for(int q=0;q<=B;q++){ int id=s.ord[q]; g.pos[id]=q; g.N[id]=N; g.N0[id]=N0;
    int n=len(s,id), c0;
    if(!id) c0=1; else { int i=(id-1)/2; int st=((id-1)&1)? s.a[i]+1:1; c0=(st%2==0)? (n+1)/2 : n/2; }
    N+=n; N0+=c0; g.M[q]=N; }
  // node j of the leg in block id, asked global place P: violation
  auto cnt=[&](int st,int n,int c){ return (st%2==c)? (n+1)/2 : n/2; };
  const int INF=1<<29; int full=1<<B;
  vector<int> dp(full,INF), nx; dp[0]=0; vector<vector<int>> from(K, vector<int>(full,-1));
  for(int i=0;i<K;i++){
    vector<pair<int,int>> opt; // (mask, cost)
    int idA=2*i+1, a=s.a[i]? s.a[i]:L[i], qu=g.pos[0], qa=g.pos[idA];
    int lo=min(qu,qa), hi=max(qu,qa);
    for(int b=lo;b<hi;b++){
      int c=1; int P=g.M[b]-1-g.N0[0];          // node 1, colour 1
      int Nc=g.N[idA]-g.N0[idA]; int p=P-Nc;
      int half=(a-1)/2; int tm=(b==qu||b==qu-1)?0:MU; int cost=out(p,half,tm); if(!cost) cost+=exc(a,p);
      if(!s.a[i]){ opt.push_back({1<<b,cost}); continue; }
      // other end of near piece: node a
      int pa=half-p; int ca=a%2; int Na= ca? g.N[idA]-g.N0[idA] : g.N0[idA];
      // if pa leaves its colour, count it
      cost+=out(pa,cnt(1,a,ca)-1,tm);
      int Pa=Na+pa; (void)c;
      int idE=2*i+2, qe=g.pos[idE], e=L[i]-a;
      int l2=min(qa,qe), h2=max(qa,qe);
      for(int b2=l2;b2<h2;b2++){ if(b2==b) continue;
        int P2=g.M[b2]-1-Pa; int c2=(a+1)%2; int N2= c2? g.N[idE]-g.N0[idE] : g.N0[idE];
        int p2=P2-N2; int h=(e-1)/2; int co=out(p2,h); if(!co) co+=exc(e,p2);
        opt.push_back({(1<<b)|(1<<b2), cost+co}); }
    }
    nx.assign(full,INF);
    for(int m=0;m<full;m++){ if(dp[m]>=INF) continue;
      for(int o=0;o<(int)opt.size();o++){ int mm=opt[o].first; if(m&mm) continue; int v=dp[m]+opt[o].second;
        if(v<nx[m|mm]){ nx[m|mm]=v; from[i][m|mm]=mm; } } }
    dp.swap(nx);
  }
  int r=dp[full-1];
  if(cert && r<INF){ cert->clear(); int m=full-1; vector<int> ms(K); for(int i=K-1;i>=0;i--){ ms[i]=from[i][m]; m^=ms[i]; }
    for(int i=0;i<K;i++) cert->push_back({ms[i],0}); }
  return r;
}
static mt19937 rng(1);
static int R(int n){ return rng()%n; }
static State init(){ State s; s.a.assign(K,0); s.ord.push_back(0); for(int i=0;i<K;i++) s.ord.push_back(2*i+1);
  shuffle(s.ord.begin(),s.ord.end(),rng); return s; }
static void split(State&s,int i,int a){
  if(!s.a[i] && a){ s.ord.insert(s.ord.begin()+R(s.ord.size()+1),2*i+2); }
  else if(s.a[i] && !a){ s.ord.erase(find(s.ord.begin(),s.ord.end(),2*i+2)); }
  s.a[i]=a; }
static State move_(State s,int maxsplit){
  int t=R(10);
  if(t<4){ int x=R(s.ord.size()), y=R(s.ord.size()); int v=s.ord[x]; s.ord.erase(s.ord.begin()+x); s.ord.insert(s.ord.begin()+y%(s.ord.size()+1),v); }
  else if(t<5){ int x=R(s.ord.size()), y=R(s.ord.size()); swap(s.ord[x],s.ord[y]); }
  else { int i=R(K); int nsp=0; for(int v:s.a) nsp+=v>0;
    if(!s.a[i]){ if(nsp<maxsplit) split(s,i,1+R(L[i]-1)); }
    else if(t==5) split(s,i,0);
    else if(t==6) split(s,i,1+R(L[i]-1));
    else { int d=(R(2)?1:-1)*(1+R(t==7?3:max(1,L[i]/8))); s.a[i]=min(L[i]-1,max(1,s.a[i]+d)); } }
  return s; }
static int solve(State&best,int restarts,int iters,int maxsplit){
  int bc=1<<29;
  for(int r=0;r<restarts;r++){ State s=init(); int c=evalS(s,0); double T=20;
    for(int it=0;it<iters;it++){ State t=move_(s,maxsplit); int d=evalS(t,0);
      if(d<=c || (d<(1<<29) && (rng()%1000000) < 1000000*exp((c-d)/T))){ s=t; c=d; }
      if(c<bc){bc=c;best=s;} if(bc==0) return 0;
      if(it%200==199) T=max(0.7,T*0.85); } }
  return bc; }
static void show(const State&s){ printf("order:"); for(int id:s.ord){ if(!id) printf(" u"); else printf(" %c%d(%d)",(id-1)&1?'E':'A',(id-1)/2,len(s,id)); } printf("\n"); }
int main(int argc,char**argv){
  if(getenv("MARGIN")) MU=atoi(getenv("MARGIN"));
  if(argc>1 && string(argv[1])=="-b"){ // batch: one leg vector per input line; prints SCHEME lines: order | b,b2 per leg
    int restarts=atoi(argv[2]); string line; while(getline(cin,line)){ istringstream is(line); L.clear(); int x; while(is>>x) L.push_back(x); K=L.size(); if(!K) continue;
      State b; int c=solve(b,restarts,6000,min(K,16-K)); if(c){ printf("NONE %d\n",c); fflush(stdout); continue; }
      vector<pair<int,int>> ce; evalS(b,&ce); vector<int> pos(2*K+1,-1); printf("SCHEME"); for(int q=0;q<(int)b.ord.size();q++){ printf(" %d",b.ord[q]); pos[b.ord[q]]=q; } printf(" |");
      for(int i=0;i<K;i++){ int m=ce[i].first; int q1=-1,q2=-1; for(int q=0;q<20;q++) if(m>>q&1){ if(q1<0) q1=q; else q2=q; }
        if(q2>=0){ int lo=min(pos[0],pos[2*i+1]), hi=max(pos[0],pos[2*i+1]); // which of the two is the centre edge: decided by the LP
        } printf(" %d,%d",q1,q2); } printf("\n"); fflush(stdout); }
    return 0; }
  if(argc>1 && string(argv[1])=="-s"){
    K=atoi(argv[2]); int nmin=atoi(argv[3]), nmax=atoi(argv[4]), tr=atoi(argv[5]), mode=atoi(argv[6]); rng.seed(atoi(argv[7]));
    int maxsplit=min(K,(16-K)); int ok=0; vector<int> nsplit(K+1,0); time_t t0=time(0);
    for(int t=0;t<tr;t++){ int n=nmin+R(nmax-nmin+1); vector<double> w(K); double S=0;
      for(auto&x:w){ x= mode==0? 1+0.3*(R(1000)/1000.0) : -log((R(1000)+1)/1001.0); S+=x; }
      L.assign(K,0); for(int i=0;i<K;i++) L[i]=max(2,(int)llround((n-1)*w[i]/S)); sort(L.begin(),L.end());
      State b; int c=solve(b,30,6000,maxsplit);
      if(!c){ ok++; int ns=0; for(int v:b.a) ns+=v>0; nsplit[ns]++; }
      else { printf("FAIL cost %d legs",c); for(int x:L) printf(" %d",x); printf("\n"); fflush(stdout); }
      if(time(0)-t0>150){ tr=t+1; break; } }
    printf("k=%d mode=%d: %d/%d solved; by number of split legs:",K,mode,ok,tr); for(int x:nsplit) printf(" %d",x); printf("\n"); return 0; }
  for(int i=1;i<argc;i++) L.push_back(atoi(argv[i])); K=L.size();
  State b; int c=solve(b,200,6000,min(K,16-K)); printf("cost %d\n",c); if(!c){ show(b); vector<pair<int,int>> ce; evalS(b,&ce); for(int i=0;i<K;i++){ printf("leg %d len %d a %d boundaries",i,L[i],b.a[i]); for(int q=0;q<16;q++) if(ce[i].first>>q&1) printf(" %d",q); printf("\n"); } }
}
