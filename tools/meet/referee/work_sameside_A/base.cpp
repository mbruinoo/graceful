#include "lns.h"
#include "fastcut.h"
// Own base program. Tables G_w[v] = set of triples (place of first spine node, place of v, place of last spine node):
// complete lists to N0 nodes, then joins at every spine edge, then a random walk in the alpha-labellings of w for what joins miss.
static u64 rev64(u64 x,int k){u64 r=0;while(x){int b=__builtin_ctzll(x);x&=x-1;r|=1ull<<(k-1-b);}return r;}
struct Tab{ Tree T; int F,La,ls; vector<int> off; vector<u64> g; vector<char> good; // row(v,f,t)=bits over l
  Tab(){} Tab(const string&w):T(w){ls=T.side[T.L-1];F=T.sz[0];La=T.sz[ls];off.resize(T.n+1);off[0]=0;for(int v=0;v<T.n;v++)off[v+1]=off[v]+F*T.sz[T.side[v]];g.assign(off[T.n],0);good.assign(T.n,0);}
  u64*row(int v,int f){return &g[off[v]+f*T.sz[T.side[v]]];}
  void put(const vector<int>&p){ int f=p[0],l=p[T.L-1]; for(int v=0;v<T.n;v++){int R=T.sz[T.side[v]];row(v,f)[p[v]]|=1ull<<l;row(v,F-1-f)[R-1-p[v]]|=1ull<<(La-1-l);} }
  u64 pr(int f){return row(0,f)[f];} // pairs (first,last)
  void close(int v){ int R=T.sz[T.side[v]]; for(int f=0;f<F;f++)for(int t=0;t<R;t++){u64 a=row(v,f)[t]; if(a)row(v,F-1-f)[R-1-t]|=rev64(a,La);} }
};
unordered_map<string,int> id; vector<Tab> TB; int NT;
int mapnode(const Tree&T,const Tree&P,int v,int c,bool right){ // node of w -> node of piece
  int s=T.step[v]-(right?c:0); return T.isleaf[v]?P.leafof[s]:s;}
void joins(Tab&W,int v){ Tree&T=W.T; int L=T.L,s=T.step[v];
  for(int c=1;c<L;c++){ auto ix=id.find(T.w.substr(0,c)),iy=id.find(T.w.substr(c)); if(ix==id.end()||iy==id.end())continue; Tab&X=TB[ix->second],&Y=TB[iy->second];
    if(X.T.n>=T.n||Y.T.n>=T.n)continue; int P=(c-1)&1,Q=c&1,Px=X.T.sz[P],Qy=Y.T.sz[0],D=min(Px,Qy); int shl=X.T.sz[W.ls],R=T.side[v],Rx=X.T.sz[R];
    if(s<c){ int vx=mapnode(T,X.T,v,c,false),Rn=X.T.sz[X.T.side[vx]]; vector<u64> E(D);for(int d=0;d<D;d++)E[d]=Y.pr(d)<<shl;
      for(int f=0;f<X.F;f++){u64*a=X.row(vx,f),*b=W.row(v,f);for(int t=0;t<Rn;t++){u64 m=a[t]; while(m){int p=__builtin_ctzll(m);m&=m-1;int d=Px-1-p;if(d<D)b[t]|=E[d];}}}
    } else { int vy=mapnode(T,Y.T,v,c,true),Rn=Y.T.sz[Y.T.side[vy]]; for(int f=0;f<X.F;f++){u64 m=X.pr(f);u64*b=W.row(v,f)+Rx; while(m){int p=__builtin_ctzll(m);m&=m-1;int d=Px-1-p;if(d>=D)continue;u64*a=Y.row(vy,d);for(int t=0;t<Rn;t++)b[t]|=a[t]<<shl;}}
    } }
  W.close(v); }
