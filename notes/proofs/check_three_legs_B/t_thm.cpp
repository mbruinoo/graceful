#include "path.h"
// Lemma (three legs) built from the table of section 4, and Theorem (hung on any tree) of section 5.
#include <cstring>
#include <random>
#include <string>
struct T{ int n; vector<std::pair<int,int>> e; V f; };
static bool graceful(const T&t){ vector<char> a(t.n,0),d(t.n,0); if((int)t.e.size()!=t.n-1||(int)t.f.size()!=t.n) return false;
  for(int x:t.f){ if(x<0||x>=t.n||a[x]++) return false; }
  for(auto&q:t.e){ int k=abs(t.f[q.first]-t.f[q.second]); if(k<1||k>=t.n||d[k]++) return false; } return true; }
// mode 0: the proof.  1: never use choice 2.  2: cut edge A_b-E_b off by one (control)
static int used2,nobuild;
static bool three(int a,int b,int c,int mode,T&t,int&lam){
  int al=a/2,be=b/2,bp=(b+1)/2,ga=(c+1)/2;
  int Q=al+be+1-ga,k=ga-1,z=bp-1-al,two=0;
  if(mode!=1 && excepted(b-2*Q,z)){ Q++; k--; two=1; }
  int x=bp+ga-1-al-k, y=ga+2*Q-1-al-be, w=(a+1)/2-1, tt=y-Q, p=2*k, q=2*Q;
  if(mode==2) z++;
  struct Bl{int len,end,leg,from;bool atfar;};   // path block: nodes from..from+len-1 of leg
  // end = place required at node 'from' (atfar=false) or derived from the far end
  int n=a+b+c+1;
  auto fits=[&](int len,int s){ return len>=1 && s>=0 && 2*s+1<=len && !excepted(len,s); };
  V bl[6]; int legof[6]={2,1,2,1,0,-1}, from[6]={1,1,p+1,q+1,1,0};
  int lens[5]={p,q,c-p,b-q,a};
  // A_c, A_b are prescribed at their first node (y, x); E_c at p+1 (tt); E_b at q+1 (z); W at node 1
  int pres[5]={y,x,tt,z,w};
  for(int i=0;i<5;i++){ if(!fits(lens[i],pres[i])) return false; bl[i]=path(lens[i],pres[i]); }
  bl[5]=V{0}; used2+=two;
  // stack the blocks; node j of a leg has colour j%2, the centre colour 0
  V id[3]; T r; r.n=n; V pl(n,-1),col(n,0); int off[2]={0,0};
  int legn[3]={a,b,c}; int nxt=1; for(int g=0;g<3;g++){ id[g].assign(legn[g]+1,0); for(int j=1;j<=legn[g];j++){ id[g][j]=nxt++; col[id[g][j]]=j%2; r.e.push_back({id[g][j-1],id[g][j]}); } }
  for(int i=0;i<6;i++){ int m=bl[i].size(), cnt[2]={0,0};
    for(int j=0;j<m;j++){ int node= legof[i]<0?0:id[legof[i]][from[i]+j]; int cc=col[node]; pl[node]=off[cc]+bl[i][j]; cnt[cc]++; }
    off[0]+=cnt[0]; off[1]+=cnt[1]; }
  r.f.assign(n,0); for(int v=0;v<n;v++) r.f[v]= col[v]? n-1-pl[v] : pl[v];
  lam=off[0]-1;
  if(!graceful(r) || r.f[0]!=lam) return false;
  for(int v=0;v<n;v++) if((r.f[v]<=lam)!=(col[v]==0)) return false;
  t=r; return true;
}
// Theorem: T (alpha, centre on lam) plus H (graceful, w on 0), centre = w
static T glue(const T&t,int lam,const T&H,int w){
  T r; r.n=t.n+H.n-1; r.e=t.e; r.f=t.f; for(int &v:r.f) if(v>lam) v+=H.n-1;
  V id(H.n); int nx=t.n; for(int v=0;v<H.n;v++) id[v]= v==w?0:nx++;
  r.f.resize(r.n); for(int v=0;v<H.n;v++) if(v!=w) r.f[id[v]]=lam+H.f[v];
  for(auto&q:H.e) r.e.push_back({id[q.first],id[q.second]});
  return r; }
