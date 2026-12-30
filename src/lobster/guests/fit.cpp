// ./check MODE M NRUNS TRIALS SEED [control] : build whole trees "lobster runs with guests" from Statement-D pieces
// stacked in path order (Kotzig), and test each on the whole tree from the definition.  MODE a: ends (p, depth e);
// MODE b: ends (p, q) with q anywhere above the nodes before the last piece.  Guests: random trees of M nodes with an
// alpha-labelling.  control: one joining depth is taken one too large, which must give a wrong labelling.
#include "solve.h"
mt19937 rg;
static int rnd(int n){return rg()%n;}
struct Guest{vector<vector<int>>a;vector<int>col,f;int u,R,pi,delta;};
// alpha labelling (sum form) of a general tree by backtracking
static bool alpha(Guest&g){int n=g.a.size();int N[2]={0,0};for(int c:g.col)N[c]++;vector<int>order{0},par(n,-1);for(int i=0;i<order.size();i++)for(int v:g.a[order[i]])if(v!=par[order[i]]){par[v]=order[i];order.push_back(v);}
  g.f.assign(n,-1);vector<char>used[2],sum(n,0);used[0].assign(N[0],0);used[1].assign(N[1],0);long nd=0;
  function<bool(int)>go=[&](int i)->bool{if(i==n)return true;if(++nd>2000000)return false;int v=order[i],c=g.col[v];vector<int>xs(N[c]);iota(xs.begin(),xs.end(),0);shuffle(xs.begin(),xs.end(),rg);
    for(int x:xs){if(used[c][x])continue;int s=-1;if(i){s=x+g.f[par[v]];if(s>n-2||sum[s])continue;sum[s]=1;}used[c][x]=1;g.f[v]=x;if(go(i+1))return true;used[c][x]=0;if(i)sum[s]=0;g.f[v]=-1;}return false;};
  return go(0);}
static Guest guest(int M,int shape){for(;;){Guest g;g.a.assign(M,{});g.col.assign(M,0);for(int v=1;v<M;v++){int p=shape==1?0:shape==2?(v<=3?v-1:rnd(4)):rnd(v);g.a[p].push_back(v);g.a[v].push_back(p);g.col[v]=1-g.col[p];}
    if(!alpha(g))continue;g.u=rnd(M);int c=g.col[g.u],R=0;for(int x:g.col)R+=x==c;g.R=R;
    if(g.f[g.u]>R-1-g.f[g.u]){int N[2]={0,0};for(int x:g.col)N[x]++;for(int v=0;v<M;v++)g.f[v]=N[g.col[v]]-1-g.f[v];}   // complement: u on the lower half
    g.pi=g.f[g.u];g.delta=R-1-g.pi;return g;}}
// a piece: a lobster word, labelled with first spine node on place (or depth) and last on place (or depth)
struct Piece{string w;Tree t;vector<int>f;Piece(const string&w):w(w),t(w,false){}
  int N(int v)const{return t.N[t.col[v]];}
  bool solve(int first,bool fd,int last,bool ld){int p=fd?N(t.first)-1-first:first,q=ld?N(t.last)-1-last:last;if(p<0||q<0||p>=N(t.first)||q>=N(t.last))return false;Search s(t);
    for(int r=0;r<4000;r++){int z=s.run(p,N(t.last)-1-q,3000+30L*t.n+20L*r,1,r);if(z==1){f=s.f;return true;}if(z==0)return false;}return false;}};
static string run(int lo){for(;;){string w;int n=0;int T=lo+rnd(12);while(n<T){char c="eabc"[rnd(4)];if(c=='e'&&w.size()>1&&w.back()=='e'&&w[w.size()-2]=='e')continue;w+=c;n+=WT[lid(c)];}
    bool ok=w.size()>=14;for(size_t i=0;ok&&i+8<=w.size();i++){bool all13=true,alt=true;for(int j=0;j<8;j++){char c=w[i+j];if(c!='a'&&c!='c')all13=false;if(c!='e'&&c!='b')alt=false;if(j&&c==w[i+j-1])alt=false;}if(all13||alt)ok=false;}
    if(ok&&n<=115)return w;}}
