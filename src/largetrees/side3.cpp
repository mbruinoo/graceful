// All stackings for the three-leg side: centre on top, each leg a path cut into 1..3 pieces, any order of the pieces,
// every matching of cut edges to boundaries, every cut point. Exact integers.
//   side3 maxpieces a b c        -> first arrangement found
//   side3 -t maxpieces amin amax [mode]  -> which triples a<=b<=c<=2a have none
#include <bits/stdc++.h>
using namespace std;
static int LISTALL=0;
static inline int cnt(int st,int n,int col){ return (st&1)==col ? (n+1)/2 : n/2; }
struct Sol{ int k[3]; int len[3][3]; vector<int> order; int bd[3][3]; };
struct Srch{
  int L[3], k[3], len[3][3], st[3][3], B; int nb[9], n0[9], M[9]; int pos[3][3]; int H; Sol*out; int bd[3][3];
  vector<pair<int,int>>*BL; vector<int>*PERM; set<string> seen;
  void report(){ char buf[200]; int m=sprintf(buf,"k %d %d %d order",k[0],k[1],k[2]); for(int x:*PERM) m+=sprintf(buf+m," %d",10*(*BL)[x].first+(*BL)[x].second); m+=sprintf(buf+m," bd");
    for(int i=0;i<3;i++) for(int j=0;j<k[i];j++) m+=sprintf(buf+m," %d",bd[i][j]); if(seen.insert(buf).second){ if(seen.size()>400 || (getenv("FIRST") && seen.size()>1)){ fflush(stdout); exit(0); } printf("%s cuts",buf); for(int i=0;i<3;i++){ int e=0; for(int j=0;j+1<k[i];j++){ e+=len[i][j]; printf(" %d",e); } } puts(""); } }
  bool leg(int i,int j,int P,unsigned used){ // node st[i][j] (inner end of piece j of leg i) has global place P
    int q=pos[i][j], s=st[i][j], n=len[i][j]; int col=s&1; int loc=P-(col? nb[q]-n0[q] : n0[q]); int half=(n-1)/2;
    if(loc<0||loc>half) return 0; if(n%4==1&&n>1&&loc==n/4) return 0;
    int e=s+n-1, ec=e&1, y=half-loc; if(y<0||y>=cnt(s,n,ec)) return 0;
    if(j+1==k[i]){ if(i==2){ if(LISTALL){ report(); return 0; } return 1; } return root(i+1,used); }
    int Pe=y+(ec? nb[q]-n0[q] : n0[q]); int q2=pos[i][j+1];
    for(int b=min(q,q2);b<max(q,q2);b++){ if(used>>b&1) continue; bd[i][j+1]=b; if(leg(i,j+1,M[b]-1-Pe,used|1u<<b)) return 1; }
    return 0; }
  bool root(int i,unsigned used){ int q=pos[i][0];
    for(int b=q;b<B;b++){ if(used>>b&1) continue; bd[i][0]=b; if(leg(i,0,M[b]-1-H,used|1u<<b)) return 1; } return 0; }
  bool orders(vector<pair<int,int>>&bl){
    B=bl.size(); vector<int> perm(B); iota(perm.begin(),perm.end(),0);
    do{ int t=0,t0=0; for(int q=0;q<B;q++){ auto [i,j]=bl[perm[q]]; pos[i][j]=q; nb[q]=t; n0[q]=t0; t+=len[i][j]; t0+=cnt(st[i][j],len[i][j],0); M[q]=t; }
      H=t0; BL=&bl; PERM=&perm; if(root(0,0)){ if(out){ out->order.assign(perm.begin(),perm.end()); } return 1; }
    }while(next_permutation(perm.begin(),perm.end()));
    return 0; }
  bool cuts(int i,vector<pair<int,int>>&bl){
    if(i==3) return orders(bl);
    int rest=L[i];
    function<bool(int,int,int)> rec=[&](int j,int s,int r)->bool{
      st[i][j]=s;
      if(j+1==k[i]){ len[i][j]=r; bl.push_back({i,j}); bool ok=cuts(i+1,bl); if(!ok) bl.pop_back(); return ok; }
      for(int n=1;n<=r-(k[i]-1-j);n++){ len[i][j]=n; bl.push_back({i,j}); if(rec(j+1,s+n,r-n)) return 1; bl.pop_back(); }
      return 0; };
    return rec(0,1,rest); }
  bool solve(int a,int b,int c,int maxp,Sol*o,int maxtot){
    L[0]=a;L[1]=b;L[2]=c; out=o;
    for(int tot=3;tot<=maxtot;tot++)
      for(int k0=1;k0<=maxp;k0++) for(int k1=1;k1<=maxp;k1++){ int k2=tot-k0-k1; if(k2<1||k2>maxp) continue;
        k[0]=k0;k[1]=k1;k[2]=k2; vector<pair<int,int>> bl;
        if(cuts(0,bl)){ if(o){ for(int i=0;i<3;i++){ o->k[i]=k[i]; for(int j=0;j<k[i];j++){ o->len[i][j]=len[i][j]; o->bd[i][j]=bd[i][j]; } }
              vector<int> ord; for(int x:o->order) { auto [i,j]=bl[x]; ord.push_back(10*i+j);} o->order=ord; }
          return 1; } }
    return 0; }
};
static void show(int a,int b,int c,const Sol&s){ printf("%d %d %d |",a,b,c); for(int x:s.order) printf(" %c%d:%d","abc"[x/10],x%10,s.len[x/10][x%10]); printf(" |");
  for(int i=0;i<3;i++){ printf(" %c@","abc"[i]); for(int j=0;j<s.k[i];j++) printf("%d%s",s.bd[i][j],j+1<s.k[i]?",":""); } printf("\n"); }
