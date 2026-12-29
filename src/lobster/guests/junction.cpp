// ./junction M K TRIALS SEED [control] : one junction of long_arms_4 section 4, case (a), with K guests of M nodes on each long
// stretch: blocks T', U, B, A stacked and the whole tree tested from the definition (B is kept guest-free here).
// ./check MODE M NRUNS TRIALS SEED [control] : build whole trees "lobster runs with guests" from Statement-D pieces
// stacked in path order (Kotzig), and test each on the whole tree from the definition.  MODE a: ends (p, depth e);
// MODE b: ends (p, q) with q anywhere above the nodes before the last piece.  Guests: random trees of M nodes with an
// alpha-labelling.  control: one joining depth is taken one too large, which must give a wrong labelling.
#include "../../cubic3/solve.h"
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

// a component: a tree with numbers, colours relative to its first spine node
struct Comp{Whole W;vector<int>col;int first=-1,last=-1;int N(int c)const{return count(col.begin(),col.end(),c);}};
static void addPiece(Comp&C,int&entry,int&prev,const Piece&P){int base[2]={C.N(0),C.N(1)};int off=C.W.a.size();for(int v=0;v<P.t.n;v++){int c=entry^P.t.col[v];C.W.add(P.f[v]+base[c]);C.col.push_back(c);}
  for(int v=0;v<P.t.n;v++)for(int u:P.t.a[v])if(v<u)C.W.edge(off+v,off+u);if(prev>=0)C.W.edge(prev,off+P.t.first);if(C.first<0)C.first=off+P.t.first;C.last=prev=off+P.t.last;entry=1-(entry^P.t.col[P.t.last]);}
static void addGuest(Comp&C,int&entry,int&prev,const Guest&G){int base[2]={C.N(0),C.N(1)};int cu=G.col[G.u];int off=C.W.a.size();for(int v=0;v<G.a.size();v++){int c=entry^(G.col[v]^cu);C.W.add(G.f[v]+base[c]);C.col.push_back(c);}
  for(int v=0;v<G.a.size();v++)for(int u:G.a[v])if(v<u)C.W.edge(off+v,off+u);C.W.edge(prev,off+G.u);prev=off+G.u;entry=1-entry;}
// chain with K guests: first spine node on place p (<=4); last at depth e (mode a) or, if aDepth>=0, the whole chain's last
// spine node at depth aDepth of its side (mode b: the last run is split, its second piece at least lastlo nodes).
static bool chain(Comp&C,int M,int K,int n1,int p,int e,int aDepth,int lastlo){vector<Guest>g;for(int k=0;k<K;k++)g.push_back(guest(M,0));int entry=0,prev=-1;
  for(int k=0;k<=K;k++){bool L=k>0,R=k<K;int first=L?g[k-1].delta:p;int last=R?g[k].pi:e;bool mb=(!R&&aDepth>=0);
    if(mb){string w1=run(n1),w2=run(lastlo);Piece P2(w2);Comp D=C;int en=entry,pr=prev;
      // colour of the word's last spine node and the number of nodes of that colour before the last piece
      Piece P1(w1);int e1=1-(entry^P1.t.col[P1.t.last]);int lc=e1^P2.t.col[P2.t.last];int gq=C.N(lc)+(lc==entry?P1.t.N[0]:P1.t.N[1]);int side=P2.t.N[P2.t.col[P2.t.last]];
      int q=gq+side-1-aDepth;int rest=q-gq;if(rest<1)return false;int d=1;if(P2.t.col[P2.t.first]==P2.t.col[P2.t.last]&&rest==d)d=2;
      if(!P1.solve(first,false,d,true)||!P2.solve(d,false,rest,false))return false;addPiece(C,entry,prev,P1);addPiece(C,entry,prev,P2);}
    else{bool split=L&&R&&g[k-1].delta>4&&g[k].pi>4;
      if(split){Piece P1(run(n1)),P2(run(n1));if(!P1.solve(first,false,1,true)||!P2.solve(1,false,last,true))return false;addPiece(C,entry,prev,P1);addPiece(C,entry,prev,P2);}
      else{Piece P(run(n1));if(!P.solve(first,false,last,true))return false;addPiece(C,entry,prev,P);}}
    if(R)addGuest(C,entry,prev,g[k]);}
  return true;}