struct Whole{vector<vector<int>>a;vector<int>f;int add(int x){a.push_back({});f.push_back(x);return a.size()-1;}void edge(int u,int v){a[u].push_back(v);a[v].push_back(u);}};
static bool valid_whole(const Whole&W){int n=W.a.size();vector<int>col(n,-1),st{0};col[0]=0;int edges=0;for(int i=0;i<st.size();i++){int v=st[i];for(int u:W.a[v]){edges++;if(col[u]<0){col[u]=1-col[v];st.push_back(u);}}}
  if(st.size()!=n||edges!=2*(n-1))return false;int N[2]={0,0};for(int c:col)N[c]++;vector<char>seen[2],sm(n,0);seen[0].assign(N[0],0);seen[1].assign(N[1],0);
  for(int v=0;v<n;v++){int c=col[v];if(W.f[v]<0||W.f[v]>=N[c]||seen[c][W.f[v]])return false;seen[c][W.f[v]]=1;}
  for(int v=0;v<n;v++)for(int u:W.a[v])if(v<u){int s=W.f[v]+W.f[u];if(s<0||s>n-2||sm[s])return false;sm[s]=1;}return true;}

// whole trees of height 1 and 2 with a tip on every end stretch, built by the rough labellings I-IV, tested from the definition
struct Blk{int type;string w;Guest g;int size;char kind[2]={'U','U'};int node[2];};     // type 0 stretch, 1 junction, 2 tip
struct E{int u,eu,v,ev,low;};
struct Br{vector<int>line;vector<E>e;int rb,re;};
static vector<Blk>B;static int MG=28;static int arr_used[8],tipword;
static string word(int L){for(;;){string w;int n=0;while(n<L){char c="eabc"[rnd(4)];if(c=='e'&&w.size()>1&&w.back()=='e'&&w[w.size()-2]=='e')continue;w+=c;n+=WT[lid(c)];}
    bool ok=true;for(size_t i=0;ok&&i+8<=w.size();i++){bool all13=true,alt=true;for(int j=0;j<8;j++){char c=w[i+j];if(c!='a'&&c!='c')all13=false;if(c!='e'&&c!='b')alt=false;if(j&&c==w[i+j-1])alt=false;}if(all13||alt)ok=false;}if(ok&&n<=115)return w;}}
static int stretch(int L){Blk b;b.type=0;b.w=word(L);b.size=nodes(b.w);B.push_back(b);return B.size()-1;}
static bool bigtip;static int tip(){Blk b;b.type=2;if(bigtip||rnd(2)==0){b.w=word(bigtip?88+rnd(14):30+rnd(72));b.size=nodes(b.w);tipword++;}else{int M=1+rnd(17);for(;;){b.g=guest(M,M>=12?rnd(3):0);if(b.g.pi<=4)break;}b.size=M;}B.push_back(b);return B.size()-1;}
static bool in(int&x,int lo,int hi){if(hi<lo)return false;x=lo+rnd(hi-lo+1);return true;}
// an end stretch F with tip G, root on top (free=false) or free
static bool endbr(bool fre,Br&R){bigtip=fre&&getenv("BIG");int G=tip(),g=B[G].size,m=MG;
  auto set=[&](int b,char a,char c){B[b].kind[0]=a;B[b].kind[1]=c;};
  if(fre){int f;if(!in(f,max(75,bigtip?75:g+2*m),104))return false;int p=stretch(f);bool above=rnd(2);set(p,'F',above?'T':'B');B[G].kind[0]=above?'B':'T';
    R.line=above?vector<int>{p,G}:vector<int>{G,p};R.e={{p,1,G,0,R.line[0]}};R.rb=p;R.re=0;arr_used[above?5:6]++;return true;}
  int ar=rnd(5);if(getenv("AR"))ar=atoi(getenv("AR"));int p0,p1,p2;int f,t,l,a,c,r;
  if(ar==0){if(!in(f,max(3*m,g),208)||!in(t,max(m,f-104),min(104,(f-m)/2)))return false;p0=stretch(t);p1=stretch(f-t);set(p0,'T','B');set(p1,'F','T');B[G].kind[0]='B';R.line={p0,p1,G};R.e={{p0,1,p1,0,p0},{p1,1,G,0,p1}};}
  else if(ar==1){if(!in(f,max(5*m,g),300)||!in(t,2*m,min(104,f-3*m))||!in(l,m,min({104,t-m,(f-t-m)/2}))||f-t-l>104)return false;p0=stretch(t);p1=stretch(l);p2=stretch(f-t-l);set(p0,'T','F');set(p1,'T','B');set(p2,'F','T');B[G].kind[0]='B';
    R.line={p0,p1,p2,G};R.e={{p0,1,p1,0,p0},{p1,1,p2,0,p1},{p2,1,G,0,p2}};}
  else if(ar==2){if(!in(f,max(5*m,g+6*m),300)||!in(a,m,min(104,(f-3*m)/2))||!in(c,a+m,min(104,f-2*a-m))||f-a-c>104)return false;p0=stretch(a);p1=stretch(f-a-c);p2=stretch(c);set(p0,'T','B');set(p1,'F','B');set(p2,'F','B');B[G].kind[0]='T';
    R.line={G,p2,p0,p1};R.e={{p0,1,p1,0,p0},{p1,1,p2,0,p2},{p2,1,G,0,G}};}
  else if(ar==3){if(!in(f,max(5*m,g+5*m),300)||!in(r,m,m+20)||!in(a,max({g+m,r+m,2*m}),min({104,f-r-m,(f-r+g-m)/2}))||f-r-a>104)return false;p0=stretch(a);p1=stretch(r);p2=stretch(f-r-a);set(p0,'T','F');set(p1,'T','B');set(p2,'F','T');B[G].kind[0]='B';
    R.line={p2,G,p0,p1};R.e={{p0,1,p1,0,p0},{p1,1,p2,0,G},{p2,1,G,0,p2}};}
  else{if(!in(f,75,104))return false;p0=stretch(f);set(p0,'T','B');B[G].kind[0]='T';R.line={G,p0};R.e={{p0,1,G,0,G}};}
  arr_used[ar]++;R.rb=p0;R.re=0;return true;}
