// Copy of referee A's endA.cpp with ONE change: with CC=c the least sizes are p,q >= c and a(F) >= c+1-da-a(R), b(F) >= c+1-db-b(R) (what c places from every extreme gives).
// End check of MIDDLE.md section 6, referee A's program (written from the text, before opening nearend.cpp).
// word = F W R.  a(W)=p+da, b(W)=q+db, da,db in {1,2}.  All sizes are LINEAR FORMS in fa,fb (front), p,q (window), ra,rb (rest, only in mode "all R >= RMIN at once").
// A place is accepted only if its bounds hold for every value: p,q >= BIG and fa,fb >= BIGF with no upper limit; no numeric stand-ins for large sizes.
#include "../../../tools/meet/referee/work_lobster_middle_A/small.h"
#include <atomic>
#include <thread>
static int CC=0; static thread_local int BF[2]={0,0}; static int BIG=700,BIGF=700,CORE=12,RSYM=0,raLo,raHi,rbLo,rbHi,MAXL=40; static const int INF=1<<28;
struct F{int k[6];int c;};
inline F K(int c){F f;memset(&f,0,sizeof f);f.c=c;return f;} inline F X(int i){F f=K(0);f.k[i]=1;return f;}
inline F operator+(F a,const F&b){for(int i=0;i<6;i++)a.k[i]+=b.k[i];a.c+=b.c;return a;}
inline F operator-(F a,const F&b){for(int i=0;i<6;i++)a.k[i]-=b.k[i];a.c-=b.c;return a;}
inline F operator+(F a,int c){a.c+=c;return a;} inline F operator-(F a,int c){a.c-=c;return a;}
inline bool num(const F&a){return !(a.k[0]|a.k[1]|a.k[2]|a.k[3]|a.k[4]|a.k[5]);}
inline int lb(const F&a){int v=a.c;for(int i=0;i<4;i++){if(a.k[i]<0)return -INF;v+=a.k[i]*(i<2?(CC?BF[i]:BIGF):BIG);}
  v+=a.k[4]>0?a.k[4]*raLo:a.k[4]*raHi;v+=a.k[5]>0?a.k[5]*rbLo:a.k[5]*rbHi;if(RSYM&&a.k[4]>0&&a.k[5]>0)v+=min(a.k[4],a.k[5])*max(0,RSYM-raLo-rbLo);return v;}
inline bool same(const F&a,const F&b){return num(a-b)&&a.c==b.c;}
struct B{F pre[2];int prev,next,ch,pos;}; // boundary: nodes before it, side of spine node before/after, chunk and position in it
struct Seg{F z[2],n;int s0,s1;bool full;string w;int unread;/*-1 full, 0 big stretch, 1 only R unread*/};
// words of 19..29 nodes with an excluded pair of T (for pieces with unread letters of R)
struct XW{string w;int z[2];vector<pair<int,int>>ex;};static vector<XW> xw[30];
static void buildx(){vector<vector<string>>W(30);W[0]={""};for(int n=1;n<=24;n++)for(int l=0;l<3;l++)if(n-l-1>=0)for(auto&w:W[n-l-1]){string t=w+char('0'+l);if(legalTail(t))W[n].push_back(t);}
  set<string>c;for(int n=19;n<=24;n++)c.insert(W[n].begin(),W[n].end());
  for(int a=0;a<27;a++)for(int e=0;e<27;e++)for(int ty=0;ty<3;ty++)for(int L=1;L<=12;L++){string w={char('0'+a/9),char('0'+a/3%3),char('0'+a%3)};for(int i=0;i<L;i++)w+=ty==0?'1':(i+ty)%2?'2':'0';w+={char('0'+e/9),char('0'+e/3%3),char('0'+e%3)};int n=cntn(w);if(n>=25&&n<=29&&legal(w))c.insert(w);}
  for(auto&w:c){if(!mayexcl(w))continue;XW x;x.w=w;sides(w,0,x.z);int e=(w.size()+1)%2;for(int P=0;P<x.z[0];P++)for(int Q=0;Q<x.z[e];Q++)if(Tpair(P,Q,x.z[0],x.z[e],e==0)&&excluded(w,0,P,Q))x.ex.push_back({P,Q});if(x.ex.size())xw[cntn(w)].push_back(x);}}