struct Dem{int v,t,a,b;};
u64 MASK[64][4];
void unmet(Tab&W,int v,vector<Dem>&o,long&al){ Tree&T=W.T;bool ha=T.step[v]!=0,hb=T.step[v]!=T.L-1;int R=T.sz[T.side[v]];
  for(int t=0;t<R;t++){ u64 col[2]={0,0}; bool got[4][4]={};
    for(int f=0;f<W.F;f++){u64 r=W.row(v,f)[t]; if(!r)continue; for(int a=0;a<(ha?4:1);a++)if(!ha||(MASK[W.F][a]>>f&1))for(int b=0;b<(hb?4:1);b++)if(!hb||(r&MASK[W.La][b]))got[a][b]=true;}
    for(int a=0;a<(ha?4:1);a++)for(int b=0;b<(hb?4:1);b++){ if(!allowed(T,v,t,ha?a:-1,hb?b:-1)){ if(got[a][b]){printf("EXCLUDED BUT FOUND %s v%d t%d %d %d\n",T.w.c_str(),v,t,a,b);exit(1);} continue;} al++; if(!got[a][b])o.push_back({v,t,ha?a:-1,hb?b:-1});} } }
bool met(Tab&W,const Dem&d){Tree&T=W.T;for(int f=0;f<W.F;f++)if((d.a<0||(MASK[W.F][d.a]>>f&1))&&(W.row(d.v,f)[d.t]&(d.b<0?~0ull:MASK[W.La][d.b])))return true;return false;}
void enumall(Tab&W){ Tree&T=W.T; vector<int> ord,par(T.n,-1); for(int i=0;i<T.L;i++){ord.push_back(i);par[i]=i-1;if(T.leafof[i]>=0)ord.push_back(T.leafof[i]),par[T.leafof[i]]=i;}
  vector<int>p(T.n);u64 us[2]={0,0},sm=0; function<void(int)> rec=[&](int i){ if(i==T.n){W.put(p);return;} int x=ord[i],S=T.side[x]; for(int q=0;q<T.sz[S];q++){if(us[S]>>q&1)continue;int z=par[x]>=0?p[par[x]]+q:-1;if(z>=0&&(sm>>z&1))continue; if(z>T.n-2)break; p[x]=q;us[S]|=1ull<<q;if(z>=0)sm|=1ull<<z;rec(i+1);us[S]^=1ull<<q;if(z>=0)sm^=1ull<<z;} }; rec(0); }
long jt=0,ja=0; // joins against complete lists
struct St{long al=0,um=0,sf=0,op=0,bad=0,chk=0,wrong=0;};
void search(Tab&W,vector<Dem>&u,Rng&r,long moves,int tries,St&S,vector<Dem>&open){ // every labelling met on the way goes into the tables
  Lns D(W.T,r); vector<Dem> todo=u, late;
  for(int k=0;k<tries&&!todo.empty();k++){ late.clear();
    while(!todo.empty()){ // nearest unmet demand from the present labelling
      size_t w=0; vector<Dem> z; for(auto&d:todo)if(!met(W,d))z.push_back(d); todo.swap(z); if(todo.empty())break;
      double be=1e9; for(size_t i=0;i<todo.size();i++){double e=D.energy(todo[i].v,todo[i].t,todo[i].a,todo[i].b)+r.f()*0.3;if(e<be)be=e,w=i;}
      Dem d=todo[w]; todo[w]=todo.back();todo.pop_back(); if(k==0)S.sf++;
      if(D.find(d.v,d.t,d.a,d.b,moves<<k,k%3==1?0.9:0.55,[&](vector<int>&p){W.put(p);})){ W.put(D.pl);S.chk++; if(!isalpha_lab(W.T,D.pl)||!met(W,d)){puts("WRONG");exit(1);} }
      else { late.push_back(d); D.zig(); for(int i=0;i<300;i++)D.move(-1); } }
    todo=late; }
  for(auto&d:todo)if(!met(W,d)){S.op++;open.push_back(d);} }