// ---- fixed arrangements ----
struct Sch{ int k[3]; vector<int> order; int bd[3][3]; };
static vector<int> LASTCUTS;
static bool tryS(const Sch&h,int a,int b,int c){
  Srch S; int L[3]={a,b,c}; 
  function<bool(int)> cut=[&](int i)->bool{
    if(i==3){ int t=0,t0=0; for(int q=0;q<(int)h.order.size();q++){ int x=h.order[q]/10,y=h.order[q]%10; S.pos[x][y]=q; S.nb[q]=t; S.n0[q]=t0; t+=S.len[x][y]; t0+=cnt(S.st[x][y],S.len[x][y],0); S.M[q]=t; }
      S.H=t0; S.B=h.order.size();
      for(int l=0;l<3;l++){ S.k[l]=h.k[l]; }
      // boundaries are fixed: propagate
      for(int l=0;l<3;l++){ int P=S.M[h.bd[l][0]]-1-S.H;
        for(int j=0;j<h.k[l];j++){ int q=S.pos[l][j], s=S.st[l][j], n=S.len[l][j]; int col=s&1; int loc=P-(col? S.nb[q]-S.n0[q] : S.n0[q]); int half=(n-1)/2;
          if(loc<0||loc>half) return 0; if(n%4==1&&n>1&&loc==n/4) return 0;
          int e=s+n-1, ec=e&1, y=half-loc; if(y<0||y>=cnt(s,n,ec)) return 0;
          if(j+1<h.k[l]){ int Pe=y+(ec? S.nb[q]-S.n0[q] : S.n0[q]); P=S.M[h.bd[l][j+1]]-1-Pe; } } }
      LASTCUTS.clear(); for(int l=0;l<3;l++){ int e=0; for(int j=0;j+1<h.k[l];j++){ e+=S.len[l][j]; LASTCUTS.push_back(e); } } return 1; }
    if(h.k[i]==1){ S.st[i][0]=1; S.len[i][0]=L[i]; return cut(i+1); }
    for(int n=1;n<L[i];n++){ S.st[i][0]=1; S.len[i][0]=n; S.st[i][1]=n+1; S.len[i][1]=L[i]-n;
      if(h.k[i]==2){ if(cut(i+1)) return 1; }
      else for(int m=1;m<L[i]-n;m++){ S.len[i][1]=m; S.st[i][2]=n+m+1; S.len[i][2]=L[i]-n-m; if(cut(i+1)) return 1; } }
    return 0; };
  return cut(0); }
