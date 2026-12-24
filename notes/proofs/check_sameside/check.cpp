// Reader B's program for the same-side theorem. Written from the definitions, before opening cover.cpp, base.cpp
// or referee A's programs, and without anyone else's labellings.
//   check lists N              complete lists of all alpha-labellings to N nodes: every place of every node, demands met,
//                              and every labelling that joining predicts is in the list (test of Lemma 1)
//   check base N0 N1 [cert]    N0..N1 nodes by search only, no joining and no lists: every place of every node (to 30 nodes),
//                              every allowed demand; from 40 nodes on, pairs with a usable cut into good pieces are skipped
//   check all N0 N1            the same without skipping
// Word = spine letters, bit i = letter at step i (0-based), 1 = carries a leaf. Node i = spine step i, node L+i = its leaf.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef unsigned long long U; typedef uint32_t u32;
struct W{int L;U b;int n; int s[2];
  bool one(int i)const{return b>>i&1;}
  void init(){n=0;s[0]=s[1]=0;for(int i=0;i<L;i++){s[i&1]++;n++;if(one(i)){s[1-(i&1)]++;n++;}}}
  U key()const{return b|(1ULL<<L);}
  bool isnode(int v)const{return v<L||(v<2*L&&one(v-L));}
  int step(int v)const{return v<L?v:v-L;} int side(int v)const{return v<L?(v&1):1-((v-L)&1);}
  bool in0(int i)const{return i>0&&i<L-1&&!one(i);} };
static W mk(int L,U b){W w;w.L=L;w.b=b;w.init();return w;}
static W sub(const W&w,int c,int len){return mk(len,(w.b>>c)&((1ULL<<len)-1));}
static W rev(const W&w){U r=0;for(int i=0;i<w.L;i++)if(w.one(i))r|=1ULL<<(w.L-1-i);return mk(w.L,r);}
static vector<W> wordsOf(int n){set<pair<int,U>> S; // no two neighbouring 0s; 0s other than end letters at one parity
  for(int ep=0;ep<2;ep++){function<void(int,U,int)> rec=[&](int L,U b,int m){
      if(m==n&&L>=2)S.insert({L,b}); if(m>=n)return;
      bool z=L>0&&!(b>>(L-1)&1);
      if(z&&L>1&&((L-1)&1)!=ep)return;
      if(m+2<=n)rec(L+1,b|(1ULL<<L),m+2);
      if(!z)rec(L+1,b,m+1);}; rec(0,0,0);}
  vector<W>r;for(auto&p:S)r.push_back(mk(p.first,p.second));return r;}
// ---------- tables: T[v][a][t] = mask of b;  a, b = places of first and last spine node
struct Tab{W w;int A,L;vector<U>d;vector<int>off; vector<char>good; bool allgood=false;
  void init(const W&x){w=x;L=w.L;A=w.s[0];off.assign(2*L,-1);int o=0;for(int v=0;v<2*L;v++)if(w.isnode(v)){off[v]=o;o+=A*w.s[w.side(v)];}d.assign(o,0);good.assign(2*L,0);}
  U&at(int v,int a,int t){return d[off[v]+a*w.s[w.side(v)]+t];}
  U at(int v,int a,int t)const{return d[off[v]+a*w.s[w.side(v)]+t];} };
static vector<vector<Tab>> TB; static unordered_map<U,int> IDX;
static const Tab* get(const W&w){auto it=IDX.find(w.key());return it==IDX.end()?nullptr:&TB[w.n][it->second];}
static U revbits(U m,int k){U r=0;while(m){int i=__builtin_ctzll(m);m&=m-1;r|=1ULL<<(k-1-i);}return r;}
static string tdir(){return getenv("TABS")?getenv("TABS"):"";}
static bool loadN(int n){if(tdir()=="")return false;FILE*f=fopen((tdir()+"/list"+to_string(n)).c_str(),"rb");if(!f)return false;for(auto&T:TB[n])if(fread(T.d.data(),8,T.d.size(),f)!=T.d.size()){fclose(f);exit(2);}fclose(f);return true;}
static void saveN(int n){if(tdir()=="")return;string p=tdir()+"/list"+to_string(n);FILE*f=fopen((p+".tmp").c_str(),"wb");for(auto&T:TB[n])fwrite(T.d.data(),8,T.d.size(),f);fclose(f);rename((p+".tmp").c_str(),p.c_str());}
static void addLab(Tab&T,const int*pl){const W&w=T.w;int L=w.L,sb=w.s[(L-1)&1];
  for(int v=0;v<2*L;v++)if(w.isnode(v)){T.at(v,pl[0],pl[v])|=1ULL<<pl[L-1];
    T.at(v,w.s[0]-1-pl[0],w.s[w.side(v)]-1-pl[v])|=1ULL<<(sb-1-pl[L-1]);}}
