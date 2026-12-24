// For pairs without a usable cut: every allowed demand, first through every cut (the proof of Lemma 1 read demand by demand), then by search.
// dem baddemands n pairsfile|all [budget tries]     baddemands: the BAD lines of base.cpp, all sizes 14..30 (31 and more: J holds, allowed = met)
#include "wide.h"
#include <omp.h>
#include <unordered_map>
#include <map>
#include <fstream>
#include <iostream>
#include <sstream>
std::unordered_map<str,std::vector<uint16_t>> badm; // word -> v*32+t -> unsettled demands
const int NMIN=14;
struct Piece{ Tree T; int n; const std::vector<uint16_t>*b; Piece(){} Piece(const str&w):T(w){n=T.n;auto i=badm.find(w);b=i==badm.end()?nullptr:&i->second;}
  uint16_t met(const Allow&A,int t)const{uint16_t m=allowmask(A,t);if(b)m&=~(*b)[A.v*32+t];return m;}};
// turn a 16-bit set of demands at place t inside out / backwards
inline int fl(int wi,int size){return (2-(wi&2))|(((wi&1)+size-1)&1);}
// add to got[t] the demands of (T,v) met by a cut after c letters, v right of it. Bits f*4+l, index 0 where there is no wish
void bycut(const str&w,const Tree&T,int c,const std::vector<int>&vs,std::vector<uint16_t>&got){
  int cn[2]={0,0};for(int x=0;x<T.n;x++)if(T.step[x]<c)cn[T.side[x]]++;
  int yn[2]={T.sz[0]-cn[0],T.sz[1]-cn[1]};if(cn[0]<7||cn[1]<7||yn[0]<7||yn[1]<7)return;
  int nx=cn[0]+cn[1],ny=T.n-nx;if(nx<NMIN||ny<NMIN)return;
  int P=(c-1)&1,Q=1-P;bool any=false;for(int v:vs)if(T.step[v]>=c+1)any=true;if(!any)return;
  Piece X(w.substr(0,c)),Y(w.substr(c));int L=T.L,sl=(L-1)&1;
  Allow AX(X.T.w,c-1);uint8_t xok[2]={0xF,0xF}; // xok[pi]: first wishes f for which z is met at every depth d<=Q_y-6 of parity pi
  for(int d=0;d<=yn[Q]-6;d++){ if(d>cn[P]-1){xok[d&1]=0;continue;}
    uint16_t m=X.met(AX,cn[P]-1-d);uint8_t f4=0;for(int f=0;f<4;f++)if((m>>(f*4)&1)||(f>=2&&(m>>((f^2)*4)&1)))f4|=1<<f;xok[d&1]&=f4;}
  if(!xok[0]&&!xok[1])return;
  for(int v:vs){ if(T.step[v]<c+1)continue;int R=T.side[v];int vy=v<L?v-c:Y.T.lf[T.step[v]-c];Allow AY(Y.T.w,vy);bool nl=T.step[v]==L-1;
    int S=T.sz[R];
    for(int tt=cn[R];tt<S;tt++){uint16_t m=Y.met(AY,tt-cn[R]);uint16_t r=0;
      for(int pi=0;pi<2;pi++){uint8_t f4=xok[pi];if(!f4)continue;int row=m>>((2|pi)*4)&15;
        for(int l=0;l<(nl?1:4);l++){int ly=nl?0:((l&2)|((l+cn[sl])&1));bool g=(row>>ly&1)||(!nl&&!(l&2)&&(row>>(ly^2)&1));if(g)for(int f=0;f<4;f++)if(f4>>f&1)r|=1<<(f*4+l);}}
      if(!r)continue;got[v*64+tt]|=r;
      uint16_t q=0;for(int f=0;f<4;f++)for(int l=0;l<(nl?1:4);l++)if(r>>(f*4+l)&1)q|=1<<(fl(f,T.sz[0])*4+(nl?0:fl(l,T.sz[sl])));
      got[v*64+S-1-tt]|=q;}}}