static Memo memo; static mutex cmu; static unordered_map<string,shared_ptr<vector<CoreSol>>> cores;
static shared_ptr<vector<CoreSol>> core(const string&u,const string&v){string k=u+"|"+v;{lock_guard<mutex>l(cmu);auto i=cores.find(k);if(i!=cores.end())return i->second;}
  Core c;auto r=make_shared<vector<CoreSol>>(c.run(u,v));lock_guard<mutex>l(cmu);cores[k]=r;return r;}
// is the pair (P,Q) (first on P, last on Q) allowed for the piece?
static bool okpair(const Seg&g,const F&P,const F&Q,const string&hintL,const string&hintR){
  const F&zp=g.z[g.s0],&zq=g.z[g.s1];if(lb(P)<0||lb(Q)<0||lb(zp-P-1)<0||lb(zq-Q-1)<0)return false;bool sm=g.s0==g.s1;
  if(sm&&same(P,Q)&&!(g.full&&g.w.size()==1))return false;
  auto t=[&](const F&a,const F&b){bool na=num(a)&&a.c<=4,nb=num(b)&&b.c<=4;if(!na&&!nb)return false;
    if(sm&&!(num(a-b)?(a-b).c!=0:(lb(a-b)>0||lb(b-a)>0)))return false;
    if(na&&a.c==0)return lb(b)>=5;if(nb&&b.c==0)return lb(a)>=5;
    if(na&&!nb)return lb(b)>=1;if(nb&&!na)return lb(a)>=1;return true;};
  bool T=t(P,Q)||t(zp-P-1,zq-Q-1);
  if(g.full){int n=g.n.c;if(n>=19)return T&&!(n<=29&&excluded(g.w,g.s0,P.c,Q.c));return memo.met(g.w,P.c,Q.c);}
  if(!T)return false; {int n=lb(g.n);return n>=20;} int n=lb(g.n); if(n>=30)return true; if(n<19)return false;
  if(!num(g.n)||!num(P)||!num(Q))return false;
  for(auto&x:xw[n]){if((int)((x.w.size()+1)%2)!=(g.s0^g.s1)||x.z[g.s0?1:0]!=g.z[0].c)continue; if(x.w.size()<hintL.size()+hintR.size()||x.w.compare(0,hintL.size(),hintL)||x.w.compare(x.w.size()-hintR.size(),hintR.size(),hintR))continue;
    for(auto&e:x.ex)if(e.first==P.c&&e.second==Q.c)return false;}
  return true;}
struct St{string S,Fe,W,E,Rs,Re;int da,db,sI,sJ;int r[2];}; // S from start; Fe before I; W from I; E up to J1; Rs, Re = read letters of R
struct Lay{vector<int>cut,lay,bor;int core=0;int miss=-1;};
struct Type{vector<int>lay,bor;};static vector<Type> types,ctypes; // layer of each piece, border of each link
static atomic<long> used[4096],cused[4096];
struct Ctx{St st;vector<B>b;vector<string>ch;int rem[2];bool Rfull;vector<vector<Seg>>sg;vector<vector<pair<string,string>>>hint;F Lp,Lq;int nb;};
// is there a legal run of letters with exactly (a,b) nodes between the read letters L and R?
static bool fillable(string L,int x,int a,int b,const string&R,int sr){if(L.size()>5)L=L.substr(L.size()-5);string r=R.substr(0,5);
  if(!a&&!b)return x==sr&&legal(L+r); static thread_local unordered_map<string,char>m;string k=L+","+r+","+char('0'+x*2+sr)+to_string(a)+","+to_string(b);auto i=m.find(k);if(i!=m.end())return i->second;
  bool ok=false;for(int l=0;l<3&&!ok;l++){int A=a-(x==0?own(l):oth(l)),B_=b-(x==1?own(l):oth(l));if(A<0||B_<0)continue;string t=L+char('0'+l);if(legalTail(t))ok=fillable(t,x^1,A,B_,r,sr);}return m[k]=ok;}
