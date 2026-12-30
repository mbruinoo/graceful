// compress.cpp: choose ONE graceful labelling per tree so that the pile compresses best (30 Dec 2026; the author's idea).
//   g++ -O3 -march=native -pthread -o compress compress.cpp && ./compress 12
// Enumerates all labellings (lengths N..1, left end a_l) of all trees on 5..M nodes, then for each code learns an
// adaptive model on sizes <M (hard EM: pick each tree's cheapest labelling, refit) and tests on size M.
// Also: least number of jumps (steps of the left end other than 0, +1) per tree.
// ./compress M dump DIR  writes the chosen and random piles (shift strings) of size M.
#include <bits/stdc++.h>
using namespace std;
typedef uint64_t u64;
static u64 mix(u64 x){x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);}
static u64 rooted(const int(*g)[16],const int*deg,int v,int p){u64 s=1;for(int i=0;i<deg[v];i++){int w=g[v][i];if(w!=p)s+=mix(rooted(g,deg,w,v));}return mix(s);}
static u64 canon(int n,const int*A){ // A[i] = left end of length n-1-i
  int g[16][16],deg[16]={0};
  for(int i=0;i<n-1;i++){int a=A[i],b=a+n-1-i;g[a][deg[a]++]=b;g[b][deg[b]++]=a;}
  int d[16],q[16],h=0,t=0,left=n;for(int v=0;v<n;v++){d[v]=deg[v];if(d[v]<=1)q[t++]=v;}
  while(left>2){int e=t;for(;h<e;h++){left--;int v=q[h];for(int i=0;i<deg[v];i++){int w=g[v][i];if(--d[w]==1)q[t++]=w;}}}
  u64 best=~0ULL;for(;h<t;h++)best=min(best,rooted(g,deg,q[h],-1));return best;}
struct Size{int n;vector<u64> lab;vector<size_t> start;vector<u64> key;}; // labellings grouped by tree
static inline void unpack(u64 x,int n,int*A){for(int i=0;i<n-1;i++)A[i]=(x>>(4*i))&15;}
static Size enumerate(int n){
  int N=n-1;int P=min(4,N-1);
  vector<array<int,4>> pre;vector<array<int,16>> comps;
  {int A[4],c[16];for(int i=0;i<n;i++)c[i]=i;
   function<void(int,vector<int>)> rec=[&](int i,vector<int>c){
     if(i==P){array<int,4>x{};for(int k=0;k<P;k++)x[k]=A[k];pre.push_back(x);array<int,16>y{};for(int k=0;k<n;k++)y[k]=c[k];comps.push_back(y);return;}
     int l=N-i;for(int a=0;a+l<=N;a++){int x=c[a],z=c[a+l];if(x==z)continue;vector<int>d=c;for(int&e:d)if(e==z)e=x;A[i]=a;rec(i+1,d);}};
   rec(0,vector<int>(c,c+n));}
  int TH=4;vector<unordered_map<u64,vector<u64>>> M(TH);atomic<size_t>next{0};vector<thread>th;
  for(int t=0;t<TH;t++)th.emplace_back([&,t]{
    int A[16];
    for(size_t j;(j=next++)<pre.size();){
      for(int k=0;k<P;k++)A[k]=pre[j][k];
      int c[16];for(int k=0;k<n;k++)c[k]=comps[j][k];
      function<void(int,int*,u64)> rec=[&](int i,int*c,u64 code){
        if(i==N){M[t][canon(n,A)].push_back(code);return;}
        int l=N-i;for(int a=0;a+l<=N;a++){int x=c[a],z=c[a+l];if(x==z)continue;int d[16];for(int k=0;k<n;k++)d[k]=c[k]==z?x:c[k];A[i]=a;rec(i+1,d,code|((u64)a<<(4*i)));}};
      u64 code=0;for(int k=0;k<P;k++)code|=(u64)A[k]<<(4*k);
      rec(P,c,code);
    }});
  for(auto&t:th)t.join();
  set<u64>keys;for(auto&m:M)for(auto&p:m)keys.insert(p.first);
  Size S;S.n=n;S.start.push_back(0);size_t tot=0;for(auto&m:M)for(auto&p:m)tot+=p.second.size();S.lab.reserve(tot);
  for(u64 k:keys){for(auto&m:M){auto it=m.find(k);if(it!=m.end()){S.lab.insert(S.lab.end(),it->second.begin(),it->second.end());vector<u64>().swap(it->second);}}
    sort(S.lab.begin()+S.start.back(),S.lab.end());S.start.push_back(S.lab.size());S.key.push_back(k);}
  return S;}
