// k3.cpp : the corner class.  A request is (root r on place t of its side; optionally node o pinned at the outer end of
// its side = place 0; optionally node i pinned at the inner end = last place).  Every line of every tree on stdin is
// listed; each line gives requests for every r with at most 2 edges.  A request is TRUE if some line gives it, and
// CORNER if some such line has a corner leaf (a leaf on a corner place) that is not r.
// Out per tree: counts by number of pins; with FAIL=1 the true requests without a corner line.
#include "core.h"
struct L:Solver{ using Solver::Solver; vector<unsigned char> st; int R,F; long long lines=0; vector<int> rs;
  int key(int r,int t,int o,int i){ return ((r*F+t)*(n+1)+(o+1))*(n+1)+(i+1); }
  void rec2(){ int lo=0; while(lo<=n-2&&used[lo])lo++; if(lo>n-2){ hit(); return;} vector<Opt> A; opts(lo,A,1e9);
    for(auto o:A){ put(o.u,o.p); if(o.v>=0){ if(!can(o.v,o.q)){take(o.u);continue;} put(o.v,o.q);} rec2(); if(o.v>=0)take(o.v); take(o.u);} }
  bool CUT=getenv("CUT")!=0, ANY=getenv("ANY")!=0; vector<char> cut;
  void cuts(){ // clean splits: sums 0..m-1 fill the corner A[0..p] x B[0..q]; record both ends of the arc of sum m
    cut.assign(n,0); int a=T.sz[0],b=T.sz[1]; vector<int> ei(n-1),ej(n-1),eu(n-1),ev(n-1); for(int v=0;v<n;v++) for(int w:T.ad[v]) if(T.side[v]==0){ int s=pos[v]+pos[w]; ei[s]=pos[v];ej[s]=pos[w];eu[s]=v;ev[s]=w; }
    vector<int> mi(n,1<<20),mj(n,1<<20); for(int s=n-2;s>=0;s--){ mi[s]=min(ei[s],s<n-2?mi[s+1]:1<<20); mj[s]=min(ej[s],s<n-2?mj[s+1]:1<<20); }
    int p=-1,q=-1; for(int m=1;m<=n-3;m++){ p=max(p,ei[m-1]); q=max(q,ej[m-1]); if(p+q+2!=m+1) continue; if(mi[m+1]<=p||mj[m+1]<=q) continue; cut[eu[m]]=1; cut[ev[m]]=1; } }
  void hit(){ lines++; if(CUT) cuts(); // twin-leaf symmetry: lines differ by swapping twin leaves; requests on leaves would need all twins -> handled by symmetric expansion below
    int a=T.sz[0],b=T.sz[1]; int C[4]={row[0][0],row[1][0],row[0][a-1],row[1][b-1]}; for(int e=0;e<2;e++){ // e=0 this line, e=1 inside-out
      int oc[2],ic[2]; if(!e){oc[0]=C[0];oc[1]=C[1];ic[0]=C[2];ic[1]=C[3];} else {oc[0]=C[2];oc[1]=C[3];ic[0]=C[0];ic[1]=C[1];}
      for(int r:rs){ int t=e?T.f(r)-1-pos[r]:pos[r]; bool cl=false; for(int k=0;k<4;k++) if(C[k]!=r&&T.ad[C[k]].size()==1) cl=true; if(CUT&&(cut[r])) cl=true; if(ANY) for(int z=0;z<n;z++) if(cut[z]) cl=true;
        int O[3]={-1,oc[0],oc[1]},I[3]={-1,ic[0],ic[1]}; for(int x=0;x<3;x++) for(int y=0;y<3;y++){ if(O[x]==r||I[y]==r) continue; auto&s=st[key(r,t,O[x],I[y])]; s|=1; if(cl) s|=2; } } } }
};
long long KT[4][4],KC[4][4]; int kd(const Tree&T,int x){ if(x<0) return 0; if(T.ad[x].size()==1) return 1; for(int w:T.ad[x]) if(T.ad[w].size()==1) return 2; return 3; }
int main(){ char nm[8192]; bool fail=getenv("FAIL")!=0; long long tot[3]={0},cor[3]={0}; int N=0; while(scanf("%8191s",nm)==1){ Tree T=Tree::parse(nm); int n=T.n; N=n; L S(T); S.F=0; for(int v=0;v<n;v++){ S.F=max(S.F,T.f(v)); if(T.ad[v].size()<=2) S.rs.push_back(v);} S.st.assign((size_t)n*S.F*(n+1)*(n+1),0); S.rec2();
    // twin leaves: a request naming a leaf also holds for its twin; close the table under swapping twins
    vector<int> tw(n,-1); for(int v=0;v<n;v++) if(T.ad[v].size()==1) for(int w=0;w<v;w++) if(T.ad[w].size()==1&&T.ad[w][0]==T.ad[v][0]) tw[v]=w;
    auto sw=[&](int x,int a,int b){return x==a?b:x==b?a:x;};
    for(int v=0;v<n;v++) if(tw[v]>=0){ int w=tw[v]; for(int r:S.rs) for(int t=0;t<S.F;t++) for(int o=-1;o<n;o++) for(int i=-1;i<n;i++){ int k1=S.key(r,t,o,i),k2=S.key(sw(r,v,w),t,sw(o,v,w),sw(i,v,w)); unsigned char m=S.st[k1]|S.st[k2]; S.st[k1]=S.st[k2]=m; } }
    for(int r:S.rs) for(int t=0;t<T.f(r);t++) for(int o=-1;o<n;o++) for(int i=-1;i<n;i++){ unsigned char s=S.st[S.key(r,t,o,i)]; if(!(s&1)) continue; int k=(o>=0)+(i>=0); tot[k]++; if(s&2) cor[k]++; else if(fail) printf("F %s r=%d t=%d o=%d i=%d\n",nm,r,t,o,i); int a=kd(T,o),b2=kd(T,i); if(a>b2) swap(a,b2); KT[a][b2]++; if(s&2) KC[a][b2]++; } }
  const char*K[4]={"none","leaf","next to leaf","no leaf near"}; for(int a=0;a<4;a++) for(int b=a;b<4;b++) if(KT[a][b]) printf("  [%s | %s] %lld/%lld=%.1f%%\n",K[a],K[b],KC[a][b],KT[a][b],100.0*KC[a][b]/KT[a][b]); printf("n=%d",N); for(int k=0;k<3;k++) printf("  pins %d: %lld/%lld=%.3f%%",k,cor[k],tot[k],100.0*cor[k]/tot[k]); puts(""); }
