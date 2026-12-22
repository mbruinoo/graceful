// beam.cpp: finder for PD.  ./beam SEC [SEED] < TREES (nested brackets, v outermost).  THREADS=4  MAXW=beam cap  VERB=1
// Draws brackets longest first and keeps many partial lines at once.  Some restarts only draw brackets that touch what is already there (growth lines),
// the others may also start loose pieces, which must join up later: a bracket between two placed nodes is reserved for its length (rsv).
// For every placed leaf y it keeps what decides whether y can still come off:
//   core  = slots that every bracket so far passes over.  y can only be served if it goes into the core (or becomes the later partner of a leaf that did);
//   alone = no later bracket has passed over y;   cand = slots where a partner z would complete a true pair;  done = partners in place.
// A partial line in which some leaf class can no longer be served is dropped.  Finds or stops; it never proves NO (exact.py does that).
#include <bits/stdc++.h>
#include <thread>
#include <mutex>
#include <atomic>
using namespace std; typedef unsigned __int128 B; typedef unsigned long long u64;
static inline int pc(B x){return __builtin_popcountll((u64)x)+__builtin_popcountll((u64)(x>>64));}
static inline int ctz(B x){return (u64)x?__builtin_ctzll((u64)x):64+__builtin_ctzll((u64)(x>>64));}
static inline B bit(int i){return (B)1<<i;}
static inline B below(int i){return i>=128?~(B)0:bit(i)-1;}
static inline u64 mix(u64 x){x^=x>>31;x*=0x9E3779B97F4A7C15ull;x^=x>>29;x*=0xBF58476D1CE4E5B9ull;x^=x>>32;return x;}
struct Tree{int m;string s;vector<int> par;vector<vector<int>> K;vector<vector<int>> N;vector<int> orb,lc;int nc;vector<int> ccount,ht,dep;float hs;int even;
  Tree(string t):s(t){vector<int> st;for(char c:t){if(c=='('){par.push_back(st.empty()?-1:st.back());st.push_back(par.size()-1);}else st.pop_back();}
    m=par.size();K.resize(m);for(int i=1;i<m;i++)K[par[i]].push_back(i);N=K;for(int i=1;i<m;i++)N[i].push_back(par[i]);
    vector<string> C(m);for(int i=m-1;i>=0;i--){vector<string> q;for(int j:K[i])q.push_back(C[j]);sort(q.rbegin(),q.rend());C[i]="(";for(auto&x:q)C[i]+=x;C[i]+=")";}
    ht.assign(m,0);hs=1;for(int i=m-1;i>0;i--){ht[par[i]]=max(ht[par[i]],ht[i]+1);hs+=ht[i];}even=0;{vector<int> dp(m,0);for(int i=0;i<m;i++){if(i)dp[i]=dp[par[i]]^1;even+=!dp[i];}dep=dp;}
    orb.assign(m,0);lc.assign(m,-1);map<pair<int,string>,int> id;map<int,int> cl;nc=0;
    for(int i=0;i<m;i++){pair<int,string> k(i?orb[par[i]]:-1,C[i]);auto it=id.emplace(k,(int)id.size()).first;orb[i]=it->second;
      if(i&&K[i].empty()){auto r=cl.emplace(orb[i],nc);if(r.second){nc++;ccount.push_back(0);}lc[i]=r.first->second;ccount[lc[i]]++;}}
  }};