bool goodpiece(const string&p,int s,bool leaf,int n){ if(n>=31)return true; if(n<20)return false; auto it=id.find(p); if(it==id.end())return false; Tab&X=TB[it->second]; return X.good[leaf?X.T.leafof[s]:s]; }
bool hascut(const string&w,const Ctx&C,int s,bool lf){ int L=w.size(); for(int c=4;c<=min(s,L-4);c++){ int nx=C.pe[c]+C.po[c],ny=C.pe[L]+C.po[L]-nx; if(nx<20||ny<20||!C.usable(s,lf,c))continue; if(goodpiece(w.substr(c),s-c,lf,ny)&&goodpiece(w.substr(0,c),c-1,false,nx))return true;} return false;}
unordered_map<string,vector<vector<int>>> CERT; long cread=0,cwrong=0; // labellings from a file, each checked here from the definition before use
void readcert(const char*fn){ ifstream f(fn); string l; while(getline(f,l)){ size_t k=l.find(" : "); if(k==string::npos||l[k+3]=='o')continue; string w=l.substr(0,l.find(' ')); Tree T(w); istringstream i(l.substr(k+3)); vector<int>p; int x; while(i>>x)p.push_back(x); cread++;
    if((int)p.size()!=T.n||!inS(w)||!isalpha_lab(T,p)){cwrong++;continue;} string r(w.rbegin(),w.rend()); if(r<w){Tree R(r);vector<int>q(T.n);for(int v=0;v<T.n;v++){int s=T.L-1-T.step[v];q[T.isleaf[v]?R.leafof[s]:s]=p[v];} CERT[r].push_back(q);} else CERT[w].push_back(p);} 
  printf("labellings read %ld, wrong %ld\n",cread,cwrong);}