static int PP0,QQ0;
static bool build(Ctx&c,const St&s){c.st=s;c.b.clear();c.ch.clear();if(!legal(s.S)||!legal(s.Re))return false;c.Rfull=false;int z[2];int sr=startside(s.Re,1);c.ch={s.S,"","",s.Re};
  for(size_t i=0;i<=s.S.size();i++){sides(s.S.substr(0,i),0,z);c.b.push_back({{K(z[0]),K(z[1])},(int)(i&1)^1,(int)(i&1),0,(int)i});}
  for(size_t i=0;i<=s.Re.size();i++){int nx=(sr+i)&1;sides(s.Re.substr(i),nx,z);B q;q.pre[0]=X(0)-z[0];q.pre[1]=X(1)-z[1];q.next=nx;q.prev=nx^1;q.ch=3;q.pos=i;c.b.push_back(q);}
  c.nb=c.b.size();c.sg.assign(c.nb,vector<Seg>(c.nb));c.hint.assign(c.nb,vector<pair<string,string>>(c.nb));
  for(int i=0;i<c.nb;i++)for(int j=i+1;j<c.nb;j++){Seg&g=c.sg[i][j];auto&x=c.b[i],&y=c.b[j];g.z[0]=y.pre[0]-x.pre[0];g.z[1]=y.pre[1]-x.pre[1];g.n=g.z[0]+g.z[1];g.s0=x.next;g.s1=y.prev;g.full=x.ch==y.ch;g.unread=g.full?-1:0;if(g.full)g.w=c.ch[x.ch].substr(x.pos,y.pos-x.pos);}
  c.Lp=K(PP0);c.Lq=K(QQ0);return true;}
static bool okp(const Ctx&c,int i,int j,const F&P,const F&Q){return okpair(c.sg[i][j],P,Q,c.hint[i][j].first,c.hint[i][j].second);}
struct Hit{vector<int>cut;int type;bool core;vector<F>P,Q;CoreSol cs;};
// plain stack of k pieces
static bool plain(const Ctx&c,const vector<int>&cut,const Type&t,Hit*h){int k=t.lay.size();const Seg*g[6];for(int i=0;i<k;i++)g[i]=&c.sg[cut[i]][cut[i+1]];
  auto below=[&](int i,int s){F f=K(0);for(int j=0;j<k;j++)if(t.lay[j]<t.lay[i])f=f+g[j]->z[s];return f;};
  F P=c.Lp-below(0,0);if(lb(P)<0||lb(g[0]->z[0]-P-1)<0)return false;F Qe=c.Lq-below(k-1,1);if(lb(Qe)<0||lb(g[k-1]->z[1]-Qe-1)<0)return false;
  F con[6];for(int i=0;i+1<k;i++){F T=K(-1);for(int j=0;j<k;j++)if(t.lay[j]<=t.bor[i])T=T+g[j]->n;con[i]=T-below(i,g[i]->s1)-below(i+1,g[i+1]->s0);}
  vector<F>PP(k),QQ(k);
  function<bool(int,F)>go=[&](int i,F P)->bool{PP[i]=P;if(i==k-1){QQ[i]=Qe;return okp(c,cut[i],cut[i+1],P,Qe);}
    auto tr=[&](const F&Q){if(!okp(c,cut[i],cut[i+1],P,Q))return false;F N=con[i]-Q;if(lb(N)<0||lb(g[i+1]->z[g[i+1]->s0]-N-1)<0)return false;QQ[i]=Q;return go(i+1,N);};
    const F&zq=g[i]->z[g[i]->s1],&zn=g[i+1]->z[g[i+1]->s0];int m=5;if(g[i]->full&&g[i]->n.c<19)m=max(m,zq.c-1);int m2=5;if(g[i+1]->full&&g[i+1]->n.c<19)m2=max(m2,zn.c-1);
    for(int x=0;x<=m;x++)if(tr(K(x))||tr(zq-1-x))return true;
    for(int x=0;x<=m2;x++)if(tr(con[i]-x)||tr(con[i]-(zn-1-x)))return true;return false;};
  if(!go(0,P))return false;if(h){h->P=PP;h->Q=QQ;}return true;}