struct Lf{uint8_t p,c,alone;B cand,done,wait;};   // wait: partner slots just passed over together with y; the next shorter bracket must then miss both (block 02)
struct State{State(){}State(const State&s){memcpy((void*)this,&s,offsetof(State,L)+s.nl*sizeof(Lf));}State&operator=(const State&s){memcpy((void*)this,&s,offsetof(State,L)+s.nl*sizeof(Lf));return *this;}uint8_t pos[128],at[128],unp[64];u64 ph[128];B F,O,rsv;float ha;int pd,re,de,dd;int lo,hi,nl;u64 h;Lf L[64];};   // F free slots, O slots with a child still to place
static int ST=getenv("ST")?atoi(getenv("ST")):2000;static double DR=getenv("DR")?atof(getenv("DR")):.7;static int WID=getenv("WID")?atoi(getenv("WID")):4;
static thread_local long KC[200][8];static bool PR=getenv("PROF");
#define KK(i) (KC[d][i]++)
struct Mv{float sc;int par;uint8_t a,b,x,y;};
struct W{float run,debt,look[6],noise,lcore,need,loose,slack,cnd,opn,hgt,leaf,bal,hol,sum;int pf,cap;};
struct Run{const Tree&T;mt19937_64 R;vector<State> A,Bv;vector<int> nk;vector<Mv> M;Run(const Tree&t,u64 seed):T(t),R(seed){}
  // draw the bracket of length d with node x on slot a and node y on slot b; either may be placed already
  bool step(State&s,int d,int a,int b,int x,int y,bool commit,const W&w,Mv*mv){
    int l=min(a,b),h=max(a,b);B I=below(h)&~below(l+1);bool nx=s.pos[x]==255,ny=s.pos[y]==255;
    B F=s.F&~bit(a)&~bit(b);int lf=-1,ls=0;if(nx&&T.lc[x]>=0)lf=x,ls=a;if(ny&&T.lc[y]>=0)lf=y,ls=b;bool leaf=lf>=0;B bb=leaf?bit(ls):0;
    // a new node may meet neighbours that are already placed: their brackets are reserved for a later length
    B rsv=s.rsv&~bit(d);int nr=0;
    for(int k=0;k<2;k++){int u=k?y:x,o=k?x:y,p=k?b:a;if(!(k?ny:nx))continue;for(int q:T.N[u])if(q!=o&&s.pos[q]!=255){int e=abs((int)s.pos[q]-p);if(e>=d||(rsv>>e&1)){KK(0);return false;}rsv|=bit(e);nr++;}}
    if(rsv>>d){KK(0);return false;}
    Lf tmp[64];int nl=0;u64 sat=0,pot=0;B zs=0,cu=0;bool incore=leaf&&ls>s.lo&&ls<s.hi;
    for(int i=0;i<s.nl;i++){Lf y=s.L[i];bool x=(I>>y.p)&1;bool in=leaf&&(y.cand&bb)&&!(incore&&x&&y.alone);
      if(x){y.alone=0;y.done=0;y.wait=y.cand&I;y.cand&=~I;}else{y.cand=(y.cand&I)|(y.wait&~I);y.wait=0;y.done&=~I;}
      y.cand&=F;y.wait&=F;if(in&&!y.alone)y.done|=bb;
      if(!y.alone&&!y.done&&!y.cand&&!y.wait)continue;
      if(y.alone||y.done)sat|=1ull<<y.c;else pot|=1ull<<y.c;zs|=y.done;cu|=y.cand|y.wait;tmp[nl++]=y;}
    int lo=max(s.lo,l),hi=min(s.hi,h);
    if(leaf&&incore&&nl<64){Lf y;y.p=ls;y.c=T.lc[lf];y.alone=1;y.done=0;y.wait=0;
      y.cand=below(min(s.hi,T.m))&~below(s.lo+1)&F;sat|=1ull<<y.c;cu|=y.cand;tmp[nl++]=y;}
    for(B z=zs;z;z&=z-1){int q=ctz(z);sat|=1ull<<T.lc[leaf&&q==ls?lf:s.at[q]];}
    u64 all=T.nc==64?~0ull:(1ull<<T.nc)-1;u64 need=all&~sat;u64 open=need&~pot;int nopen=0,ul=0;
    for(int i=0;i<T.nc;i++){int u=s.unp[i]-(leaf&&T.lc[lf]==i);ul+=u;if(open>>i&1){if(!u){KK(1);return false;}nopen++;}}
    if((need&pot)&&!ul){KK(2);return false;}
    B core=(hi-lo>1)?F&below(min(hi,128))&~below(lo+1):0;
    if(nopen>pc(core|cu)){KK(3);return false;}
    int xp=s.pd,re=s.re,de=s.de,dd=s.dd;
    for(int k=0;k<2;k++){int u=k?y:x,p=k?b:a,g=T.dep[u]?1:-1;xp-=g*p;if(k?ny:nx){int D=T.N[u].size();xp+=g*p*D;if(g>0)dd-=D;else de-=D,re--;}}
    if(!commit){B good=core|cu;                    // every waiting node must still reach enough free slots, and a leaf that alone can serve its class a slot where it can be served
      auto win=[&](int p){return below(min(127,p+d))&~below(max(0,p-d+1));};
      for(int k=0;k<2;k++){int u=k?y:x,p=k?b:a,c=0;for(int q:T.N[u])if(q!=x&&q!=y&&s.pos[q]==255){c++;if(T.lc[q]>=0&&T.ccount[T.lc[q]]==1&&!(win(p)&F&good)){KK(4);return false;}}if(c&&pc(win(p)&F)<c){KK(5);return false;}}
      for(B O=s.O&~bit(a)&~bit(b);O;O&=O-1){int p=ctz(O),u=s.at[p],c=0;B f=win(p)&F;for(int q:T.N[u])if(q!=x&&q!=y&&s.pos[q]==255){c++;if(T.lc[q]>=0&&T.ccount[T.lc[q]]==1&&!(f&good)){KK(4);return false;}}if(c&&pc(f)<c){KK(5);return false;}}}
    if(commit){s.pd=xp;s.re=re;s.de=de;s.dd=dd;s.ha+=(nx?T.ht[x]:0)+(ny?T.ht[y]:0);s.pos[x]=a;s.at[a]=x;s.pos[y]=b;s.at[b]=y;s.F=F;s.rsv=rsv;if(leaf)s.unp[T.lc[lf]]--;s.lo=lo;s.hi=hi;s.nl=nl;memcpy(s.L,tmp,nl*sizeof(Lf));
      for(int k=0;k<2;k++){int u=k?y:x;for(int q:T.N[u])if(s.pos[q]!=255)upd(s,q);upd(s,u);}
      return true;}
    // open slots after the move
    B O=s.O;s.pos[x]=a;s.pos[y]=b;auto op=[&](int u){for(int q:T.N[u])if(s.pos[q]==255)return true;return false;};
    if(op(x))O|=bit(a);else O&=~bit(a);if(op(y))O|=bit(b);else O&=~bit(b);
    if(nr)for(int k=0;k<2;k++){if(!(k?ny:nx))continue;int u=k?y:x;for(int q:T.N[u])if(q!=x&&q!=y&&s.pos[q]!=255&&!op(q))O&=~bit(s.pos[q]);}
    if(nx)s.pos[x]=255;if(ny)s.pos[y]=255;
    float sc=0;sc+=w.slack*log2f(1+pc(core|cu)-nopen);{float q=0;for(int i=0;i<nl;i++)if(!tmp[i].alone&&!tmp[i].done)q+=log2f(pc(tmp[i].cand|tmp[i].wait));sc+=w.cnd*q;}
    sc-=w.opn*log2f(1+pc(O));float ha=s.ha+(nx?T.ht[x]:0)+(ny?T.ht[y]:0);sc+=w.hgt*ha*4/T.hs;sc-=w.leaf*(leaf?1:0);
    if(hi-lo>1)sc-=w.bal*fabsf((lo+hi)*.5f-(T.even-.5f))*10/T.m;sc-=w.hol*log2f(1+pc(F&~core));if(w.sum>0){int k=0,sl=0,sr=0,cr=0;for(B f=F;f;f&=f-1){int p=ctz(f);if(k<re)sl+=p,k++;else sr+=p,cr++;}
      float est=xp;if(k)est-=(float)de*sl/k;if(cr)est+=(float)dd*sr/cr;sc-=w.sum*log2f(1+fabsf(est-d*(d-1)*.5f));}for(int j=1;j<=6&&d-j>=1;j++){int e=d-j;int n=pc(O&(F>>e))+pc(O&(F<<e))+(int)((rsv>>e)&1);if(!n&&j==1&&!w.pf){KK(6);return false;}sc+=w.look[j-1]*log2f(n+.3f);}
    B r=F&~(F<<1);sc-=w.run*pc(r);sc-=w.debt*__builtin_popcountll(need&pot);sc-=w.need*nopen;sc+=w.lcore*log2f(1+pc(core));if(nx&&ny)sc-=w.loose;
    uniform_real_distribution<float> U(0,1);sc+=w.noise*U(R);mv->sc=sc;return true;}
  u64 full(const State&s){u64 h=s.h+mix((u64)s.rsv)*5+mix((u64)(s.rsv>>64))*9;for(int i=0;i<s.nl;i++){const Lf&y=s.L[i];h+=mix((u64)y.p*131+y.c*7919+y.alone+mix((u64)y.cand)*3+mix((u64)(y.cand>>64))*5+mix((u64)y.wait+(u64)(y.wait>>64)*3)*13+mix((u64)y.done)*7+mix((u64)(y.done>>64))*11)*31;}return h;}
  void upd(State&s,int u){int p=s.pos[u];u64 z=ph(u,s);s.h+=z-s.ph[p];s.ph[p]=z;if(z)s.O|=bit(p);else s.O&=~bit(p);}
  u64 ph(int u,const State&s){u64 p=0;bool any=false;for(int k:T.N[u])if(s.pos[k]==255)p+=mix(T.orb[k]+77),any=true;return any?mix(mix(s.pos[u]+1000)+p+mix(T.orb[u]+5555)*0):0;}
  int reach=0,last=0;
  struct El{int d;W w;vector<uint8_t> pos;};vector<El> pool;   // best dead ends so far: no move for length d
  bool go(int width,W w,vector<int>&out,atomic<bool>&stop,const El*from=0,int d0=0){
    int m=T.m;A.resize(1);State&s=A[0];memset(s.pos,255,128);memset(s.at,255,128);s.pos[0]=0;s.at[0]=0;s.F=below(m)&~(B)1;s.O=1;s.lo=-1;s.hi=m;s.nl=0;
    for(int i=0;i<T.nc;i++)s.unp[i]=T.ccount[i];s.h=0;memset(s.ph,0,sizeof s.ph);s.rsv=0;s.ha=0;s.pd=0;s.re=T.even-1;s.de=s.dd=0;for(int i=1;i<m;i++)(T.dep[i]?s.dd:s.de)+=T.N[i].size();upd(s,0);
    int d1=m-1;if(from){       // replay the brackets longer than d0 of an old dead end, go on from there
      vector<int> by(m,0);for(int x=1;x<m;x++)if(from->pos[x]!=255&&from->pos[T.par[x]]!=255)by[abs((int)from->pos[x]-from->pos[T.par[x]])]=x;
      for(int d=m-1;d>d0;d--){int x=by[d],p=T.par[x];if(!x||!step(A[0],d,from->pos[p],from->pos[x],p,x,true,w,0))return false;}d1=d0;}
    for(int d=d1;d>=1;d--){if(PR)memset(KC[d],0,sizeof KC[d]);if(stop)return false;M.clear();
      for(int i=0;i<(int)A.size();i++){State&s=A[i];
        auto add=[&](int a,int b,int x,int y){Mv v;v.par=i;v.a=a;v.b=b;v.x=x;v.y=y;if(step(s,d,a,b,x,y,false,w,&v))M.push_back(v);};
        if(s.rsv>>d&1){for(int x=1;x<m;x++){int p=T.par[x];if(s.pos[x]!=255&&s.pos[p]!=255&&abs((int)s.pos[x]-s.pos[p])==d)add(s.pos[p],s.pos[x],p,x);}continue;}
        for(int sg=0;sg<2;sg++){B c=sg?s.O&(s.F<<d):s.O&(s.F>>d);for(;c;c&=c-1){int a=ctz(c),b=sg?a-d:a+d;int seen[128],ns=0;
          for(int k:T.N[s.at[a]])if(s.pos[k]==255){bool du=false;for(int j=0;j<ns;j++)du|=seen[j]==T.orb[k];if(du)continue;seen[ns++]=T.orb[k];add(a,b,s.at[a],k);}}}
        if(w.pf){B c=s.F&(s.F>>d);int n=pc(c);if(n){int el[128],ne=0;for(int x=1;x<m;x++)if(s.pos[x]==255&&s.pos[T.par[x]]==255)el[ne++]=x;
          if(ne){int tot=n*ne*2;for(int q=0;q<min(tot,w.pf);q++){int z=tot<=w.pf?q:(int)(R()%tot);int x=el[z/2%ne];int sl=z/2/ne;B cc=c;while(sl--)cc&=cc-1;int a=ctz(cc),b=a+d;if(z&1)swap(a,b);add(a,b,T.par[x],x);}}}}}
      if(PR&&(d<14||d%10==0))fprintf(stderr,"P %d %zu\n",d,M.size());if(M.empty()){last=d;{int c=min<int>(4,A.size());for(int q=0;q<c;q++){El e;e.d=d;e.w=w;State&z=A[q?R()%A.size():0];e.pos.assign(z.pos,z.pos+m);pool.push_back(e);}
        stable_sort(pool.begin(),pool.end(),[](const El&x,const El&y){return x.d<y.d;});}reach=max(reach,m-1-d);if(PR){fprintf(stderr,"D %d",d);for(int e=d;e<min(m,d+3);e++){fprintf(stderr," |");for(int i=0;i<7;i++)fprintf(stderr," %ld",KC[e][i]);}fprintf(stderr,"\n");}return false;}
      sort(M.begin(),M.end(),[](const Mv&x,const Mv&y){return x.sc>y.sc;});
      unordered_set<u64> H;Bv.clear();nk.assign(A.size(),0);for(auto&v:M){if(nk[v.par]>=w.cap)continue;Bv.push_back(A[v.par]);step(Bv.back(),d,v.a,v.b,v.x,v.y,true,w,0);if(!H.insert(full(Bv.back())).second){Bv.pop_back();continue;}nk[v.par]++;if((int)Bv.size()>=(d<16?width*WID:width))break;}
      swap(A,Bv);}
    out.assign(A[0].pos,A[0].pos+m);return true;}
};
int main(int c,char**v){double sec=atof(v[1]);u64 seed=c>2?atoll(v[2]):1;int th=getenv("THREADS")?atoi(getenv("THREADS")):4;int mw=getenv("MAXW")?atoi(getenv("MAXW")):3200;bool verb=getenv("VERB");
  vector<string> S;string l;while(getline(cin,l)){istringstream i(l);string a;if(i>>a&&a[0]=='(')S.push_back(a);}
  atomic<int> nx(0);mutex mu;vector<thread> P;
  for(int t=0;t<th;t++)P.emplace_back([&,t]{for(int i;(i=nx++)<(int)S.size();){Tree T(S[i]);if(T.m>127||T.nc>64){lock_guard<mutex> g(mu);printf("%s SKIP\n",S[i].c_str());continue;}
      auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
      Run r(T,seed*1000003+i);atomic<bool> stop(false);vector<int> o;bool ok=false;int k=0,stall=0,best=999;W w;int width=50;
      while(el()<sec){auto u=[&](float a,float b){return uniform_real_distribution<float>(a,b)(r.R);};
        w.run=u(.3,3);w.debt=u(-1,9);w.need=u(2,14);w.lcore=u(-2,6);w.noise=u(1,9);w.slack=u(-2,8);w.cnd=u(-1,3);w.opn=u(-2,5);w.hgt=u(-3,5);w.leaf=u(-2,2);w.bal=u(-1,5);w.hol=u(-2,5);w.sum=u(3,14);w.loose=u(0,4);{int cs[]={2,3,5,8,99};w.cap=cs[(int)u(0,4.99)];}w.pf=k%2?0:8;for(int j=0;j<6;j++)w.look[j]=u(0,1.5);
        k++;width=2<<(int)u(0,4.99);
        if(getenv("FIXW"))width=atoi(getenv("FIXW"));static double PF=getenv("POOL")?atof(getenv("POOL")):.97;static int PS=getenv("PSZ")?atoi(getenv("PSZ")):300;
        if(r.pool.empty()||r.pool[0].d<best){best=r.pool.empty()?999:r.pool[0].d;stall=0;}else if(++stall>ST){r.pool.clear();stall=0;best=999;}
        bool g;if(r.pool.size()>8&&u(0,1)<PF){auto e=r.pool[(int)(u(0,1)*u(0,1)*min<int>(PS,r.pool.size()))];int d0=min(T.m-2,e.d+3+(int)(u(0,1)*T.m*DR));static double INH=getenv("INH")?atof(getenv("INH")):0;if(u(0,1)<INH){W q=e.w;float*a=(float*)&q,*b=(float*)&w;int nf=sizeof(W)/4-2;for(int i=0;i<nf;i++)if(u(0,1)<.2)a[i]=b[i];if(u(0,1)<.2)q.pf=w.pf;if(u(0,1)<.2)q.cap=w.cap;w=q;}
          g=r.go(width,w,o,stop,&e,d0);}
        else g=r.go(width,w,o,stop);
        if((int)r.pool.size()>PS){shuffle(r.pool.begin(),r.pool.end(),r.R);stable_sort(r.pool.begin(),r.pool.end(),[](auto&x,auto&y){return x.d<y.d;});r.pool.resize(PS);}if(getenv("LOG")){lock_guard<mutex> gg(mu);fprintf(stderr,"T %d %d %d %d %.3f %.3f %.3f %.3f %.3f %d %.3f %.3f %.3f %.3f %.3f %.3f %.3f %.3f %.3f %.3f %.3f %.3f %.3f %.3f %.3f %d\n",i,T.m,T.nc,g?0:r.last,w.run,w.debt,w.need,w.lcore,w.noise,w.pf,w.loose,w.look[0],w.look[1],w.look[2],w.look[3],w.look[4],w.look[5],w.slack,w.cnd,w.opn,w.hgt,w.leaf,w.bal,w.hol,w.sum,w.cap);if(k<atoi(getenv("LOG")))continue;break;}if(g){ok=true;break;}}
      lock_guard<mutex> g(mu);printf("%s %.2fs ",S[i].c_str(),el());if(ok){printf("FOUND");for(int x:o)printf(" %d",x);}else printf("OPEN reach %d of %d tries %d",r.reach,T.m-1,k);
      if(verb)fprintf(stderr,"n %d classes %d %s %.2fs tries %d width %d  run %.2f debt %.2f need %.2f lcore %.2f noise %.2f pf %d loose %.2f look %.2f %.2f %.2f %.2f %.2f %.2f\n",T.m,T.nc,ok?"FOUND":"OPEN",el(),k,width,w.run,w.debt,w.need,w.lcore,w.noise,w.pf,w.loose,w.look[0],w.look[1],w.look[2],w.look[3],w.look[4],w.look[5]);
      puts("");fflush(stdout);}});
  for(auto&t:P)t.join();}
