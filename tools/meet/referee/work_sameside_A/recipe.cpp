#include "lns.h"
#include "fastcut.h"
// The proof run literally: random trees of the class, random allowed demand; cut as in Lemma 1 into pieces of >= 31 nodes, ask y, read off d, ask x, join. 
struct Dm{int t,a,b;};
int flipq(int q,int size){ return q<0?-1: (((q>>1)^1)<<1) | (((q&1)^(size-1))&1);}
Rng r{88172645463325252ull}; long nbase=0,ncut=0; map<int,int> nocut; string why;
bool ok_dem(const Tree&T,int v,Dm d){return allowed(T,v,d.t,d.a,d.b);}
bool build(const string&w,int v,Dm d,vector<int>&out);
bool one(const Tree&T,const string&w,int v,Dm d,int dir,int c,const string&z,vector<int>&out){ int n=T.n,L=T.L,s=T.step[v]; bool lf=T.isleaf[v]; int sz=dir?L-1-s:s;
      ncut++; Tree Z(z),X(z.substr(0,c)),Y(z.substr(c)); int vz=lf?Z.leafof[sz]:sz; Dm e=dir?Dm{d.t,d.b,d.a}:d; int R=Z.side[vz],Rx=X.sz[R],Rw=Z.sz[R],Q=c&1,P=1-Q,Px=X.sz[P],Qx=X.sz[Q]; int sA=Z.sz[0],lb=Z.side[L-1],sB=Z.sz[lb]; int vy=lf?Y.leafof[sz-c]:sz-c;
      for(int fl=0;fl<2;fl++){ Dm g=fl?Dm{Rw-1-e.t,flipq(e.a,sA),flipq(e.b,sB)}:e; if(g.t<Rx)continue;
        for(int pi=0;pi<2;pi++){ Dm dy{g.t-Rx,2|pi,g.b<0?-1:(g.b&2)|((g.b^X.sz[lb])&1)}; if(!ok_dem(Y,vy,dy))continue; Dm dx{Px-1-pi,g.a,-1}; if(!ok_dem(X,c-1,dx))continue; // same parity of depth
          vector<int> py,px; if(!build(Y.w,vy,dy,py))return false; int dd=py[0]; if(dd>=Px){why="depth not there";return false;} dx.t=Px-1-dd; if(!ok_dem(X,c-1,dx)){why="x not allowed";return false;} if(!build(X.w,c-1,dx,px))return false;
          vector<int> pz(n); for(int i=0;i<X.n;i++){int a=X.isleaf[i]?Z.leafof[X.step[i]]:X.step[i];pz[a]=px[i];} for(int i=0;i<Y.n;i++){int a=Y.isleaf[i]?Z.leafof[Y.step[i]+c]:Y.step[i]+c;pz[a]=py[i]+X.sz[Z.side[a]];}
          if(fl)for(int i=0;i<n;i++)pz[i]=Z.sz[Z.side[i]]-1-pz[i];
          out.assign(n,0); for(int i=0;i<n;i++){int a=Z.step[i],b=dir?L-1-a:a;out[Z.isleaf[i]?T.leafof[b]:b]=pz[i];} return true; } }
      why="no parity at the cut"; return false; }
bool build(const string&w,int v,Dm d,vector<int>&out){ Tree T(w); int n=T.n,L=T.L,s=T.step[v]; bool lf=T.isleaf[v];
  // n >= 62: pieces of >= 31 nodes, as in the proof. 38..: any usable cut into pieces of >= 20 nodes is tried first (a small piece may fail, then the next cut).
  int low=n>=80?31:20; if(n>=38){ vector<pair<int,int>> cs; Ctx C[2]; string zs[2]={w,string(w.rbegin(),w.rend())};
    for(int dir=0;dir<2;dir++){C[dir].set(zs[dir]);int sz=dir?L-1-s:s;for(int c=4;c<=L-4;c++){int x=C[dir].pe[c]+C[dir].po[c];if(x>=low&&n-x>=low&&C[dir].usable(sz,lf,c))cs.push_back({dir,c});}}
    if(n>=80&&cs.empty()){nocut[n]++;why="no cut";return false;}
    for(int i=(int)cs.size()-1;i>0;i--)swap(cs[i],cs[r()%(i+1)]);
    if(n>=80)cs.resize(1); else if(cs.size()>5)cs.resize(5);
    for(auto&q:cs){ if(one(T,w,v,d,q.first,q.second,zs[q.first],out))return true; if(n>=80)return false; } }
  nbase++; if(n>55){why="too large for the direct search "+to_string(n);return false;}
  Lns D(T,r); long mv=30000; for(int k=0;k<(n<31?4:8);k++,mv*=2){D.zig();if(D.find(v,d.t,d.a,d.b,mv,k%2?0.9:0.55,[](vector<int>&){})){out=D.pl;return true;}} why="direct search gave up at "+to_string(n)+" "+w; return false; }
int main(int c,char**a){ r.s^=(u64)atoi(a[1])*2654435761u; double lim=atof(a[2]); auto t0=chrono::steady_clock::now(); long ok=0,tot=0; map<string,int> fails; int lo=999,hi=0;
  while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<lim){ int n=96+r()%105; string w; do{w.clear();int k=0,p=r()%2;double q=r()%4==0?(r()%2?0.03:0.97):r.f();while(k<n){int i=w.size();if(((i&1)==p&&r.f()<q)||(i==0&&r()%2)||k==n-1){w+='0';k++;}else{w+='1';k+=2;}}}while(!inS(w)||nn(w)!=n);
    Tree T(w); int v=r()%n,R=T.sz[T.side[v]]; Dm d; do{int z=r()%5;d.t=z==0?0:z==1?R-1:r()%R;d.a=T.step[v]?r()%4:-1;d.b=T.step[v]!=T.L-1?r()%4:-1;}while(!ok_dem(T,v,d)); vector<int>o; tot++; 
    if(build(w,v,d,o)){ // sides and places > 64 bits: checked with plain arrays
      bool g=isalpha_lab(T,o)&&o[v]==d.t; auto in=[&](int x,int q){int S=T.sz[T.side[x]];return q<0||((o[x]&1)==(q&1)&&((q>>1)?o[x]<S-5:o[x]>=5));}; g=g&&in(0,d.a)&&in(T.L-1,d.b); if(!g){printf("WRONG OUTPUT %s v%d t%d %d %d\n",w.c_str(),v,d.t,d.a,d.b);return 1;} ok++;lo=min(lo,n);hi=max(hi,n);} else fails[why.substr(0,32)]++; }
  printf("seed %s: requests %ld built and checked %ld (n %d..%d), cuts %ld, direct pieces %ld;",a[1],tot,ok,lo,hi,ncut,nbase); for(auto&f:fails)printf(" [%s: %d]",f.first.c_str(),f.second); puts(""); }