// first and last piece share one layer (core); lay: layer of core, piece 2, piece 3 ..; bor[i] = border index 1..k-1, or 0 = the sum missing inside the core. k pieces, k-1 layers, k-2 borders
static bool cstack(const Ctx&c,const vector<int>&cut,const Type&t,Hit*h){int k=cut.size()-1;const Seg*g[6];for(int i=0;i<k;i++)g[i]=&c.sg[cut[i]][cut[i+1]];
  if(!g[0]->full||!g[k-1]->full||g[0]->n.c+g[k-1]->n.c>CORE)return false;int L=k-1;vector<F>z0(L),z1(L);z0[0]=g[0]->z[0]+g[k-1]->z[0];z1[0]=g[0]->z[1]+g[k-1]->z[1];for(int i=1;i<L;i++)z0[i]=g[i]->z[0],z1[i]=g[i]->z[1];
  auto below=[&](int i,int s){F f=K(0);for(int j=0;j<L;j++)if(t.lay[j]<t.lay[i])f=f+(s?z1[j]:z0[j]);return f;};
  F P=c.Lp-below(0,0),Q=c.Lq-below(0,1);if(!num(P)||!num(Q)||P.c<0||Q.c<0||P.c>=z0[0].c||Q.c>=z1[0].c)return false;
  auto sol=core(g[0]->w,g[k-1]->w);F bn=below(0,0)+below(0,1);
  auto lay=[&](int i){return i==0||i==k-1?0:i;};
  for(auto&s:*sol){if(s.pu!=P.c||s.qv!=Q.c)continue;vector<F>T(k-1);for(int i=0;i+1<k;i++){F x;if(t.bor[i]==0)x=bn+s.miss;else{x=K(-1);for(int j=0;j<L;j++)if(t.lay[j]<=t.bor[i])x=x+z0[j]+z1[j];}T[i]=x-below(lay(i),g[i]->s1)-below(lay(i+1),g[i+1]->s0);}
    vector<F>PP(k),QQ(k);PP[0]=P;QQ[0]=K(s.eu);PP[k-1]=K(s.fv);QQ[k-1]=Q;F lastQ=T[k-2]-s.fv;
    function<bool(int,F)>go=[&](int i,F P)->bool{PP[i]=P;if(i==k-2){QQ[i]=lastQ;return okp(c,cut[i],cut[i+1],P,lastQ);}
      const F&zq=g[i]->z[g[i]->s1],&zn=g[i+1]->z[g[i+1]->s0];auto tr=[&](const F&Q){if(!okp(c,cut[i],cut[i+1],P,Q))return false;QQ[i]=Q;return go(i+1,T[i]-Q);};
      for(int x=0;x<=5;x++)if(tr(K(x))||tr(zq-1-x)||tr(T[i]-x)||tr(T[i]-(zn-1-x)))return true;return false;};
    if(go(1,T[0]-s.eu)){if(h){h->P=PP;h->Q=QQ;h->cs=s;}return true;}}
  return false;}
static bool onecut(const Ctx&c,const vector<int>&cut,int k,Hit*h){for(int i=0;i<k;i++){const Seg&g=c.sg[cut[i]][cut[i+1]];if(g.unread==1&&lb(g.n)<19)return false;}
    for(size_t t=0;t<types.size();t++)if((int)types[t].lay.size()==k&&plain(c,cut,types[t],h)){used[t]++;if(h){h->cut=cut;h->type=t;h->core=false;}return true;}
    if(CORE)for(size_t t=0;t<ctypes.size();t++)if((int)ctypes[t].lay.size()==k-1&&cstack(c,cut,ctypes[t],h)){cused[t]++;if(h){h->cut=cut;h->type=t;h->core=true;}return true;}
    return false;}
static bool closes(const Ctx&c,Hit*h){int e=c.nb-1;
  // cuts: boundary index increasing; chunk position 0 of the front/tail chunks are legal cuts too (their next side is known even if the letter is not)
  auto one=[&](const vector<int>&cut,int k){return onecut(c,cut,k,h);};
  for(int i=1;i<e;i++)if(one({0,i,e},2))return true;
  for(int i=1;i<e;i++)for(int j=i+1;j<e;j++)if(one({0,i,j,e},3))return true;
  for(int i=1;i<e;i++)for(int j=i+1;j<e;j++)for(int l=j+1;l<e;l++)if(one({0,i,j,l,e},4))return true;
  static int K5=getenv("K5")?atoi(getenv("K5")):1;
  if(K5)for(int i=1;i<e;i++)for(int j=i+1;j<e;j++)for(int l=j+1;l<e;l++)for(int m=l+1;m<e;m++)if(one({0,i,j,l,m,e},5))return true;
  return false;}
static int bestzone(const St&s,const Ctx&c,mt19937&g);
static bool children(const St&s,const Ctx&c,int z,vector<St>&o){o.clear();if(z>=4&&c.Rfull)return false; if(RSYM&&z>=4&&(z==4?s.Rs:s.Re).size()>=6)return false;
  for(char l='0';l<'3';l++){St t=s;switch(z){case 0:t.S+=l;break;case 1:t.Fe=l+t.Fe;break;case 2:t.W+=l;break;case 3:t.E=l+t.E;break;case 4:t.Rs+=l;break;case 5:t.Re=l+t.Re;}Ctx d;if(build(d,t))o.push_back(t);}return true;}