// ---- codes: each turns a labelling into (context, token) pairs
struct Tok{int ctx,t;};
static const int TB=64,CTX=1<<20;
static int code_len(int id,int n,const int*A,Tok*out){
  int N=n-1,L=0;
  if(id<=9){ // shift string, several contexts
    int h1=40,h2=40,h3=40;
    for(int i=1;i<N;i++){int t=A[i]-A[i-1]+20,l=N-i,a=A[i-1];int c=0;
      switch(id){case 0:c=0;break;case 1:c=h1;break;case 2:c=h1*64+h2;break;case 3:c=h1*4096+h2*64+h3;break;
        case 4:c=h1*4+l%2;break;case 5:c=h1*4+l%3;break;case 6:c=h1*4+l%4;break;
        case 7:c=h1*4+a%2;break;case 8:c=h1*4+a%3;break;case 9:c=h1*4+a%4;break;}
      out[L++]={c,t};h3=h2;h2=h1;h1=t;}
  } else if(id==10){ // midpoint offset 2a+l-N, one step of memory
    int h=63;for(int i=1;i<N;i++){int t=2*A[i]+(N-i)-N+32;out[L++]={h,t};h=t;}
  } else { // walk (11) and by-node (12) codes
    int g[16][16],deg[16]={0};for(int i=0;i<N;i++){int a=A[i],b=a+N-i;g[a][deg[a]++]=b;g[b][deg[b]++]=a;}
    for(int v=0;v<n;v++)sort(g[v],g[v]+deg[v]);
    if(id==11){ // depth first from node 0, difference child - parent, 0 = go back
      int h=63;function<void(int,int)>go=[&](int v,int p){for(int i=0;i<deg[v];i++){int w=g[v][i];if(w==p)continue;int t=w-v+32;out[L++]={h,t};h=t;go(w,v);}out[L++]={h,32};h=32;};go(0,-1);
    } else { // for v = 0..N: the lengths up to larger neighbours in turn, 0 = next node
      int h=63;for(int v=0;v<n;v++){for(int i=0;i<deg[v];i++)if(g[v][i]>v){int t=g[v][i]-v;out[L++]={h,t};h=t;}if(v<N){out[L++]={h,0};h=0;}}
    }
  }
  return L;}
static const char*NAMES[]={"shift, no memory","shift, 1 step","shift, 2 steps","shift, 3 steps","shift + length mod 2","shift + length mod 3","shift + length mod 4",
 "shift + left end mod 2","shift + left end mod 3","shift + left end mod 4","midpoint offset","walk of the tree","node by node"};
static bool SHUF=false;
static int tokens(int id,int n,u64 x,Tok*o){
  int A[16];unpack(x,n,A);
  if(!SHUF)return code_len(id,n,A,o);
  // control: the steps of this labelling in shuffled order (contexts rebuilt from the shuffled string)
  int N=n-1,s[16],m=N-1;for(int i=1;i<N;i++)s[i-1]=A[i]-A[i-1];
  u64 r=mix(x*31+n);for(int i=m-1;i>0;i--){r=mix(r);swap(s[i],s[r%(i+1)]);}
  int B[16];B[0]=A[0];for(int i=1;i<N;i++)B[i]=B[i-1]+s[i-1];
  return code_len(id,n,B,o);}
struct Model{int K;unordered_map<int,array<uint32_t,TB+1>> m; vector<float> lg;
  void fit(int id,const vector<pair<int,u64>>&ch,int k){K=k;m.clear();Tok o[64];
    for(auto&p:ch){int L=tokens(id,p.first,p.second,o);for(int i=0;i<L;i++){auto&c=m[o[i].ctx];c[o[i].t]++;c[TB]++;}}}
};
// dense cost tables for speed: context -> row
struct Tab{vector<int> row;vector<float> v;float dflt;
  Tab(const Model&M,int id){int mx=id==3?64*4096:id==2?4096+64:256+8; row.assign(mx,-1);int r=0;
    for(auto&p:M.m){row[p.first]=r++;const auto&c=p.second;for(int t=0;t<TB;t++)v.push_back(-log2((c[t]+0.1)/(c[TB]+0.1*M.K)));}
    dflt=log2((double)M.K);}
  inline float cost(const Tok*o,int L,float bound)const{float b=0;for(int i=0;i<L;i++){int r=row[o[i].ctx];b+=r<0?dflt:v[(size_t)r*TB+o[i].t];if(b>=bound)return b;}return b;}};
static size_t pick_one(const Tab&T,int id,const Size&S,size_t k,float&best){
  best=1e30;size_t bi=S.start[k];Tok o[64];
  for(size_t j=S.start[k];j<S.start[k+1];j++){int L=tokens(id,S.n,S.lab[j],o);float c=T.cost(o,L,best);if(c<best){best=c;bi=j;}}
  return bi;}
static double pick_all(const Tab&T,int id,const Size&S,vector<u64>&out){
  size_t K=S.key.size();out.assign(K,0);vector<float>c(K);atomic<size_t>nx{0};vector<thread>th;
  for(int t=0;t<4;t++)th.emplace_back([&]{for(size_t k;(k=nx++)<K;){size_t j=pick_one(T,id,S,k,c[k]);out[k]=S.lab[j];}});
  for(auto&t:th)t.join();double s=0;for(float x:c)s+=x;return s/K;}