static void turn(Comp&C){int N[2]={C.N(0),C.N(1)};for(int v=0;v<C.col.size();v++)C.W.f[v]=N[C.col[v]]-1-C.W.f[v];}
int main(int argc,char**argv){int M=atoi(argv[1]),K=atoi(argv[2]),T=atoi(argv[3]),seed=atoi(argv[4]);bool control=argc>5;rg.seed(seed);int n1=max(67,3*M+16);
  long good=0,bad=0,uns=0,largest=0;
  for(int it=0;it<T;it++){
    // the first letter c of the chosen stretch S goes with the junction u (table of long_arms_4 section 5, m = 1)
    int l=rnd(4);char c="eabc"[l];static const int D[4]={0,0,1,1},PP[4]={0,1,0,0};int d=D[l],pd=PP[l];
    Tree ut(string(1,c),true);vector<int>uf(ut.n,-1);bool found=false;{int want_u=ut.N[0]-1-pd;if(want_u!=d){printf("table row wrong\n");return 1;}
      long tot=1;for(int i=0;i<ut.n;i++)tot*=ut.n;for(long m=0;m<tot&&!found;m++){long z=m;for(int v=0;v<ut.n;v++){uf[v]=z%ut.n;z/=ut.n;}
        Whole X;for(int v=0;v<ut.n;v++)X.add(uf[v]);for(int v=0;v<ut.n;v++)for(int u:ut.a[v])if(v<u)X.edge(v,u);
        found=valid_whole(X)&&uf[0]==d&&uf[ut.last]==ut.N[ut.col[ut.last]]-1;}
      if(!found){printf("U not found %c\n",c);return 1;}}
    // the other child stretch T': node next to u at depth d (turned inside out); it has K guests
    Comp Tp;if(!chain(Tp,M,K,n1,d,rnd(5),-1,0)){uns++;continue;}turn(Tp);
    // the branch B: node b on place pd (guest-free here)
    Comp B;if(!chain(B,M,0,n1,pd,rnd(5),-1,0)){uns++;continue;}
    int beta=B.N(0);
    // the rest A of S, read from the far end r: r at depth e, its node a next to u on place beta; then reversed/turned
    Comp A;if(!chain(A,M,K,n1,rnd(5),0,beta,100)){uns++;continue;}turn(A);
    // now in A: its "last" is a (next to U), on place beta; its "first" is r, at depth <= 4
    Comp Uc;{for(int v=0;v<ut.n;v++){Uc.W.add(uf[v]);Uc.col.push_back(ut.col[v]);}for(int v=0;v<ut.n;v++)for(int u:ut.a[v])if(v<u)Uc.W.edge(v,u);}
    // stack T', U, B, A (colours: u = 0)
    Whole W;int base[2]={0,0};auto put=[&](Comp&C,int flip){int off=W.a.size();for(int v=0;v<C.col.size();v++)W.add(C.W.f[v]+base[C.col[v]^flip]);for(int v=0;v<C.col.size();v++)for(int u:C.W.a[v])if(v<u)W.edge(off+v,off+u);base[0]+=C.N(flip);base[1]+=C.N(1-flip);return off;};
    int ot=put(Tp,1),ou=put(Uc,0),ob=put(B,1);int acol=A.col[A.last];int oa=put(A,acol);   // a has colour 0
    int un=ou+0,sn=ou+ut.last;W.edge(un,ot+Tp.first);W.edge(un,control?ob+B.last:ob+B.first);W.edge(sn,oa+A.last);
    int n=W.a.size();largest=max<long>(largest,n);if(valid_whole(W))good++;else bad++;}
  printf("junction: guests of %d nodes, %d per long stretch, seed %d%s: %ld right, %ld wrong, %ld with a piece not found; largest tree %ld\n",M,K,seed,control?" CONTROL":"",good,bad,uns,largest);}