// guide for the reading order only: extend at random, find the layout that needs fewest letters not yet read, vote for the zones it needs
static int bestzone(const St&s,const Ctx&c0,mt19937&g){double vote[6]={0};static int NT=getenv("NT")?atoi(getenv("NT")):0;static int K5=getenv("K5")?atoi(getenv("K5")):1;
  for(int t=0;t<NT;t++){St u=s;Ctx c;if(!build(c,u))continue;bool bad=false;for(int l=0;l<3&&!bad;l++)for(int z=0;z<6&&!bad;z++){for(int rep=0;rep<((z==4&&!RSYM)?3:1)&&!bad;rep++){vector<St>o;if(z==5||(z==4&&c.Rfull))continue;if(!children(u,c,z,o))continue;if(o.empty()){bad=true;break;}u=o[g()%o.size()];build(c,u);}}
    if(bad){continue;}
    size_t n0[6]={s.S.size(),s.Fe.size(),s.W.size(),s.E.size(),s.Rs.size(),s.Re.size()};int fe=u.Fe.size(),en=u.E.size();
    vector<array<int,5>>need(c.nb);for(int i=0;i<c.nb;i++){auto&b=c.b[i];array<int,5>&x=need[i];x.fill(0);auto ex=[&](int z,int v){x[z]=max(0,v-(int)n0[z]);};if(b.ch==0)ex(0,b.pos);else if(b.ch==1){if(b.pos<=fe)ex(1,fe-b.pos);else ex(2,b.pos-fe);}else if(b.ch==2){if(b.pos<=en)ex(3,en-b.pos);else ex(4,b.pos-en-(int)(c.Rfull?0:0));}}
    int e=c.nb-1;int best=99;array<int,5>bn{};auto cost=[&](const vector<int>&cut,array<int,5>&m){m.fill(0);for(size_t i=1;i+1<cut.size();i++)for(int z=0;z<5;z++)m[z]=max(m[z],need[cut[i]][z]);const Seg&l=c.sg[cut[cut.size()-2]][e];if(l.full)m[4]=max(m[4],(int)(u.Rs.size()-n0[4]));int q=0;for(int v:m)q+=v;return q;};
    auto tr=[&](const vector<int>&cut){array<int,5>m;int q=cost(cut,m);if(q>=best)return;if(onecut(c,cut,cut.size()-1,0)){best=q;bn=m;}};
    for(int i=1;i<e;i++){tr({0,i,e});for(int j=i+1;j<e;j++){tr({0,i,j,e});for(int l=j+1;l<e;l++){tr({0,i,j,l,e});if(K5)for(int m=l+1;m<e;m++)tr({0,i,j,l,m,e});}}}
    if(best<99)for(int z=0;z<5;z++)if(bn[z])vote[z]+=1.0/best;}
  int b=-1;for(int z=0;z<5;z++)if(vote[z]>0&&(b<0||vote[z]>vote[b]))b=z;return b;}