int main(int ac,char**a){ setvbuf(stdout,0,_IOLBF,0); if(getenv("CERT"))readcert(getenv("CERT")); int N0=atoi(a[1]);NT=atoi(a[2]);int N1=atoi(a[3]);long mv=atol(a[4]); int D0=atoi(a[7]); /* directed search from D0 nodes on */ double tl=atof(a[5]);
  for(int k=0;k<64;k++)for(int q=0;q<4;q++)MASK[k][q]=dmask(k,q);
  auto T0=chrono::steady_clock::now(); auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-T0).count();}; 
  vector<int> st(N1+2); { for(int n=1;n<=NT;n++){st[n]=TB.size();for(auto&w:words(n)){id[w]=TB.size();TB.emplace_back(w);}} st[NT+1]=TB.size(); }
  for(int n=1;n<=NT;n++){ St S; long pairs=0,wc=0;
    #pragma omp parallel for schedule(dynamic,1) reduction(+:pairs,wc)
    for(int i=st[n];i<st[n+1];i++){ Tab&W=TB[i]; string rv(W.T.w.rbegin(),W.T.w.rend()); if(rv<W.T.w)continue; wc++; Rng r{(u64)i*7919+88172645463325252ull}; St q; vector<Dem>u,open;
      if(n<=N0){enumall(W); if(getenv("JTEST")){Tab J(W.T.w);long k=0,all=0;for(int v=0;v<n;v++)joins(J,v);for(size_t i=0;i<J.g.size();i++){all+=__builtin_popcountll(W.g[i]);k+=__builtin_popcountll(J.g[i]);if(J.g[i]&~W.g[i]){puts("JOIN GIVES A TRIPLE THAT DOES NOT EXIST");exit(1);}}
        #pragma omp critical
        {jt+=k;ja+=all;}}} else for(int v=0;v<n;v++)joins(W,v);
      {auto it=CERT.find(W.T.w); if(it!=CERT.end())for(auto&p:it->second)W.put(p);}
      if(n>N0&&n<=30){ long cm=atol(a[6]); Lns D(W.T,r); for(long k=0;k<cm;k++){ if(k%5000==0)D.zig(); if(D.move(-1))W.put(D.pl);} if(!isalpha_lab(W.T,D.pl)){puts("WRONG WALK");exit(1);} }
      if(n>=20){ for(int v=0;v<n;v++)unmet(W,v,u,q.al); q.um=u.size(); if(n>=D0){ for(int j=u.size()-1;j>0;j--)swap(u[j],u[r()%(j+1)]); search(W,u,r,mv,n<31?2:9,q,open); } else open=u;
        fill(W.good.begin(),W.good.end(),1); vector<Dem>still; for(auto&d:open)if(!met(W,d))W.good[d.v]=0,still.push_back(d); q.op=still.size(); for(char g:W.good)q.bad+=!g; }
      pairs+=n; Tab&V=TB[id[rv]]; for(int v=0;v<n;v++){ int z=T0.time_since_epoch().count()*0+0; (void)z; int s=W.T.L-1-W.T.step[v],y=W.T.isleaf[v]?V.T.leafof[s]:s,R=W.T.sz[W.T.side[v]];
          for(int f=0;f<W.F;f++)for(int t=0;t<R;t++){u64 m=W.row(v,f)[t];while(m){int l=__builtin_ctzll(m);m&=m-1;V.row(y,l)[t]|=1ull<<f;}} if(&V!=&W)V.good[y]=W.good[v]; }
      #pragma omp critical
      {S.al+=q.al;S.um+=q.um;S.sf+=q.sf;S.op+=q.op;S.bad+=q.bad;S.chk+=q.chk;S.wrong+=q.wrong;} }
    if(getenv("JTEST"))printf("n=%d so far: triples from joins %ld, all in the complete lists (%ld triples)\n",n,jt,ja);
    if(n>=N0-1)printf("n=%d words %ld pairs %ld allowed %ld unmet by joins %ld searched %ld found+checked %ld open %ld pairs not good %ld  [%.0fs]\n",n,wc,pairs,S.al,S.um,S.sf,S.chk,S.op,S.bad,el()); }
  if(ac>8){ofstream o(a[8]);for(auto&W:TB)if(W.T.n>=20&&W.T.n<=30)for(int v=0;v<W.T.n;v++)if(W.good[v])o<<W.T.w<<' '<<W.T.step[v]<<' '<<W.T.isleaf[v]<<'\n';}
  for(int n=NT+1;n<=N1;n++){ if(el()>tl){printf("time limit before n=%d\n",n);break;} St S; long pairs=0,wc=0,cut=0; auto ws=words(n);
    #pragma omp parallel for schedule(dynamic,4) reduction(+:pairs,wc,cut)
    for(size_t i=0;i<ws.size();i++){ const string&w=ws[i]; string rv(w.rbegin(),w.rend()); if(rv<w)continue; wc++; pairs+=n; Ctx C,D;C.set(w);D.set(rv);Tree T(w); vector<int> vs; for(int v=0;v<n;v++){int s=T.step[v];bool lf=T.isleaf[v]; if(hascut(w,C,s,lf)||hascut(rv,D,T.L-1-s,lf))cut++;else vs.push_back(v);}
      if(vs.empty())continue; Tab W(w); St q;Rng r{(u64)i*7919+n+88172645463325252ull}; vector<Dem>u,open; {auto it=CERT.find(w); if(it!=CERT.end())for(auto&p:it->second)W.put(p);} for(int v:vs){joins(W,v);unmet(W,v,u,q.al);} q.um=u.size(); search(W,u,r,mv,9,q,open);
      if(!open.empty())
      #pragma omp critical
      for(auto&d:open)printf("OPEN %s v%d t%d %d %d\n",w.c_str(),d.v,d.t,d.a,d.b);
      #pragma omp critical
      {S.al+=q.al;S.um+=q.um;S.sf+=q.sf;S.op+=q.op;S.chk+=q.chk;} }
    printf("n=%d words %ld pairs %ld with a cut %ld; rest: allowed %ld unmet by joins %ld searched %ld found+checked %ld open %ld  [%.0fs]\n",n,wc,pairs,cut,S.al,S.um,S.sf,S.chk,S.op,el()); }
}