// check from the definition
static bool isAlpha(const W&w,const int*pl){U seen[2]={0,0};for(int v=0;v<2*w.L;v++)if(w.isnode(v)){int s=w.side(v);if(pl[v]<0||pl[v]>=w.s[s]||(seen[s]>>pl[v]&1))return false;seen[s]|=1ULL<<pl[v];}
  U sums=0;int e=0;for(int i=0;i<w.L;i++){if(i+1<w.L){int x=pl[i]+pl[i+1];if(sums>>x&1)return false;sums|=1ULL<<x;e++;}if(w.one(i)){int x=pl[i]+pl[w.L+i];if(sums>>x&1)return false;sums|=1ULL<<x;e++;}}
  return e==w.n-1&&sums==(e==64?~0ULL:(1ULL<<e)-1);}
// ---------- search: fill places 0,1,2,... on both sides in turn; after places 0..s are filled, sum s must be there once
struct Srch{W w;int N;vector<int>adj[128];int pl[128];int at[2][64];U sums;U dom[128];long nodes,lim;bool all;mt19937 rng;function<void()> cb;bool found;
  vector<int> sd[2];
  void init(const W&x){w=x;N=2*w.L;for(int v=0;v<N;v++)adj[v].clear();sd[0].clear();sd[1].clear();
    for(int i=0;i<w.L;i++){if(i+1<w.L){adj[i].push_back(i+1);adj[i+1].push_back(i);}if(w.one(i)){adj[i].push_back(w.L+i);adj[w.L+i].push_back(i);}}
    for(int v=0;v<N;v++)if(w.isnode(v)){sd[w.side(v)].push_back(v);dom[v]=~0ULL;}}
  bool put(int v,int p,U&ns){ns=sums;for(int x:adj[v])if(pl[x]>=0){int q=pl[x]+p;if(ns>>q&1)return false;ns|=1ULL<<q;}return true;}
  void rec(int k){ // k-th slot: side k&1, place k>>1
    if(found&&!all)return; if(++nodes>lim&&!all)return;
    int s=k&1,p=k>>1;
    if(k>0&&s==0){int q=p-1; if(q<=w.n-2&&!(sums>>q&1))return;}
    if(p>=w.s[0]&&p>=w.s[1]){ if(__builtin_popcountll(sums)==w.n-1){found=true;cb();}return;}
    if(p>=w.s[s]||at[s][p]>=0){rec(k+1);return;}
    // is sum p already there, or can only be made now?
    int c[64],m=0;for(int v:sd[s])if(pl[v]<0&&(dom[v]>>p&1))c[m++]=v;
    if(!all)shuffle(c,c+m,rng);
    U old=sums;
    // on the second side of the pair: sum p must come from this place unless present or a later filled slot is preset
    bool need=s==1&&p<=w.n-2&&!(old>>p&1);
    int tried[8],nt=0;(void)tried;(void)nt;
    for(int i=0;i<m;i++){int v=c[i];U ns;if(!put(v,p,ns))continue;if(need&&!(ns>>p&1))continue;
      pl[v]=p;at[s][p]=v;sums=ns;rec(k+1);sums=old;pl[v]=-1;at[s][p]=-1;if((found||nodes>lim)&&!all)return;}
  }
  bool start(int v,int t){memset(pl,-1,sizeof pl);memset(at,-1,sizeof at);sums=0;nodes=0;found=false;if(v>=0){pl[v]=t;at[w.side(v)][t]=v;}rec(0);return found;}
};
// ---------- demands. side end code: wish 0 = "not on the first 5", 1 = "not on the last 5"; parity 0/1
static const int J=5;
static bool allowed(const W&w,int v,int t,int w1,int p1,int w2,int p2){ // w1<0: no demand at that end
  int L=w.L,sv=w.side(v);
  if(t==w.s[sv]-1&&t!=0){ // turn inside out
    int sa=w.s[0],sb=w.s[(L-1)&1];t=0;if(w1>=0){w1=1-w1;p1=(sa-1-p1)&1;}if(w2>=0){w2=1-w2;p2=(sb-1-p2)&1;}
    // parity condition itself is unchanged: evaluate with the turned places
  }
  int par[64];for(int i=0;i<L;i++)par[i]=-1;
  if(v<L)par[v]=t&1; if(w1>=0)par[0]=p1; if(w2>=0)par[L-1]=p2;
  if(t==0&&v>=L){int q=v-L;par[q]=0;int cand[2],m=0;for(int x:{q-1,q+1})if(x>=0&&x<L){
      if(x==0&&w1>=0&&(w1==0||p1==0))continue; if(x==L-1&&w2>=0&&(w2==0||p2==0))continue;cand[m++]=x;}
    if(m==1&&par[cand[0]]<0)par[cand[0]]=1;}
  int sum=0;for(int i=0;i<L;i++){int deg=(i>0)+(i<L-1)+w.one(i);if(deg!=2)continue;if(par[i]<0)return true;sum+=par[i];}
  return ((sum^((w.s[0]-1)*(w.s[1]-1)))&1)==0;}