int main(int argc,char**argv){
  int M=atoi(argv[1]);bool dump=argc>2&&string(argv[2])=="dump";
  vector<Size>S;for(int n=5;n<=M;n++){S.push_back(enumerate(n));fprintf(stderr,"n=%d trees %zu labellings %zu\n",n,S.back().key.size(),S.back().lab.size());}
  Size&te=S.back();
  printf("== %d nodes: trees %zu, labellings %zu, floor %.2f bits per tree\n",M,te.key.size(),te.lab.size(),log2((double)te.key.size()));
  // jumps
  for(auto&s:S){map<int,int>H;for(size_t k=0;k<s.key.size();k++){int best=99;for(size_t j=s.start[k];j<s.start[k+1]&&best;j++){int A[16],c=0;unpack(s.lab[j],s.n,A);for(int i=1;i<s.n-1;i++){int d=A[i]-A[i-1];c+=d!=0&&d!=1;}best=min(best,c);}H[best]++;}
    printf("least jumps, %d nodes:",s.n);for(auto&p:H)printf(" %d:%d",p.first,p.second);printf("\n");}
  { size_t one=0; for(auto&s:S)for(u64 x:s.lab){int A[16],c=0;unpack(x,s.n,A);for(int i=1;i<s.n-1;i++){int d=A[i]-A[i-1];c+=d!=0&&d!=1;}one+=c==1;}
    printf("labellings (all trees, all sizes) with exactly one jump: %zu\n",one); }
  if(dump){FILE*f=fopen((string(argv[3])+"/jumps"+to_string(M)+".txt").c_str(),"w");for(size_t k=0;k<te.key.size();k++){int best=99;u64 bx=0;for(size_t j=te.start[k];j<te.start[k+1];j++){int A[16],c=0;unpack(te.lab[j],M,A);for(int i=1;i<M-1;i++){int d=A[i]-A[i-1];c+=d!=0&&d!=1;}if(c<best){best=c;bx=te.lab[j];}}
      int A[16];unpack(bx,M,A);fprintf(f,"%d",best);for(int i=0;i<M-1;i++)fprintf(f," %d",A[i]);fprintf(f,"\n");}fclose(f);}
  fflush(stdout);
  vector<int>ids;for(int i=0;i<13;i++)ids.push_back(i);
  if(dump)ids={1,2,3};
  for(int shuf=0;shuf<(dump?1:2);shuf++)for(int id:ids){
    if(shuf&&!(id==1||id==2||id==3))continue;
    SHUF=shuf;int K=id==0||id<=9?2*M:id==10?2*M:id==11?2*M:M;
    double best=1e30,rnd=0;vector<u64>bestpick,rndpick;Model bm;
    for(int seed=0;seed<3;seed++){
      mt19937_64 r(seed+1);vector<pair<int,u64>>ch;
      for(size_t z=0;z+1<S.size();z++)for(size_t k=0;k<S[z].key.size();k++)ch.push_back({S[z].n,S[z].lab[S[z].start[k]+r()%(S[z].start[k+1]-S[z].start[k])]});
      Model md;md.fit(id,ch,K);
      // random labelling of the test size under a model of random labellings
      {Tab T(md,id);Tok o[64];double s=0;for(size_t k=0;k<te.key.size();k++){u64 x=te.lab[te.start[k]+r()%(te.start[k+1]-te.start[k])];int L=tokens(id,M,x,o);s+=T.cost(o,L,1e30);}if(!seed)rnd=s/te.key.size();}
      for(int it=0;it<15;it++){
        Tab T(md,id);vector<pair<int,u64>>nw;
        for(size_t z=0;z+1<S.size();z++){vector<u64>p;pick_all(T,id,S[z],p);for(u64 x:p)nw.push_back({S[z].n,x});}
        if(nw==ch)break;ch=nw;md.fit(id,ch,K);}
      Tab T(md,id);vector<u64>p;double got=pick_all(T,id,te,p);
      if(got<best){best=got;bestpick=p;}
    }
    double fl=log2((double)te.key.size());
    printf("%-9s %-24s random %7.2f  best choice %7.2f  gap %6.2f  gap/node %.3f\n",shuf?"SHUFFLED":"",NAMES[id],rnd,best,best-fl,(best-fl)/M);fflush(stdout);
    if(dump){string fn=string(argv[3])+"/chosen"+to_string(M)+"_c"+to_string(id)+".txt";FILE*f=fopen(fn.c_str(),"w");
      for(u64 x:bestpick){int A[16];unpack(x,M,A);for(int i=0;i<M-1;i++)fprintf(f,"%d%c",A[i],i==M-2?'\n':' ');}fclose(f);
      if(id==1){fn=string(argv[3])+"/random"+to_string(M)+".txt";f=fopen(fn.c_str(),"w");mt19937_64 r(5);for(size_t k=0;k<te.key.size();k++){int A[16];unpack(te.lab[te.start[k]+r()%(te.start[k+1]-te.start[k])],M,A);for(int i=0;i<M-1;i++)fprintf(f,"%d%c",A[i],i==M-2?'\n':' ');}fclose(f);}}
  }
}
