// Part 1 of notes/walls_dimensions_26dec.md. For every tree on n nodes, all graceful labellings (twin leaves of a node
// taken in increasing order), as signed edge lengths y_e = f(child) - f(parent).
//   ./walls n dist    walls between labellings: single-wall steps, and the least w joining all labellings
//   ./walls n cand    which edges can be longest / shortest, levels, leaves that come off alone (stops early once all are seen)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <set>
#include <string>
#include "../treegen.h"
using namespace std; typedef unsigned __int128 B; typedef long long ll;
int n,m; vector<int> par; int deg_[32],twin[32]; int f[32]; bool usedL[32],usedD[32]; bool stop_; 
template<class F> void rec(int i,F&cb){ if(stop_) return; if(i==n){ cb(); return; }
  for(int x=0;x<n;x++) if(!usedL[x]){ if(i&&twin[i]>=0&&x<f[twin[i]]) continue; int d=0;
    if(i){ d=abs(x-f[par[i]]); if(usedD[d]) continue; usedD[d]=1; }
    usedL[x]=1; f[i]=x; rec(i+1,cb); usedL[x]=0; if(i) usedD[d]=0; } }
int pc(B b){ return __builtin_popcountll((ll)b)+__builtin_popcountll((ll)(b>>64)); }
ll fact(int k){ return k<2?1:k*fact(k-1); }
// Twin leaves are interchangeable: sort their lengths, and spread a set of edges over whole twin groups.
void sortTwins(string&o){ for(bool ch=true;ch;){ ch=false; for(int i=1;i<n;i++) if(twin[i]>=0&&o[twin[i]-1]>o[i-1]) swap(o[twin[i]-1],o[i-1]),ch=true; } }
unsigned spread(unsigned x){ for(int r=0;r<2;r++){ for(int i=1;i<n;i++) if(twin[i]>=0&&(x>>twin[i]&1)) x|=1u<<i; for(int i=n-1;i;i--) if(twin[i]>=0&&(x>>i&1)) x|=1u<<twin[i]; } return x; }
string name(){ string s; for(int i=1;i<n;i++) s+=(i>1?",":"")+to_string(par[i]); return s; }
int main(int c,char**v){ n=atoi(v[1]); m=n-1; bool dist=!strcmp(v[2],"dist"), lead=!strcmp(v[2],"lead"); // lead: only candidate 16, stops a tree as soon as it holds
  TreeGen g(n);
  int nt=0; ll totPlace=0,oneTot=0; double shareSum=0; int bad1=0; map<int,int> wh; map<string,int> fails; map<string,string> firstf; map<int,int> lev,lev0; int allOrders=0; ll conAll=0,conHit=0;
  while(g.next()){ g.parents(par); static int id=0; if(c>4&&id++%atoi(v[3])!=atoi(v[4])) continue; nt++; memset(deg_,0,sizeof deg_); for(int i=1;i<n;i++) deg_[i]++,deg_[par[i]]++;
    ll tw=1; for(int i=0;i<n;i++){ twin[i]=-1; if(i&&deg_[i]==1){ int k=1; for(int j=i-1;j>0;j--) if(deg_[j]==1&&par[j]==par[i]){ if(twin[i]<0) twin[i]=j; k++; } tw*=k; } }
    stop_=false;
    if(dist){ vector<B> S; vector<string> P; set<string> orders,orCon; set<string> regions;
      auto cb=[&](){ int y[32]; B b=0; int k=0; string o,r; for(int i=1;i<n;i++){ y[i]=f[i]-f[par[i]]; o+=char(64+abs(y[i])); r+=char(64+(abs(y[i])==1?1:y[i])); }
        for(int i=1;i<n;i++) for(int j=1;j<i;j++){ if(y[i]>y[j]) b|=(B)1<<k; k++; if(y[i]+y[j]>0) b|=(B)1<<k; k++; }
        sortTwins(o); S.push_back(b); orders.insert(o); regions.insert(r);
        int at[32]; for(int i=1;i<n;i++) at[abs(y[i])]=i; unsigned seen=0; bool ok=true; for(int d=m;d;d--){ int e=at[d]; if(d<m&&!((seen>>e&1)||(seen>>par[e]&1))) ok=false; seen|=1u<<e|1u<<par[e]; } if(ok) orCon.insert(o);
        string p(n,0),q(n,0); for(int i=1;i<n;i++){ int l=min(f[i],f[par[i]]),h=max(f[i],f[par[i]]); p[h-l]=char(65+l); q[h-l]=char(65+m-h);} P.push_back(min(p,q)); };
      rec(0,cb); int N=S.size(); if(regions.size()!=(size_t)N) bad1++;
      set<string> cls(P.begin(),P.end()); 
      // connected orders of the edges, up to twins: count prefixes by subsets
      { map<unsigned,ll> cur; cur[0]=1; for(int s=0;s<m;s++){ map<unsigned,ll> nx; for(auto&kv:cur){ unsigned nodes=0; for(int e=1;e<n;e++) if(kv.first>>e&1) nodes|=1u<<e|1u<<par[e]; for(int e=1;e<n;e++) if(!(kv.first>>e&1)&&(!nodes||(nodes>>e&1)||(nodes>>par[e]&1))) nx[kv.first|1u<<e]+=kv.second; } cur=nx; } ll tot=cur.begin()->second; conAll+=tot; conHit+=orCon.size()*tw; if((ll)orCon.size()*tw==tot) fails["(count) every connected order"]++; }
      double sh=(double)orders.size()*tw/fact(m); shareSum+=sh; if(sh>0.999999) allOrders++;
      // Prim bottleneck; labellings with one placement (up to mirror) are the same point
      vector<int> best(N,999); vector<char> in(N,0); int bott=0; ll one=0; map<string,vector<int>> byP; for(int i=0;i<N;i++) byP[P[i]].push_back(i);
      vector<int> st; best[0]=0; for(int it=0;it<N;it++){ int u=-1; for(int i=0;i<N;i++) if(!in[i]&&(u<0||best[i]<best[u])) u=i; bott=max(bott,best[u]); in[u]=1; for(int w:byP[P[u]]) if(!in[w]) best[w]=0; for(int w=0;w<N;w++) if(w!=u){ int d=pc(S[u]^S[w]); if(d==1&&P[u]!=P[w]) one++; if(!in[w]&&d<best[w]) best[w]=d; } }
      wh[bott]++; oneTot+=one/2; totPlace+=cls.size();
      if(n<=6) printf("  tree %s: %d labellings, %d placements up to mirror, order share %.4f, least w %d, single-wall steps to a different drawing %lld\n",name().c_str(),N,(int)cls.size(),sh,bott,one/2);
    } else {
      unsigned leafE=0,all=0; for(int e=1;e<n;e++){ all|=1u<<e; if(deg_[e]==1||deg_[par[e]]==1) leafE|=1u<<e; }
      unsigned L=0,Sh=0,Lc=0,L2=0,S2=0,L3=0,S3=0,shad=0,shad2=0,shad3=0; unsigned z=0,z3=0; int mn=99;
      auto cb=[&](){ int y[32],h[32],lo=0,hi=0,at[32]; h[0]=0; for(int i=1;i<n;i++){ y[i]=f[i]-f[par[i]]; h[i]=h[par[i]]+(y[i]>0?1:-1); lo=min(lo,h[i]); hi=max(hi,h[i]); at[abs(y[i])]=i; }
        int H=hi-lo+1; mn=min(mn,H); unsigned a=1u<<at[m],b=1u<<at[1]; L|=a; Sh|=b; if(H<=2) L2|=a,S2|=b; if(H<=3) L3|=a,S3|=b;
        for(int i=0;i<n;i++) if(f[i]==0||f[i]==m){ z|=1u<<i; if(H<=3) z3|=1u<<i; }
        if((leafE&~Lc)&a){ unsigned seen=0; bool ok=true; for(int d=m;d;d--){ int e=at[d]; if(d<m&&!((seen>>e&1)||(seen>>par[e]&1))) ok=false; seen|=1u<<e|1u<<par[e]; } if(ok) Lc|=a; }
        for(int e=1;e<n;e++) if((leafE&~(H<=2?shad2:H<=3?shad3:shad))>>e&1){ int d=abs(y[e]); int x[32]; int leaf=deg_[e]==1&&e?e:0; x[0]=0; int mi=99,ma=-99; unsigned long long occ=0; bool ok=true; for(int i=1;i<n;i++){ int yy=i==e?0:(abs(y[i])>d?(y[i]>0?y[i]-1:y[i]+1):y[i]); x[i]=x[par[i]]+yy; } for(int i=0;i<n;i++) if(i!=leaf){ unsigned long long bb=1ull<<(x[i]+30>63?63:x[i]+30<0?0:x[i]+30); if(occ&bb) ok=false; occ|=bb; mi=min(mi,x[i]); ma=max(ma,x[i]); } if(ok&&ma-mi==m-1){ shad|=1u<<e; if(H<=2) shad2|=1u<<e; if(H<=3) shad3|=1u<<e; } }
        { static unsigned long long last; unsigned long long now=__builtin_popcount(L&leafE)+__builtin_popcount(Sh&leafE)+__builtin_popcount(L2&leafE)+__builtin_popcount(S2&leafE)+__builtin_popcount(Lc)+__builtin_popcount(shad)+__builtin_popcount(shad2)+__builtin_popcount(shad3); if(now!=last){ last=now; if(lead&&(spread(shad2|shad3)&leafE)==leafE) stop_=true; auto F=[&](unsigned q){return (spread(q)&leafE)==leafE;}; if(n>9&&F(L)&&F(Sh)&&F(L2)&&F(S2)&&F(Lc)&&F(shad2)) stop_=true; } } if(0&&(L&leafE)==leafE&&(Sh&leafE)==leafE&&(L2&leafE)==leafE&&(S2&leafE)==leafE&&Lc==leafE&&shad==leafE&&shad2==leafE&&n>90) stop_=true; };
      rec(0,cb); lev[mn]++; for(unsigned*p:{&L,&Sh,&Lc,&L2,&S2,&L3,&S3,&shad,&shad2,&shad3}) *p=spread(*p);
      if(lead){ if((shad2|shad3)!=leafE) printf("   candidate 16 FAILS: %s\n",name().c_str()); continue; }
      if(shad2!=leafE) printf("   needs three levels for some leaf: %s\n",name().c_str());
      auto T=[&](const char*k,bool ok){ if(!ok){ if(!fails[k]++) firstf[k]=name(); } };
      if(n<=9){ T("01 every edge can be the longest",L==all); T("02 every edge can be the shortest",Sh==all); } T("03 every leaf edge can be the longest",(L&leafE)==leafE);
      T("04 every leaf edge can be the shortest",(Sh&leafE)==leafE); T("05 every leaf edge longest, longest-first growth",Lc==leafE);
      T("06 a labelling with two levels (gracious)",mn<=2); T("07 a labelling with at most three levels",mn<=3);
      T("08 two levels, every leaf edge longest",(L2&leafE)==leafE); T("09 two levels, every leaf edge shortest",(S2&leafE)==leafE);
      T("10 three levels, every leaf edge longest",(L3&leafE)==leafE); T("11 three levels, every leaf edge shortest",(S3&leafE)==leafE);
      T("12 every leaf comes off alone",(shad|shad2|shad3)==leafE); T("16 every leaf comes off alone, at most three levels",(shad2|shad3)==leafE); T("13 some leaf comes off alone",shad||shad2); T("14 every leaf comes off alone, two levels",shad2==leafE); T("15 some leaf, two levels",shad2!=0);
    } }
  if(dist){ printf("n=%d trees %d, regions (m! 2^(m-1)) %lld each; trees with two labellings in one region: %d\n placements up to mirror %lld; trees with every length order realised %d; mean order share %.5f\n connected orders realised %lld of %lld (all of them for %d trees)\n single-wall steps to a different drawing %lld; least w joining all labellings -> trees:",n,nt,fact(m)<<(m-1),bad1,totPlace,allOrders,shareSum/nt,conHit,conAll,fails["(count) every connected order"],oneTot); for(auto&k:wh) printf(" %d:%d",k.first,k.second); puts(""); }
  else if(lead) printf("n=%d trees %d done (candidate 16)\n",n,nt);
  else { printf("n=%d trees %d; least levels -> trees:",n,nt); for(auto&k:lev) printf(" %d:%d",k.first,k.second); puts(""); for(auto&k:fails) printf("   FAILS for %d: %s   first tree (parents of 1..): %s\n",k.second,k.first.c_str(),firstf[k.first].c_str()); }
}
