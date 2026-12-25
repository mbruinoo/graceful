// all words of n nodes of the class: which have a node v without a cut that meets U1-U5 and has two good pieces?
// good = at least 7 nodes on each side, and 31 or more nodes, or 18 to 30 nodes and no open demand for that node in my own tables.
// The word is read from the left with the two side sizes fixed; a pair is dropped as soon as what is read proves a good cut.
// usage: sweep OPENFILE n PRE   PRE=1 (n>=65): only pairs (w,v) that have a cut with |R_x-R_y|<=5 and a left piece of <=30 nodes;
// the others have a good cut by win.cpp. Output: words with a pair left (stdout), counts (stderr).
#include "lem1.h"
#include <unordered_set>
#include <unordered_map>
#include <set>
static std::unordered_set<u64> badPair; static std::unordered_map<u64,int> badPre; // prefix of an open piece with its side sizes -> 1 joining node open, 2 other node open
static int n,PRE; static u64 pk(u32 key,int v){ return (u64)key*64+v; } static u64 qk(u32 key,int m0,int m1){ return ((u64)key<<12)|(m0<<6)|m1; }
static const int CM=80;
struct St{ int l=0; char a[CM]; unsigned char c0[CM+1],c1[CM+1],Z[CM+1]; signed char lz[CM+1]; int cur[2]={0,0},mx[2]={0,0}; bool fut[2]={false,false}; bool chk=false; int nu=0; unsigned char un[2*CM]; };
struct Run{ int M[2]; long nodes=0,full=0,left=0; std::vector<std::string> out;
  bool bigX(const St&S,int c,int v){ int a=S.c0[c],b=S.c1[c]; if(a<7||b<7||a+b<18) return false; if(a+b>30) return true; u32 k=1; for(int i=0;i<c;i++) k=k*2+S.a[i]; return !badPair.count(pk(k,v)); }
  bool bigY(const St&S,int c,int bit){ int y0=M[0]-S.c0[c],y1=M[1]-S.c1[c]; if(y0<7||y1<7||y0+y1<18) return false; if(y0+y1>30) return true; u32 k=1; for(int i=c;i<S.l;i++) k=k*2+S.a[i];
    auto it=badPre.find(qk(k,(c&1)?y1:y0,(c&1)?y0:y1)); return it==badPre.end()||!(it->second&bit); }
  // left cut c, v unread (side R) or read
  bool leftOK(const St&S,int c,int R,int v){ int X[2]={S.c0[c],S.c1[c]}; if(X[R]>M[R]-X[R]) return false; int us=c&1; int miss=M[us]-X[us]-X[1-us]; if(miss>6) return false;
    bool xf=S.Z[c-1]>0; if(S.a[0]&&!S.a[c-1]){ if(!xf) return false; if(!S.a[c-2]&&c>=3&&S.Z[c-1]==1) return false; }
    int l=S.l; int zz=S.Z[l]-S.Z[c+1]; bool yf,nt;
    if(v<0){ yf=zz>0; nt=false; for(int j=c+1;j<l-1;j++) if(!S.a[j]&&S.lz[l]!=l-1) nt=true; if(!nt) for(int j=c+1;j<l-1&&!nt;j++) if(!S.a[j]) for(int i=j+1;i<l;i++) if(S.a[i]) nt=true; }
    else { int s=v>>1; bool vz=!(v&1)&&!S.a[s]; yf=zz-(vz?1:0)>0; nt=(l-1-s>=2); if(nt&&s==c+1){ // near u: shape III or IV possible?
        int i=c+2; if(v&1){ int r=0; while(i+r<l&&!S.a[i+r]) r++; bool rest=true; for(int j=i+r;j<l;j++) rest&=S.a[j]; if(rest&&((r>=1&&r<=2)||i+r==l)) nt=false; }
        else if(vz&&!S.a[c+2]){ bool rest=true; for(int j=c+3;j<l;j++) rest&=S.a[j]; if(rest) nt=false; } } }
    if(!(S.a[c]||yf)) return false; if(miss==6&&!(xf&&yf&&nt)) return false; if(!nt&&!(S.a[c]&&xf)) return false; return true; }
  bool rightOK(const St&S,int c,int v){ int s=v>>1,R=sideOf(v); if(s>c-2) return false; int X[2]={S.c0[c],S.c1[c]}; if(M[R]-X[R]>X[R]) return false; int us=c&1; int miss=X[1-us]-(M[us]-X[us]); if(miss>6) return false;
    int l=S.l; bool vz=!(v&1)&&!S.a[s]&&s>0; bool vf=S.Z[c-1]-(vz?1:0)>0; bool yf=S.Z[l]-S.Z[c+1]>0, yf2=S.Z[l]-S.Z[std::min(c+2,l)]>0;
    if(!(S.a[c-1]||vf||(!S.a[0]&&!vz))) return false; if(!(S.a[c]||yf2)) return false; if(miss==6&&!(vf&&yf)) return false;
    if(s<=1||s==c-2){ Vec x(S.a,S.a+c),r(x.rbegin(),x.rend()); bool tl=tightLeft(x,v),tr=tightLeft(r,2*(c-1-s)+(v&1)); if(tl||tr){ if(miss==6||!S.a[c-1]) return false; if(!(yf||(tl&&X[R]>=M[R]-X[R]+2))) return false; } }
    return true; }
  void rec(const St&S){ nodes++; int l=S.l,rem=n-S.c0[l]-S.c1[l];
    if(rem==0){ if(S.c0[l]!=M[0]) return; Vec a(S.a,S.a+l),ra(a.rbegin(),a.rend()); if(!inClass(a)) return; full++; bool bad=false;
      for(int i=0;i<S.nu&&!bad;i++){ int v=S.un[i]; bool ok=false; for(int c=1;c<l&&!ok;c++) if(cutUsable(a,ra,v,c)){ Word x(Vec(a.begin(),a.begin()+c)),y(Vec(a.begin()+c,a.end())); if(x.m[0]<7||x.m[1]<7||y.m[0]<7||y.m[1]<7||x.n<18||y.n<18) continue;
            bool inx=(v>>1)<c; bool gx=x.n>30||!badPair.count(pk(keyOf(x.a),inx?v:2*(c-1))), gy=y.n>30||!badPair.count(pk(keyOf(y.a),inx?0:v-2*c)); ok=gx&&gy; }
        if(!ok) bad=true; }
      if(bad){ left++; Word w(a); out.push_back(w.str()); } return; }
    for(int b=0;b<2;b++){ if(1+b>rem) continue; if(!b&&l>=2&&!S.a[l-1]&&!S.a[l-2]) continue; St T=S; T.a[l]=b; T.l=l+1; T.c0[l+1]=T.c0[l]+((l&1)?b:1); T.c1[l+1]=T.c1[l]+((l&1)?1:b); if(T.c0[l+1]>M[0]||T.c1[l+1]>M[1]) continue;
      T.Z[l+1]=T.Z[l]+(l>=1&&!b); T.lz[l+1]=b?T.lz[l]:l;
      if(l-1>=1&&!S.a[l-1]){ bool ok=false; for(int o=0;o<2;o++){ T.cur[o]=std::max(0,T.cur[o]+(((l-1)&1)==o?1:-1)); T.mx[o]=std::max(T.mx[o],T.cur[o]); ok|=T.mx[o]<=2; } if(!ok) continue; }
      for(int k=0;k<=b;k++){ int v=2*l+k; if(!T.fut[sideOf(v)]) T.un[T.nu++]=v; }
      if(PRE&&!T.chk&&T.c0[l+1]+T.c1[l+1]<=30){ int r30=30-T.c0[l+1]-T.c1[l+1]; for(int R=0;R<2;R++) if(!T.fut[R]&&2*((R?T.c1[l+1]:T.c0[l+1])+r30)-M[R]<-5){ T.fut[R]=true; int k=0; for(int i=0;i<T.nu;i++) if(sideOf(T.un[i])!=R) T.un[k++]=T.un[i]; T.nu=k; } if(T.fut[0]&&T.fut[1]&&T.nu==0) continue; }
      if(PRE&&!T.chk&&T.c0[l+1]+T.c1[l+1]>30){ T.chk=true; // which v can have the cut of win.cpp with a left piece of <=30 nodes? (|R_x-R_y|<=5, miss<=6)
        int lo[2]={CM,CM},hi[2]={-1,-1}; for(int c=1;c<=l;c++){ int X[2]={T.c0[c],T.c1[c]},Y[2]={M[0]-X[0],M[1]-X[1]}; int us=c&1; for(int R=0;R<2;R++){ int g=X[R]-Y[R]; if(g<=0&&g>=-5&&Y[us]-X[1-us]<=6) lo[R]=std::min(lo[R],c); if(g>=0&&g<=5&&X[1-us]-Y[us]<=6) hi[R]=std::max(hi[R],c); } }
        for(int R=0;R<2;R++) if(lo[R]==CM) T.fut[R]=true; int k=0; for(int i=0;i<T.nu;i++){ int v=T.un[i],s=v>>1,R=sideOf(v); if(s>=lo[R]+1||s<=hi[R]-2) T.un[k++]=v; } T.nu=k; if(T.fut[0]&&T.fut[1]&&T.nu==0) continue; }
      if(rem>1+b){ int L=l+1; 
        // cuts whose sizes can do at all, by side of v: lc = left cuts, rc = right cuts
        int lc[2][CM],nl[2]={0,0},rc[2][CM],nr[2]={0,0}; for(int c=2;c<L;c++){ int X[2]={T.c0[c],T.c1[c]},Y[2]={M[0]-X[0],M[1]-X[1]}; if(X[0]<7||X[1]<7||Y[0]<7||Y[1]<7||X[0]+X[1]<18||Y[0]+Y[1]<18) continue; int us=c&1;
          for(int R=0;R<2;R++){ if(X[R]<=Y[R]&&Y[us]-X[1-us]<=6) lc[R][nl[R]++]=c; if(Y[R]<=X[R]&&X[1-us]-Y[us]<=6) rc[R][nr[R]++]=c; } }
        for(int R=0;R<2;R++) for(int i=0;i<nl[R]&&!T.fut[R];i++){ int c=lc[R][i]; if(leftOK(T,c,R,-1)&&bigX(T,c,2*(c-1))&&bigY(T,c,2)) T.fut[R]=true; }
        if(nl[0]+nl[1]+nr[0]+nr[1]){ int k=0; for(int i=0;i<T.nu;i++){ int v=T.un[i],s=v>>1,R=sideOf(v); bool ok=false; for(int j=0;j<nl[R]&&!ok;j++){ int c=lc[R][j]; if(s>=c+1) ok=leftOK(T,c,R,v)&&bigX(T,c,2*(c-1))&&bigY(T,c,2); }
          for(int j=0;j<nr[R]&&!ok;j++){ int c=rc[R][j]; if(s<=c-2) ok=rightOK(T,c,v)&&bigX(T,c,v)&&bigY(T,c,1); } if(!ok) T.un[k++]=v; } T.nu=k; }
        if(T.fut[0]&&T.fut[1]&&T.nu==0) continue; }
      rec(T); } } };