static U wmask(int size,int wish,int p){U m=0;for(int i=0;i<size;i++)if((i&1)==p&&(wish==0?i>=J:i<size-J))m|=1ULL<<i;return m;}
struct Dem{int t,w1,p1,w2,p2;};
template<class F> static void demands(const W&w,int v,F f){int i=w.step(v);bool l=i>0,r=i<w.L-1;
  for(int t=0;t<w.s[w.side(v)];t++)for(int x=0;x<(l?4:1);x++)for(int y=0;y<(r?4:1);y++){
    Dem d{t,l?x>>1:-1,x&1,r?y>>1:-1,y&1};if(allowed(w,v,t,d.w1,d.p1,d.w2,d.p2))f(d);}}
static void masks(const W&w,const Dem&d,U&A,U&B){int sa=w.s[0],sb=w.s[(w.L-1)&1];A=d.w1<0?((1ULL<<sa)-1):wmask(sa,d.w1,d.p1);B=d.w2<0?((1ULL<<sb)-1):wmask(sb,d.w2,d.p2);}
// ---------- joining: cut after c letters; all triples for v from tables of the pieces; x outside, y inside
static void joinV(const W&w,int v,int c,vector<U>&M){ // M[a*sv+t]
  const Tab*X=get(sub(w,0,c)),*Y=get(sub(w,c,w.L-c));if(!X||!Y){fprintf(stderr,"piece missing\n");exit(1);}
  int L=w.L,sv=w.s[w.side(v)],i=w.step(v);bool lf=v>=L; int f=c&1; // side s of w is side s^f of y
  int P=(c-1)&1; int Px=X->w.s[P]; int Bx=X->w.s[(L-1)&1]; int u0=0;(void)u0;
  int Qy=Y->w.s[0]; int Rx=X->w.s[w.side(v)];
  if(i>=c){int vy=lf?(Y->L+i-c):i-c;int Ry=Y->w.s[w.side(v)^f];
    for(int a=0;a<X->A;a++){U z=X->at(c-1,a,0);(void)z;U zs=0;for(int q=0;q<Px;q++)if(X->at(c-1,a,q))zs|=1ULL<<q;
      while(zs){int q=__builtin_ctzll(zs);zs&=zs-1;int d=Px-1-q;if(d>=Qy)continue;
        for(int t=0;t<Ry;t++)M[a*sv+Rx+t]|=Y->at(vy,d,t)<<Bx;}}}
  else{int vx=lf?(X->L+i):i;int Rxx=X->w.s[w.side(v)];
    // y with u on place d: set of places of the last node; use table entry of v=u
    vector<U> E(Px,0);for(int q=0;q<Px;q++){int d=Px-1-q;if(d<Qy)E[q]=Y->at(0,d,d)<<Bx;}
    for(int a=0;a<X->A;a++)for(int t=0;t<Rxx;t++){U z=X->at(vx,a,t);U r=0;while(z){int q=__builtin_ctzll(z);z&=z-1;r|=E[q];}M[a*sv+t]|=r;}}}