static Br compose(Br P,Br F,bool above,int w){Blk u;u.type=1;u.size=1;u.kind[0]=u.kind[1]='B';B.push_back(u);int U=B.size()-1;int Rb=stretch(w);B[Rb].kind[0]='B';B[Rb].kind[1]='T';
  int A=P.rb;Br N;vector<int>line;for(int b:P.line){line.push_back(b);if(b==A){line.push_back(U);line.push_back(Rb);}}
  for(auto e:P.e){if(e.low==A)e.low=Rb;N.e.push_back(e);}for(auto e:F.e)N.e.push_back(e);
  N.e.push_back({A,P.re,U,0,A});N.e.push_back({U,0,Rb,0,U});
  int low=above?line.back():F.line.back();N.e.push_back({U,0,F.rb,F.re,low});
  if(above){N.line=line;N.line.insert(N.line.end(),F.line.begin(),F.line.end());}else{N.line=F.line;N.line.insert(N.line.end(),line.begin(),line.end());}
  N.rb=Rb;N.re=1;return N;}
// returns 1 valid, 0 invalid, -1 a free place falls outside its block, -2 a piece not labelled
static int realize(Br&N,bool control,long&size){Whole W;vector<int>first(B.size()),cntn(B.size());vector<Tree*>T(B.size(),nullptr);vector<int>owner;
  for(int b:N.line){Blk&k=B[b];first[b]=W.a.size();int n=k.size;for(int i=0;i<n;i++){W.add(-1);owner.push_back(b);}
    if(k.type==1){k.node[0]=k.node[1]=first[b];}
    else if(!k.w.empty()){Tree*t=new Tree(k.w,false);T[b]=t;for(int v=0;v<n;v++)for(int u:t->a[v])if(v<u)W.edge(first[b]+v,first[b]+u);k.node[0]=first[b]+t->first;k.node[1]=first[b]+t->last;if(k.type==2)k.node[1]=k.node[0];}
    else{for(int v=0;v<n;v++)for(int u:k.g.a[v])if(v<u)W.edge(first[b]+v,first[b]+u);k.node[0]=k.node[1]=first[b]+k.g.u;}}
  for(auto&e:N.e)W.edge(B[e.u].node[e.eu],B[e.v].node[e.ev]);
  int n=W.a.size();size=n;vector<int>col(n,-1),st{0};col[0]=0;for(int i=0;i<st.size();i++){int v=st[i];for(int u:W.a[v])if(col[u]<0){col[u]=1-col[v];st.push_back(u);}}
  vector<array<int,2>>cnt(B.size(),{0,0}),below(B.size(),{0,0});vector<int>pos(B.size()),upto(B.size());for(int v=0;v<n;v++)cnt[owner[v]][col[v]]++;
  {array<int,2>acc={0,0};int i=0;for(int b:N.line){pos[b]=i++;below[b]=acc;acc[0]+=cnt[b][0];acc[1]+=cnt[b][1];upto[b]=acc[0]+acc[1];}}
  vector<array<int,2>>loc(B.size(),{-1,-1});
  for(auto&e:N.e){int x=e.u,xe=e.eu,y=e.v,ye=e.ev;if(pos[x]>pos[e.low]){swap(x,y);swap(xe,ye);}if(pos[x]>pos[e.low]||pos[y]<=pos[e.low]){printf("edge does not cross\n");exit(1);}
    int S=upto[e.low]-1,cx=col[B[x].node[xe]],cy=col[B[y].node[ye]];
    char kx=B[x].type==1?'P':B[x].kind[xe],ky=B[y].type==1?'P':B[y].kind[ye];if(cx==cy){printf("colour\n");exit(1);}
    if(kx!='F'&&ky!='F'){if(pos[y]!=pos[x]+1||(kx!='P'&&kx!='T')||(ky!='P'&&ky!='B')){printf("pinned pair %c %c %d\n",kx,ky,pos[y]-pos[x]);exit(1);}
      int d=0;for(int z:{x,y})if(B[z].type==2){d=B[z].w.empty()?B[z].g.pi:-2;}
      if(d==-2)d=2;loc[x][xe]=cnt[x][cx]-1-d;loc[y][ye]=d;if(B[x].type==1)loc[x][0]=0;if(B[y].type==1)loc[y][0]=0;}
    else{if(kx=='F'&&ky=='F'){printf("two free\n");exit(1);}
      bool xf=kx=='F';int p=xf?y:x,pe=xf?ye:xe,q=xf?x:y,qe=xf?xe:ye;int cp=col[B[p].node[pe]],cq=col[B[q].node[qe]];char k=xf?ky:kx;
      int lp=k=='P'?0:k=='B'?1:cnt[p][cp]-2;if(B[p].type==2){int d=B[p].w.empty()?B[p].g.pi:2;lp=k=='B'?d:cnt[p][cp]-1-d;}
      if(B[p].type!=1)loc[p][pe]=lp;int lq=S-(below[p][cp]+lp)-below[q][cq];if(lq<5||lq>cnt[q][cq]-6)return -1;loc[q][qe]=lq;}}
  loc[N.rb][N.re]=cnt[N.rb][col[B[N.rb].node[N.re]]]-2;
  for(int b:N.line){Blk&k=B[b];vector<int>f(k.size);
    if(k.type==1)f[0]=0;
    else if(!k.w.empty()){Piece P(k.w);int l0=loc[b][0],l1=loc[b][1];if(k.type==2){int c1=col[k.node[0]]; (void)c1;int tc=col[first[b]+T[b]->last];l1=k.kind[0]=='B'?cnt[b][tc]-2:1;}
      if(!P.solve(l0,false,l1,false))return -2;f=P.f;}
    else{int u=k.g.u,cu=col[first[b]+u];bool flip=k.kind[0]=='T';for(int v=0;v<k.size;v++){int c=col[first[b]+v];int z=k.g.f[v];if(flip)z=cnt[b][c]-1-z;f[v]=z;}(void)cu;}
    for(int v=0;v<k.size;v++)W.f[first[b]+v]=f[v]+below[b][col[first[b]+v]];}
  if(control){auto&e=N.e[0];int a=B[e.u].node[e.eu],c=B[e.v].node[e.ev];int c2=-1;for(int z:W.a[c])if(z!=a){c2=z;break;}if(c2<0)for(int z:W.a[a])if(z!=c){swap(a,c);c2=z;break;}
    W.a[a].erase(find(W.a[a].begin(),W.a[a].end(),c));W.a[c].erase(find(W.a[c].begin(),W.a[c].end(),a));W.edge(a,c2);}
  for(auto t:T)delete t;return valid_whole(W)?1:0;}
