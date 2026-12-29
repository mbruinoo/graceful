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
int main(int argc,char**argv){char mode=argv[1][0];int M=atoi(argv[2]),K=atoi(argv[3]),T=atoi(argv[4]),seed=atoi(argv[5]);bool control=argc>6;rg.seed(seed);
  int n1=max(67,3*M+16);long good=0,bad=0,unsolved=0,cuts=0,largest=0;
  for(int it=0;it<T;it++){vector<Guest>g;for(int k=0;k<K;k++)g.push_back(guest(M,M>=12?(it%3):0));
    // blocks in the order they are stacked: pieces and guests, alternating along the path
    struct B{int guest=-1;string w;int first=0,last=0;bool fd=false,ld=false;};vector<B>bl;
    int p=rnd(5),e=rnd(5);
    for(int k=0;k<=K;k++){ // run k lies between guest k-1 and guest k
      bool hasL=k>0,hasR=k<K;int first=hasL?g[k-1].delta:p;bool fd=false;int last=hasR?g[k].pi:e;bool ld=true;
      bool split=(hasL&&hasR&&g[k-1].delta>4&&g[k].pi>4)||(mode=='b'&&k==K);
      if(split){B x;x.w=run(n1);x.first=first;x.fd=fd;x.last=1;x.ld=true;bl.push_back(x);B y;y.w=run(n1);y.first=1;y.fd=false;y.last=last;y.ld=ld;bl.push_back(y);cuts++;}
      else{B x;x.w=run(n1);x.first=first;x.fd=fd;x.last=last;x.ld=ld;bl.push_back(x);}
      if(hasR){B x;x.guest=k;bl.push_back(x);}}
    // mode b: choose q above everything before the last piece
    int want=-1;
    if(mode=='b'){ // colour of the word's last spine node, counted over all blocks before the last piece
      long spine=-1;int col=0;vector<int>cnt={0,0};int entry=0;
      for(size_t i=0;i+1<bl.size();i++){if(bl[i].guest<0){Tree t(bl[i].w,false);cnt[entry]+=t.N[0];cnt[1-entry]+=t.N[1];int cl=entry^t.col[t.last];entry=1-cl;}
          else{Guest&G=g[bl[i].guest];int cu=G.col[G.u];for(int v=0;v<G.a.size();v++)cnt[entry^(G.col[v]^cu)]++;entry=1-entry;}}
      Tree t(bl.back().w,false);int lc=entry^t.col[t.last];int gq=cnt[lc],side=t.N[t.col[t.last]];int q=gq+1+rnd(side-1);int rest=q-gq;int d=1;
      Tree t0(bl.back().w,false);if(t0.col[t0.first]==t0.col[t0.last]&&rest==d)d=2;
      bl.back().first=d;bl[bl.size()-2].last=d;bl.back().last=rest;bl.back().ld=false;want=q;(void)spine;(void)col;}
    // stack
    Whole W;int base[2]={0,0};int entry=0;int prev=-1;int firstnode=-1,lastnode=-1;bool ok=true;bool bent=!control;
    for(size_t i=0;i<bl.size()&&ok;i++){
      if(bl[i].guest<0){Piece P(bl[i].w);int last=bl[i].last;if(!bent&&i+1<bl.size()){last++;bent=true;}
        if(!P.solve(bl[i].first,bl[i].fd,last,bl[i].ld)){ok=false;break;}
        int off=W.a.size();for(int v=0;v<P.t.n;v++)W.add(P.f[v]+base[entry^P.t.col[v]]);for(int v=0;v<P.t.n;v++)for(int u:P.t.a[v])if(v<u)W.edge(off+v,off+u);
        if(prev>=0)W.edge(prev,off+P.t.first);if(firstnode<0)firstnode=off+P.t.first;lastnode=off+P.t.last;prev=lastnode;
        base[entry]+=P.t.N[0];base[1-entry]+=P.t.N[1];entry=1-(entry^P.t.col[P.t.last]);}
      else{Guest&G=g[bl[i].guest];int cu=G.col[G.u];int off=W.a.size();int add[2]={0,0};for(int v=0;v<G.a.size();v++){int c=entry^(G.col[v]^cu);W.add(G.f[v]+base[c]);add[c]++;}
        for(int v=0;v<G.a.size();v++)for(int u:G.a[v])if(v<u)W.edge(off+v,off+u);W.edge(prev,off+G.u);prev=off+G.u;base[0]+=add[0];base[1]+=add[1];entry=1-entry;}}
    if(!ok){unsolved++;continue;}
    int n=W.a.size();largest=max<long>(largest,n);bool v=valid_whole(W);
    // ends: first spine node on place p; last on depth e (mode a) or place q (mode b)
    if(v){vector<int>col(n,-1),st{0};col[0]=0;for(int i=0;i<st.size();i++)for(int u:W.a[st[i]])if(col[u]<0){col[u]=1-col[st[i]];st.push_back(u);}int N[2]={0,0};for(int c:col)N[c]++;
      v=W.f[firstnode]==p&&(mode=='a'?W.f[lastnode]==N[col[lastnode]]-1-e:W.f[lastnode]==want);}
    if(v)good++;else bad++;}
  printf("mode %c guests of %d nodes, %d per tree, seed %d%s: %ld right, %ld wrong, %ld with a piece not found; %ld cuts; largest tree %ld\n",mode,M,K,seed,control?" CONTROL":"",good,bad,unsolved,cuts,largest);}