// inside out on an alpha labelling made by three(): the centre goes to 0
static T centre0(T t,int lam){ for(int &v:t.f) v = v<=lam? lam-v : t.n-1-(v-lam-1); return t; }
static bool search(T&H,int w,int lab){ // graceful labelling of H with w on lab
  int n=H.n; vector<V> adj(n); for(auto&q:H.e){adj[q.first].push_back(q.second);adj[q.second].push_back(q.first);}
  V ord{w},par(n,-1); for(int i=0;i<(int)ord.size();i++) for(int u:adj[ord[i]]) if(u!=par[ord[i]]){par[u]=ord[i];ord.push_back(u);}
  V f(n,0); vector<char> a(n,0),d(n,0); f[w]=lab;a[lab]=1; long steps=0;
  struct R{ static bool go(int i,int n,V&o,V&p,V&f,vector<char>&a,vector<char>&d,long&s){ if(i==n) return true; if(++s>3000000) return false;
    int v=o[i]; for(int x=0;x<n;x++){ if(a[x]) continue; int k=abs(x-f[p[v]]); if(d[k]) continue; a[x]=d[k]=1; f[v]=x; if(go(i+1,n,o,p,f,a,d,s)) return true; a[x]=d[k]=0; } return false; } };
  if(!R::go(1,n,ord,par,f,a,d,steps)) return false; H.f=f; return graceful(H); }
int main(int argc,char**argv){
  int A=argc>1?atoi(argv[1]):150; int rc=0;
  long tri=0,fail=0; used2=0;
  for(int a=2;a<=A;a++) for(int b=a+1;b<=2*a;b++) for(int c=b+6;c<=2*a-5;c++){ T t; int l; tri++; if(!three(a,b,c,0,t,l)){ fail++; continue; }
      T h=centre0(t,l); if(!graceful(h)||h.f[0]!=0) fail++; }
  printf("lemma: all %ld triples with a<=%d built and checked (%d use choice 2), %ld failures\n",tri,A,used2,fail); rc|=fail>0||tri==0;
  std::mt19937 g(7); long big=0,bf=0;
  for(int i=0;i<300;i++){ int a=200+g()%800, c, b; do{ b=a+1+g()%(a-11); c=b+6+g()%(2*a-5-b-6+1);}while(!(c<=2*a-5)); T t; int l; big++; if(!three(a,b,c,0,t,l)) bf++; }
  printf("lemma: %ld random triples with 200<=a<1000, %ld failures\n",big,bf); rc|=bf>0;
  // controls
  for(int mode=1;mode<=2;mode++){ long f=0,n=0; for(int a=12;a<=60;a++) for(int b=a+1;b<=2*a;b++) for(int c=b+6;c<=2*a-5;c++){ T t; int l; n++; if(!three(a,b,c,mode,t,l)) f++; }
    printf("control %s: %ld of %ld triples (a<=60) fail\n",mode==1?"no choice 2":"one cut edge off by one",f,n); rc|=f==0; }
  // theorem: trees H
  T S; int ls; if(!three(12,13,19,0,S,ls)) return 1;
  long rooted=0,none=0,tf=0,ctl=0,ctlf=0;
  for(int n=1;n<=8;n++){ long total=1; for(int i=0;i<n-2;i++) total*=n;   // every labelled tree on n nodes (Pruefer)
    for(long code=0;code<total;code++){ T H; H.n=n; if(n==2) H.e={{0,1}};
      if(n>2){ V s(n-2),deg(n,1); long x=code; for(int &v:s){v=x%n;x/=n;deg[v]++;} for(int v:s){ int u=0; while(deg[u]!=1) u++; H.e.push_back({u,v}); deg[u]--; deg[v]--; } V l; for(int u=0;u<n;u++) if(deg[u]==1) l.push_back(u); H.e.push_back({l[0],l[1]}); }
      if(n==8 && code%37) continue;
      for(int w=0;w<n;w++){ if(!search(H,w,0)){ none++; continue; } rooted++; if(!graceful(glue(S,ls,H,w))) tf++;
        T K=H; if(n>=3 && search(K,w,1)){ ctl++; if(!graceful(glue(S,ls,K,w))) ctlf++; } } } }
  printf("theorem: S(12,13,19) hung on %ld rooted labelled trees (all n<=7, a 1-in-37 sample n=8), %ld failures; %ld roots have no 0-labelling\n",rooted,tf,none); rc|=tf>0||rooted==0;
  printf("control (w on 1, not 0): %ld of %ld glued labellings fail\n",ctlf,ctl); rc|=ctlf!=ctl||ctl==0;
  // corollary: two triples
  long six=0,sf=0; for(int i=0;i<2000;i++){ T U[2]; int l[2]; for(int j=0;j<2;j++){ int a,b,c; do{ a=12+g()%50; b=a+1+g()%a; c=b+6+g()%a; }while(c>2*a-5); if(!three(a,b,c,0,U[j],l[j])) return 1; }
      T H=centre0(U[1],l[1]); T r=glue(U[0],l[0],H,0); six++; if(!graceful(r)) sf++; }
  printf("corollary: %ld six-leg spiders from two triples, %ld failures\n",six,sf); rc|=sf>0;
  return rc;
}