static void turnClose(const W&w,int v,vector<U>&M){int A=w.s[0],sv=w.s[w.side(v)],sb=w.s[(w.L-1)&1];vector<U>N(M);
  for(int a=0;a<A;a++)for(int t=0;t<sv;t++)N[(A-1-a)*sv+sv-1-t]|=revbits(M[a*sv+t],sb);M.swap(N);}
// ---------- usable cuts (Lemma 1), v in y; the mirror image is asked for the reversed word
static bool hasIn0(const W&w,int except=-1){for(int i=1;i<w.L-1;i++)if(!w.one(i)&&i!=except)return true;return false;}
static bool tightLeft(const W&w,int v){ // v near the left end of w: shapes C, D, E
  if(v<w.L)return false;int i=v-w.L;if(i==0){return !hasIn0(w,1);} // D (none) or E (bare at step 1)
  if(i==1&&w.L>4&&!w.one(2))return !hasIn0(w,2);return false;}
static int mir(const W&w,int v){return v<w.L?w.L-1-v:w.L+(w.L-1-(v-w.L));}
static bool usableL(const W&w,int v,int c,const W&x,const W&y){
  int i=w.step(v);if(i<c+1)return false; int R=w.side(v),P=(c-1)&1,Q=c&1,f=c&1;
  if(x.s[R]>y.s[R^f])return false; if(y.s[Q^f]-x.s[P]>J)return false;
  bool z1=w.one(c-1),u1=w.one(c),x0=hasIn0(x);
  if(!z1&&!x0&&x.one(0))return false;
  int vy=v<w.L?v-c:y.L+(i-c);
  if(!u1&&!(hasIn0(y,vy<y.L?vy:-1)||(!y.one(y.L-1)&&!(vy<y.L&&y.in0(vy)))))return false;
  bool tn=tightLeft(y,vy),tf=tightLeft(rev(y),mir(y,vy));
  if(tn||tf){if(!u1)return false;if(!x0&&!(tf&&!tn&&y.s[R^f]>=x.s[R]+2))return false;}
  return true;}
static int MINP=20,ALLFROM=31;
static bool goodPiece(const W&w,int v){if(w.n<MINP)return false;if(w.n>=ALLFROM)return true;const Tab*T=get(w);return T&&T->good[v];}
static bool minside(const W&w){return w.s[0]>=7&&w.s[1]>=7;}
static bool cutOne(const W&w,int v){int i=w.step(v);for(int c=2;c<=i-1;c++){W x=sub(w,0,c),y=sub(w,c,w.L-c);if(x.n<MINP||y.n<MINP||!minside(x)||!minside(y))continue;
    if(!usableL(w,v,c,x,y))continue;int vy=v<w.L?v-c:y.L+(i-c);if(goodPiece(x,c-1)&&goodPiece(y,vy))return true;}return false;}