static string show(const St&s){return s.S+".."+s.Fe+"["+s.W+".."+s.E+"]"+s.Rs+".."+s.Re+" da"+to_string(s.da)+" db"+to_string(s.db)+" sides "+to_string(s.sI)+to_string(s.sJ)+" R "+(RSYM?string("sym"):to_string(s.r[0])+"+"+to_string(s.r[1]));}
struct Res{long closed=0,open=0,maxl=0;};
static mutex pm;static FILE*cert=0;
static void rec(const St&s,int d,Res&r,bool known){ // known: caller has already found that s does not close
  Ctx c;if(!build(c,s))return;if(!known){Hit h;if(closes(c,&h)){r.closed++;r.maxl=max(r.maxl,(long)d);
      if(cert){lock_guard<mutex>l(pm);fprintf(cert,"%s,%s,%s,%s,%s,%s %d %d %d %d %d %d %d",s.S.c_str(),s.Fe.c_str(),s.W.c_str(),s.E.c_str(),s.Rs.c_str(),s.Re.c_str(),s.da,s.db,s.sI,s.sJ,RSYM?-1:s.r[0],RSYM?-1:s.r[1],(int)h.core);int k=h.cut.size()-1;fprintf(cert," %d",k);for(int i=1;i<k;i++)fprintf(cert," %d:%d",c.b[h.cut[i]].ch,c.b[h.cut[i]].pos);const Type&t=h.core?ctypes[h.type]:types[h.type];for(int x:t.lay)fprintf(cert," %d",x);for(int x:t.bor)fprintf(cert," %d",x);
        for(int i=0;i<k;i++)for(const F&f:{h.P[i],h.Q[i]}){fprintf(cert," %d",f.c);for(int j=0;j<6;j++)fprintf(cert,",%d",f.k[j]);}fprintf(cert,"\n");}
      return;}}
  if(d>=MAXL){r.open++;if(getenv("OPENF")){static mutex om;static FILE*of=fopen(getenv("OPENF"),"w");lock_guard<mutex>l(om);auto q=[](const string&x){return x.empty()?string("-"):x;};fprintf(of,"%s %s %s %s %s %s %d %d %d %d %d %d\n",q(s.S).c_str(),q(s.Fe).c_str(),q(s.W).c_str(),q(s.E).c_str(),q(s.Rs).c_str(),q(s.Re).c_str(),s.da,s.db,s.sI,s.sJ,s.r[0],s.r[1]);fflush(of);}if(r.open<=3){lock_guard<mutex>l(pm);printf("OPEN %s\n",show(s).c_str());fflush(stdout);}return;}
  // read next where most of the three letters close at once
  bool allcl=false;int best=-1;double bs=-1e9;vector<St>bc;vector<char>bk;static double pri[6]={3,1,0,0,5,5};static bool pi=[]{if(getenv("PRI")){istringstream in(getenv("PRI"));for(double&x:pri)in>>x;}return true;}();(void)pi;size_t len[6]={s.S.size(),s.Fe.size(),s.W.size(),s.E.size(),s.Rs.size(),s.Re.size()};
  for(int z=0;z<6;z+=5){vector<St>o;if(!children(s,c,z,o))continue;vector<char>k;int cl=0;for(auto&t:o){Ctx e;build(e,t);bool y=closes(e,0);k.push_back(y);cl+=y;}
    double v=-(double)((int)o.size()-cl)*10-(double)len[z]+pri[z];if(v>bs){bs=v;best=z;bc=o;bk=k;}if(cl==(int)o.size()){allcl=true;break;}}
  if(!allcl&&getenv("NT")){static thread_local mt19937 g(1);int z=bestzone(s,c,g);vector<St>o;if(z>=0&&z!=best&&children(s,c,z,o)){bc=o;bk.clear();for(auto&t:o){Ctx e;build(e,t);bk.push_back(closes(e,0));}best=z;}}
  if(best<0){r.open++;lock_guard<mutex>l(pm);printf("STUCK %s\n",show(s).c_str());return;}
  for(size_t i=0;i<bc.size();i++)if(bk[i]&&!cert){r.closed++;r.maxl=max(r.maxl,(long)d+1);}else rec(bc[i],d+1,r,!bk[i]);}
static void gen(int k,vector<Type>&T,int links,int lo){vector<int>l(k);iota(l.begin(),l.end(),1);do{vector<int>b(links);iota(b.begin(),b.end(),lo);do T.push_back({l,b});while(next_permutation(b.begin(),b.end()));}while(next_permutation(l.begin(),l.end()));}
static void addtypes(){auto perm=[&](int k,vector<Type>&T,int links,int lo,int hi){vector<int>l(k);iota(l.begin(),l.end(),1);do{vector<int>b(links);iota(b.begin(),b.end(),lo);do T.push_back({l,b});while(next_permutation(b.begin(),b.end()));}while(next_permutation(l.begin(),l.end()));(void)hi;};
  const char*f=getenv("TYPES");if(!f)f="types.txt";if(!strcmp(f,"ALL"))f=0;if(f){ifstream in(f);string kind;int k;while(in>>kind>>k){Type t;t.lay.resize(k);for(int&x:t.lay)in>>x;int links=kind=="S"?k-1:k;t.bor.resize(links);for(int&x:t.bor)in>>x;(kind=="S"?types:ctypes).push_back(t);}return;}
  for(int k=2;k<=4;k++)perm(k,types,k-1,1,k-1);if(CORE)perm(3,ctypes,3,0,2);}
int main(int c,char**v){ // strip P QLO QHI MAXL MINA MINB
  PP0=atoi(v[1]);int q0=atoi(v[2]),q1=atoi(v[3]);MAXL=atoi(v[4]);CC=1;BF[0]=atoi(v[5]);BF[1]=atoi(v[6]);addtypes();
  for(QQ0=q0;QQ0<=q1;QQ0++){auto t0=time(0);Res r;St s;s.da=s.db=s.sI=s.sJ=0;s.r[0]=s.r[1]=0;rec(s,0,r,false);printf("p %d q %d: closed %ld open %ld letters %ld %lds\n",PP0,QQ0,r.closed,r.open,r.maxl,(long)(time(0)-t0));fflush(stdout);}}