int main(int c,char**a){int n=atoi(a[2]);long bud=c>4?atol(a[4]):300;int tries=c>5?atoi(a[5]):1000;
  {std::ifstream f(a[1]);str l;while(std::getline(f,l)){if(l.compare(0,3,"BAD"))continue;std::istringstream i(l);str q,w;int v,t,fw,lw;i>>q>>w>>v>>t>>fw>>lw;if(nodes(w)>=31)continue;
    int k=(fw<0?0:fw*4)+(lw<0?0:lw);auto&b=badm[w];if(b.empty())b.assign(32*32,0);b[v*32+t]|=1<<k;
    str m(w.rbegin(),w.rend());Tree T(w),M(m);int mv=v<T.L?T.L-1-v:M.lf[T.L-1-T.step[v]];int k2=(lw<0?0:lw*4)+(fw<0?0:fw);auto&b2=badm[m];if(b2.empty())b2.assign(32*32,0);b2[mv*32+t]|=1<<k2;}}
  std::vector<std::pair<str,std::vector<int>>> W;
  if(str(a[3])=="all")words(n,[&](const str&w){Tree T(w);std::vector<int>v(T.n);for(int i=0;i<T.n;i++)v[i]=i;W.push_back({w,v});});
  else{std::ifstream f(a[3]);str k;std::map<str,std::vector<int>>m;while(f>>k){size_t p=k.find_first_of("LN");str w=k.substr(0,p);int s=atoi(k.c_str()+p+1);Tree T(w);m[w].push_back(k[p]=='N'?s:T.lf[s]);}for(auto&p:m)W.push_back(p);}
  long dem=0,left=0,lab=0,open=0,viol=0,pairs=0;double t0=omp_get_wtime();
  #pragma omp parallel reduction(+:dem,left,lab,open,viol,pairs)
  {Search S;S.rng.seed(4242+omp_get_thread_num());
  #pragma omp for schedule(dynamic,8)
  for(size_t i=0;i<W.size();i++){const str&w=W[i].first;auto&vs=W[i].second;Tree T(w);pairs+=vs.size();int L=T.L;
    std::vector<uint16_t> need(T.n*64,0),exm(T.n*64,0),got(T.n*64,0),got2(T.n*64,0);
    for(int v:vs){Allow A(w,v);uint16_t full=(T.step[v]==0?0xF:0xFFFF)&(T.step[v]==L-1?0x1111:0xFFFF);for(int t=0;t<T.sz[T.side[v]];t++){uint16_t m=allowmask(A,t);need[v*64+t]=m;exm[v*64+t]=full&~m;dem+=__builtin_popcount(m);}}
    str mw(w.rbegin(),w.rend());Tree M(mw);std::vector<int> mv;for(int v:vs)mv.push_back(v<L?L-1-v:M.lf[L-1-T.step[v]]);
    for(int k=1;k<L;k++){bycut(w,T,k,vs,got);bycut(mw,M,k,mv,got2);}
    for(size_t j=0;j<vs.size();j++){int v=vs[j];for(int t=0;t<T.sz[T.side[v]];t++){uint16_t g=got[v*64+t],h=got2[mv[j]*64+t];
      for(int f=0;f<4;f++)for(int l=0;l<4;l++)if(h>>(l*4+f)&1)g|=1<<(f*4+l);
      if(g&exm[v*64+t])viol++;need[v*64+t]&=~g;}}
    for(int v:vs)for(int t=0;t<T.sz[T.side[v]];t++)left+=__builtin_popcount(need[v*64+t]);
    auto cover=[&](bool io){int p0=S.pl[0],p1=S.pl[L-1];int s0=T.sz[0],s1=T.sz[(L-1)&1];if(io){p0=s0-1-p0;p1=s1-1-p1;}
      int F=wishset(p0,s0),G=wishset(p1,s1);
      for(int v:vs){int p=S.pl[v];if(io)p=T.sz[T.side[v]]-1-p;uint16_t m=0;int F1=T.step[v]==0?1:F,G1=T.step[v]==L-1?1:G;for(int f=0;f<4;f++)if(F1>>f&1)m|=G1<<(4*f);
        need[v*64+p]&=~m;if(exm[v*64+p]&m)viol++;}};
    for(int v:vs)for(int t=0;t<T.sz[T.side[v]];t++)for(int k=0;k<16;k++)if(need[v*64+t]>>k&1){int fw=T.step[v]==0?-1:k>>2,lw=T.step[v]==L-1?-1:k&3;
      int r=S.run(T,v,t,fw,lw,bud,tries);if(r==1){if(!S.valid())abort();lab++;cover(false);cover(true);if(need[v*64+t]>>k&1)abort();}
      else{open++;need[v*64+t]&=~(1<<k);
        #pragma omp critical
        printf("BAD %s %d %d %d %d %s\n",w.c_str(),v,t,fw,lw,r==0?"impossible":"open");}}
  }}
  printf("n=%d words %zu pairs %ld demands %ld not by a cut %ld labellings found by search %ld open %ld excluded-but-met %ld  %.1fs\n",n,W.size(),pairs,dem,left,lab,open,viol,omp_get_wtime()-t0);}