static bool hasCut(const W&w,int v){return cutOne(w,v)||cutOne(rev(w),mir(w,v));}
static string str(const W&w){string s;for(int i=0;i<w.L;i++)s+=w.one(i)?'1':'0';return s;}
#include "search.h"
static vector<W> canon(int n){vector<W>r;for(auto&w:wordsOf(n))if(rev(w).key()>=w.key())r.push_back(w);return r;}
static bool met(const Tab&T,int v,const Dem&d){U A,B;masks(T.w,d,A,B);for(U m=A;m;m&=m-1)if(T.at(v,__builtin_ctzll(m),d.t)&B)return true;return false;}
static bool loneTwo(const W&w,int v){int c=0;for(int s=0;s<w.L;s++)c+=((s>0)+(s<w.L-1)+w.one(s))==2;return v<w.L&&c==1&&((v>0)+(v<w.L-1)+w.one(v))==2;}
static int lists(int N){TB.resize(N+1);double t0=omp_get_wtime();
  for(int n=2;n<=N;n++){auto ws=wordsOf(n);TB[n].resize(ws.size());for(size_t i=0;i<ws.size();i++)TB[n][i].init(ws[i]);
    long lab=0,miss=0,exc=0,pairs=0,nd=0,un=0,joined=0,excl=0;vector<string> ex;
    #pragma omp parallel for schedule(dynamic,1) reduction(+:lab,miss,exc,pairs,nd,un,joined,excl)
    for(size_t i=0;i<ws.size();i++){Tab&T=TB[n][i];const W&w=T.w;Srch S;S.init(w);S.all=true;S.lim=LONG_MAX;S.cb=[&](){lab++;if(!isAlpha(w,S.pl)){puts("WRONG");exit(1);}addLab(T,S.pl);};S.start(-1,0);
      for(int v=0;v<2*w.L;v++)if(w.isnode(v)){pairs++;int sv=w.s[w.side(v)];vector<U>M(T.A*sv,0);for(int c=2;c<=w.L-2;c++)joinV(w,v,c,M);turnClose(w,v,M);
        for(int k=0;k<T.A*sv;k++){joined+=__builtin_popcountll(M[k]);if(M[k]&~T.d[T.off[v]+k]){puts("JOINING GIVES SOMETHING NOT IN THE LIST");exit(1);}}
        for(int t=0;t<sv;t++){bool h=false;for(int a=0;a<T.A&&!h;a++)h=T.at(v,a,t)!=0;if(!h){if(loneTwo(w,v)&&(t&1))exc++;else{miss++;if(n>=14){
            #pragma omp critical
            ex.push_back(str(w)+" node "+to_string(v)+" place "+to_string(t));}}}else if(loneTwo(w,v)&&(t&1)){puts("EXCEPTION MET");exit(1);}}
        if(n>=15){demands(w,v,[&](const Dem&d){nd++;un+=!met(T,v,d);});
          int st=w.step(v);bool l=st>0,r=st<w.L-1;for(int t=0;t<sv;t++)for(int x=0;x<(l?4:1);x++)for(int y=0;y<(r?4:1);y++){Dem d{t,l?x>>1:-1,x&1,r?y>>1:-1,y&1};
            if(!allowed(w,v,t,d.w1,d.p1,d.w2,d.p2)){excl++;if(met(T,v,d)){puts("EXCLUDED DEMAND MET");exit(1);}}}}}}
    for(size_t i=0;i<ws.size();i++)IDX[ws[i].key()]=i;
    printf("n=%d words %zu labellings %ld | (node,place) pairs missing %ld, exception %ld | allowed demands %ld not met %ld, excluded %ld none met | triples from joining %ld all in the lists | %.0fs\n",n,ws.size(),lab,miss,exc,nd,un,excl,joined,omp_get_wtime()-t0);
    for(auto&e:ex)printf("   missing: %s\n",e.c_str());fflush(stdout);}
  return 0;}