int main(int argc,char**argv){int H=atoi(argv[1]),want=atoi(argv[2]),seed=atoi(argv[3]);bool control=argc>4;rg.seed(seed);
  long good=0,bad=0,rej=0,uns=0,largest=0,smallest=1e9,tries=0;int used[8]={0};time_t t0=time(0);
  while(good+bad<want&&time(0)-t0<(H==1?170:330)){tries++;B.clear();memset(arr_used,0,sizeof arr_used);Br N;int w=34+rnd(14);
    auto junction=[&](Br&out){Br P,F;if(!endbr(false,P)||!endbr(true,F))return false;out=compose(P,F,rnd(2),w);return true;};
    if(H==1){if(!junction(N))continue;}
    else{Br J;if(!junction(J))continue;Br X;w=34+rnd(8);if(rnd(2)){if(!endbr(true,X))continue;N=compose(J,X,rnd(2),w);}else{if(!endbr(false,X))continue;B[J.rb].kind[J.re]='F';N=compose(X,J,rnd(2),w);}}
    long sz;int z=realize(N,control,sz);if(z==-1){rej++;continue;}if(z==-2){uns++;continue;}for(int i=0;i<8;i++)used[i]+=arr_used[i];
    if(z){good++;largest=max(largest,sz);smallest=min(smallest,sz);}else bad++;}
  printf("fit: height %d, seed %d%s: %ld right, %ld wrong, %ld pieces not labelled, %ld draws with a free place outside; sizes %ld-%ld; root on top I %d II %d III %d IV %d top %d; free root tip above %d below %d\n",H,seed,control?" CONTROL":"",good,bad,uns,rej,smallest,largest,used[0],used[1],used[2],used[3],used[4],used[5],used[6]);}