static void prsch(const Sch&h){ printf("k %d %d %d order",h.k[0],h.k[1],h.k[2]); for(int x:h.order) printf(" %d",x); printf(" bd"); for(int i=0;i<3;i++) for(int j=0;j<h.k[i];j++) printf(" %d",h.bd[i][j]); printf("\n"); }
int main(int argc,char**argv){
  Srch S; Sol so;
  if(string(argv[1])=="-g"){ // read triples on stdin, keep a list of arrangements that covers them
    int maxp=atoi(argv[2]); vector<Sch> H; int a,b,c; 
    while(scanf("%d %d %d",&a,&b,&c)==3){ bool ok=0; for(size_t i=0;i<H.size();i++) if(tryS(H[i],a,b,c)){ ok=1; if(i){ Sch t=H[i]; H.erase(H.begin()+i); H.insert(H.begin()+max((int)i/2-1,0),t);} break; }
      if(!ok){ if(S.solve(a,b,c,maxp,&so,3*maxp)){ Sch h; for(int i=0;i<3;i++){ h.k[i]=so.k[i]; for(int j=0;j<so.k[i];j++) h.bd[i][j]=so.bd[i][j]; } h.order=so.order; H.insert(H.begin(),h); fprintf(stderr,"new %d %d %d -> %zu\n",a,b,c,H.size()); }
        else printf("NONE %d %d %d\n",a,b,c); } }
    for(auto&h:H) prsch(h); return 0; }
  if(string(argv[1])=="-one"){ // -one "arrangement line" a b c : cut points, if it works
    istringstream is(argv[2]); string w; Sch h; is>>w>>h.k[0]>>h.k[1]>>h.k[2]>>w; h.order.resize(h.k[0]+h.k[1]+h.k[2]); for(int&x:h.order) is>>x; is>>w; for(int i=0;i<3;i++) for(int j=0;j<h.k[i];j++) is>>h.bd[i][j];
    if(tryS(h,atoi(argv[3]),atoi(argv[4]),atoi(argv[5]))){ printf("cuts"); for(int x:LASTCUTS) printf(" %d",x); puts(""); } return 0; }
  if(string(argv[1])=="-all"){ LISTALL=1; S.solve(atoi(argv[3]),atoi(argv[4]),atoi(argv[5]),atoi(argv[2]),0,3*atoi(argv[2])); return 0; }
  if(string(argv[1])=="-m"){ // matrix: arrangements file, triples on stdin; prints one 0/1 row per triple
    FILE*f=fopen(argv[2],"r"); vector<Sch> H; char tag[8];
    while(fscanf(f,"%s",tag)==1){ Sch h; if(fscanf(f,"%d %d %d %*s",&h.k[0],&h.k[1],&h.k[2])!=3) break; int n=h.k[0]+h.k[1]+h.k[2]; h.order.resize(n); for(int&x:h.order) if(fscanf(f,"%d",&x)!=1) return 1; if(fscanf(f,"%*s")<0) return 1; for(int i=0;i<3;i++) for(int j=0;j<h.k[i];j++) if(fscanf(f,"%d",&h.bd[i][j])!=1) return 1; H.push_back(h); }
    int a,b,c; while(scanf("%d %d %d",&a,&b,&c)==3){ printf("%d %d %d ",a,b,c); for(auto&h:H) putchar(tryS(h,a,b,c)?'1':'0'); printf("\n"); } return 0; }
  if(string(argv[1])=="-t"){ int maxp=atoi(argv[2]),lo=atoi(argv[3]),hi=atoi(argv[4]), maxtot=atoi(argv[5]); time_t t0=time(0); int tot=0,bad=0;
    for(int a=lo;a<=hi;a++){ for(int b=a;b<=2*a;b++) for(int c=b;c<=2*a;c++){ tot++;
          if(!S.solve(a,b,c,maxp,&so,maxtot)){ bad++; printf("NONE %d %d %d\n",a,b,c); fflush(stdout);} }
      fprintf(stderr,"a=%d done, %d triples, %d none, %lds\n",a,tot,bad,(long)(time(0)-t0)); }
    printf("triples %d none %d\n",tot,bad); return 0; }
  int maxp=atoi(argv[1]); int maxtot=argc>5?atoi(argv[5]):3*maxp;
  for(int i=2;i+2<argc && i==2;i++){ int a=atoi(argv[2]),b=atoi(argv[3]),c=atoi(argv[4]); if(S.solve(a,b,c,maxp,&so,maxtot)) show(a,b,c,so); else printf("NONE %d %d %d\n",a,b,c); }
}