int main(int ac,char**av){string mode=av[1];if(mode=="lists")return lists(atoi(av[2]));
  int N0=atoi(av[2]),N1=atoi(av[3]);bool skip=mode=="base";FILE*cf=ac>4?fopen(av[4],"w"):nullptr;
  if(const char*g=getenv("GOOD")){ifstream f(g);string a;int v;TB.resize(31);for(int n=20;n<=30;n++){auto ws=wordsOf(n);TB[n].resize(ws.size());for(size_t i=0;i<ws.size();i++){TB[n][i].init(ws[i]);IDX[ws[i].key()]=i;}}
    while(f>>a>>v){U b=0;for(size_t k=0;k<a.size();k++)if(a[k]=='1')b|=1ULL<<k;TB[mk(a.size(),b).n][IDX.at(b|(1ULL<<a.size()))].good[v]=1;}}
  FILE*gf=getenv("GOODOUT")?fopen(getenv("GOODOUT"),"w"):nullptr;double t0=omp_get_wtime();
  for(int n=N0;n<=N1;n++){auto ws=canon(n);long pairs=0,cut=0,nd=0,lab=0,open=0,badp=0,places=0,miss=0,maxl=0;vector<string> ex;
    #pragma omp parallel for schedule(dynamic,1) reduction(+:pairs,cut,nd,lab,open,badp,places,miss) reduction(max:maxl)
    for(size_t i=0;i<ws.size();i++){const W&w=ws[i];Tab T;T.init(w);Mrv S;S.init(w);S.rng.seed(777+i);int pl[128];string out,gout;
      auto keep=[&](int v,int t,U A,U B){if(!isAlpha(w,pl)||pl[v]!=t||!(A>>pl[0]&1)||!(B>>pl[w.L-1]&1)){puts("WRONG LABELLING");exit(1);}addLab(T,pl);lab++;
        if(cf){out+=str(w);for(int x=0;x<2*w.L;x++)if(w.isnode(x))out+=" "+to_string(pl[x]);out+="\n";}};
      auto look=[&](int v,int t,U A,U B,int rounds){long lim=300;for(int r=0;r<rounds;r++){for(int k=0;k<(r?20:40);k++)if(S.run(v,t,A,B,lim,pl)){keep(v,t,A,B);maxl=max(maxl,lim);return true;}lim*=8;}return false;};
      for(int v=0;v<2*w.L;v++)if(w.isnode(v)){pairs++;int sv=w.s[w.side(v)];
        if(n<=30)for(int t=0;t<sv;t++){if(loneTwo(w,v)&&(t&1))continue;places++;bool h=false;for(int a=0;a<T.A&&!h;a++)h=T.at(v,a,t)!=0;U f=~0ULL;if(!h&&!look(v,t,f,f,6)){miss++;
            #pragma omp critical
            ex.push_back("PLACE "+str(w)+" node "+to_string(v)+" place "+to_string(t));}}
        if(n<20)continue; if(skip&&n>=40&&hasCut(w,v)){cut++;continue;}
        bool g=true;demands(w,v,[&](const Dem&d){nd++;if(met(T,v,d))return;U A,B;masks(w,d,A,B);if(d.w1<0)A=~0ULL;if(d.w2<0)B=~0ULL;
          if(A&&B&&look(v,d.t,A,B,n<31?(g?3:1):7))return;open++;g=false;if(n>30){
            #pragma omp critical
            ex.push_back(str(w)+" node "+to_string(v)+" place "+to_string(d.t)+" ends "+to_string(d.w1)+","+to_string(d.p1)+" "+to_string(d.w2)+","+to_string(d.p2));}});
        badp+=!g;if(g&&n<=30){gout+=str(w)+" "+to_string(v)+"\n";W r=rev(w);if(r.key()!=w.key())gout+=str(r)+" "+to_string(mir(w,v))+"\n";}}
      if(cf||gf){
      #pragma omp critical
      {if(cf)fputs(out.c_str(),cf);if(gf)fputs(gout.c_str(),gf);}}}
    printf("n=%d words %zu (one of each mirror pair) pairs %ld",n,ws.size(),pairs);if(n<=30)printf(" | places %ld missing %ld",places,miss);
    if(n>=20)printf(" | usable cut %ld, by search %ld pairs, %ld demands, open %ld in %ld pairs",cut,pairs-cut,nd,open,badp);
    printf(" | labellings %ld, largest step limit used %ld | %.0fs\n",lab,maxl,omp_get_wtime()-t0);for(size_t q=0;q<ex.size()&&q<10;q++)printf("   open: %s\n",ex[q].c_str());fflush(stdout);if(gf)fflush(gf);if(cf)fflush(cf);}
}