int main(int c,char**v){ FILE*f=fopen(v[1],"r"); REQ(f); n=atoi(v[2]); PRE=atoi(v[3]); char ln[256],w[128]; int x; long pairs=0;
  while(fgets(ln,256,f)){ if(ln[0]=='P') continue; if(sscanf(ln,"%127s %d",w,&x)!=2) continue; Word p{std::string(w)}; if(p.n<18) continue; Word r=p.rev(); int xr=2*(p.L-1-(x>>1))+(x&1);
    for(int o=0;o<2;o++){ Word&q=o?r:p; int y=o?xr:x; if(!badPair.insert(pk(keyOf(q.a),y)).second) continue; pairs++; u32 k=1; for(int i=0;i<q.L;i++){ k=k*2+q.a[i]; badPre[qk(k,q.m[0],q.m[1])]|=(y==0)?1:2; } } }
  std::vector<std::pair<int,int>> J; for(int m=1;m<n;m++) if(m<=2*(n-m)+1&&(n-m)<=2*m+1) J.push_back({m,n-m});
  double t0=omp_get_wtime(); long nodes=0,full=0; std::set<std::string> out;
  std::vector<std::pair<int,St>> jobs; for(size_t j=0;j<J.size();j++) for(int b=0;b<2;b++){ jobs.push_back({(int)j,St()}); jobs.back().second.l=b; } // job: totals, first letter
  #pragma omp parallel for schedule(dynamic,1) reduction(+:nodes,full)
  for(size_t j=0;j<jobs.size();j++){ Run R; R.M[0]=J[jobs[j].first].first; R.M[1]=J[jobs[j].first].second; int b=jobs[j].second.l; St S; S.l=1; S.a[0]=b; S.c0[0]=S.c1[0]=0; S.c0[1]=1; S.c1[1]=b; S.Z[0]=S.Z[1]=0; S.lz[0]=S.lz[1]=-1; for(int k=0;k<=b;k++) S.un[S.nu++]=k; R.rec(S); nodes+=R.nodes; full+=R.full;
    #pragma omp critical
    for(auto&s:R.out){ std::string r(s.rbegin(),s.rend()); out.insert(std::min(s,r)); } }
  for(auto&s:out) puts(s.c_str());
  fprintf(stderr,"n=%d %s open pairs in list %ld | states %ld, words read to the end %ld | words with a pair without a good cut %zu | %.0fs\n",n,PRE?"small left piece only":"all words",pairs,nodes,full,out.size(),omp_get_wtime()-t0); }
