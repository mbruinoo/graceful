// The induction step and the base for words over 0,1,2,3 without 000, in one program (DEG3.md, section 6).
// Letters are read from both ends of w, one at a time, all ways. A tool (block or cut) names a rest M. A pair (p,q) is closed when some tool has a rest that is surely good:
//  * M can no longer be bound by parity (its letters 4.. from an end leave the patterns {1,3}* and 2020..), nor be one of the listed exceptions at 19..22 nodes; or
//  * the unread middle is all pattern, and for every parity class of it (letters mod 2, nodes per side mod 4) some tool has a rest that parity allows, or w itself is excluded.
// n = 0: every n at least the number printed as "deepest reading".  n > 0: words of exactly n nodes; what is not closed is read to the full word and closed with the exact tables; what is left is printed as OPEN.
// usage: drive n blocktable states TABDIR T0 larger threads > out        T0: tables go to T0 nodes; larger: file of blocks of more than 16 nodes, read and rewritten
#include "tabs.h"
#include "small_solver.h"
#include <thread>
#include <atomic>
#include <mutex>
#include <shared_mutex>
const int QN=56;typedef bitset<5*QN> P;inline int ix(int p,int q){return p*QN+q;}
Tabs T;int N_,T0,B=24,LIM=16,START=23;u64 In[2];long EF=3000;
inline bool inT(int p,int q){return min(p,q)<=4&&!(min(p,q)==0&&max(p,q)<=4);}
inline bool low(int p,int q){return p>=0&&q>=0&&max(p,q)<=5&&inT(p,q);}
inline bool closes(int s2,int a,int b){return (low(a-1,b)&&(s2||a-1!=b))||(low(a,b-1)&&(s2||a!=b-1));}
typedef unsigned u32;
struct Ex{u32 off;unsigned char A,B,G[2],n;P cut[2],cut8[2];};
unordered_map<u64,Ex> E;vector<u32> raw;                         // exact tables: raw[off+p] bit q, both places from the bottom
const Ex*ex_(u64 z){auto it=E.find(z);return it==E.end()?0:&it->second;}
inline void sides(const string&w,int s0,int g[2]){for(size_t i=0;i<w.size();i++){int c=(s0+i)&1,l=w[i]-'0';g[c]+=l<2?1:l;g[1-c]+=l>0;}} // letter 3: spine and two leaves on c
// ---- parity of a bound word by its class
struct R{u64 ex[8];unsigned top;u64 st;bool any;};               // ex[d] bit r: (d,r) excluded; top bit d: (d, top place) excluded; st: states with an allowed pair of T
shared_mutex rm;unordered_map<u32,R> RM;
string fillers[2][2][4][4];                                     // long middles: kind 0 ({1,3}), letters mod 2, nodes per side mod 4 (side of the first letter first)
string altf(char f,int L){string m;for(int i=0;i<L;i++)m+=(i&1)?char('0'+'2'-f):f;return m;}
int kindof(const string&m,int L){if(L<6)abort();bool o=true,a=true;for(int i=3;i<L-3;i++){char c=m[i];if(c=='0'||c=='2')o=false;else a=false;if(i>3&&m[i-1]==c)a=false;}return (o?1:0)|(a?2:0);}
R calc(const string&M){R r;Tree X(M);int sd=(M.size()-1)&1;r.top=0;r.st=0;r.any=false;for(int d=0;d<8;d++){r.ex[d]=0;for(int q=0;q<QN;q++)if((sd||d!=q)&&excluded(X,d,q))r.ex[d]|=1ull<<q;if(excluded(X,d,X.S[sd]-1))r.top|=1u<<d;{for(int q=0;q<QN;q++)if(inT(d,q)&&(sd||d!=q)&&(r.ex[d]>>q&1))r.any=true;if(r.top>>d&1)r.any=true;}}
 for(size_t i=0;i<T.W.size();i++)if(T.W[i][0]==sd){int a=T.W[i][1],b=T.W[i][2];if((low(a-1,b)&&(sd||a-1!=b)&&!(r.ex[a-1]>>b&1))||(low(a,b-1)&&(sd||a!=b-1)&&!(r.ex[a]>>(b-1)&1)))r.st|=1ull<<i;}return r;}
const R*rest(const string&M){ // 0: cannot be bound
 int L=M.size(),k=kindof(M,L);if(!k)return 0;int g[2]={0,0};sides(M,0,g);u32 key=0;for(int i=0;i<3;i++)key=key<<2|(M[i]-'0');for(int i=L-3;i<L;i++)key=key<<2|(M[i]-'0');
 // interior empty counts as both kinds: the class {1,3} with the same numbers says the same
 int kk=(k&1)?0:(M[3]=='0'?1:2);key=key<<2|kk;key=key<<1|(L&1);key=key<<2|(g[0]&3);key=key<<2|(g[1]&3);{shared_lock<shared_mutex> l(rm);auto it=RM.find(key);if(it!=RM.end())return &it->second;}
 string u=M.substr(0,3),v=M.substr(L-3),m;bool ok=false;for(int len=60;len<72&&!ok;len++){if((len&1)!=(L&1))continue;if(kk){m=altf(kk==1?'0':'2',len);string w=u+m+v;int h[2]={0,0};sides(w,0,h);ok=!((h[0]^g[0])&3)&&!((h[1]^g[1])&3);}else for(int a=0;a<4&&!ok;a++)for(int b=0;b<4&&!ok;b++){m.assign(len,'1');for(int i=0;i<a;i++)m[2*i]='3';for(int i=0;i<b;i++)m[2*i+1]='3';string w=u+m+v;int h[2]={0,0};sides(w,0,h);ok=!((h[0]^g[0])&3)&&!((h[1]^g[1])&3);}}
 if(!ok){fprintf(stderr,"no filler for %s\n",M.c_str());abort();}R r=calc(u+m+v);unique_lock<shared_mutex> l(rm);return &RM.emplace(key,r).first->second;}
set<string> PU[2];                                              // beginnings (first 3 letters) of bound words, per kind
struct Mid{string m;int k;};vector<Mid> mids[2];                // unread middles, one per class: by letters mod 2
void setup(){for(int par=0;par<2;par++){set<array<int,2>> seen;for(int L=par;L<=9;L++)if((L&1)==par)for(int z=0;z<1<<L;z++){string m;for(int i=0;i<L;i++)m+=(z>>i&1)?'3':'1';int g[2]={0,0};sides(m,0,g);if(seen.insert({g[0]&3,g[1]&3}).second)mids[par].push_back({m,1});}for(char f:{'0','2'})for(int L=4+par;L<8+par;L+=2)mids[par].push_back({altf(f,L),2});}
 for(int k=0;k<2;k++)for(int a=0;a<64;a++)for(int b=0;b<64;b++)for(int par=0;par<2;par++)for(auto&m:mids[par])if(m.k==k+1){string u,v;for(int i=0;i<3;i++){u+=char('0'+(a>>(2*i)&3));v+=char('0'+(b>>(2*i)&3));}string M=u+m.m+v;if(M.find("000")!=string::npos)continue;const R*r=rest(M);if(r&&r->any){PU[k].insert(u);string rv(v.rbegin(),v.rend());PU[k].insert(rv);}}
 for(int k=0;k<2;k++){fprintf(stderr,"beginnings of bound words, middle %s: %zu:",k?"2020":"{1,3}",PU[k].size());for(auto&u:PU[k])fprintf(stderr," %s",u.c_str());fprintf(stderr,"\n");set<string> q=PU[k];for(auto&u:q){PU[k].insert(u.substr(0,2));PU[k].insert(u.substr(0,1));PU[k].insert("");}}}
// may u ... (reverse of v) still be bound?
inline bool half(const char*u,int l,int k,char&ph){if(!PU[k].count(string(u,min(l,3))))return false;for(int i=3;i<l;i++){char c=u[i];if(k==0){if(c=='0'||c=='2')return false;}else if(c=='1'||c=='3'||(i>3&&u[i-1]==c))return false;}return true;}
inline bool mayb(const string&X,int i,const string&Y,int j){char c;for(int k=0;k<2;k++)if(half(X.data()+i,X.size()-i,k,c)&&half(Y.data()+j,Y.size()-j,k,c))return true;return false;}
// ---- the exception of 25 nodes, 313101313 with places (2,3) and (3,2), is never used as a rest
const string W25="313101313";const int N25=25;bool X25=true;
inline bool ex25(const string&w,int p,int q){return X25&&w==W25&&((p==2&&q==3)||(p==3&&q==2));}
// ---- exceptions of the statement at 19..22 nodes: (first letters, last letters read inward), up to 7 letters each
unordered_set<u64> XC[26];map<string,int> xcount;inline u64 cc(const char*u,int l){u64 z=1;for(int i=0;i<min(l,7);i++)z=z<<2|(u[i]-'0');return z;}
inline bool mayx(int m,const string&X,int i,const string&Y,int j){return (m<START||(X25&&m==N25))&&XC[m].count(cc(X.data()+i,X.size()-i)<<20|cc(Y.data()+j,Y.size()-j));}
// ---- larger blocks
struct Big{int p,q,a,b,s2;string pl;};struct Key{u64 x,y;bool operator==(const Key&o)const{return x==o.x&&y==o.y;}};struct KH{size_t operator()(const Key&k)const{return k.x*0x9E3779B97F4A7C15ull^(k.y*0xC2B2AE3D27D4EB4Full>>7);}};
shared_mutex bm;unordered_map<Key,vector<Big>,KH> big;unordered_map<u64,int> bigx;atomic<long> nbig{0},asked{0},opened{0},excl{0},fullw{0},nodesv{0};atomic<int> deepest{0};mutex pm;set<string> dead;mutex dm;
// ---- certificate (REC=file): every piece that closes a pair, for the second program (second.cpp)
bool REC=false;mutex cm_;set<string> CERT;
struct Tool{int t;int i,j;P m;const u64*e;const Ex*x;vector<Big> b;}; // t 0 block of the table, 1 cut, 2 larger block
struct Run{int s,n;bool far=false; /* pairs with q>=12: cuts only, read mostly from the left */ bool nextleft()const{int a=xn.back(),b=yn.back();return far&&Y.size()>=3?(a<=28||a<=b):a<=b;}
 mt19937 g;string X,Y;vector<int> xi,yi;vector<int> xn,yn;vector<Tool> pend;
 bool sure(const Tool&t){int k=xn[t.i]+yn[t.j],m=n?n-k:1000;if(m<19)return false;if(mayx(m,X,t.i,Y,t.j))return false;return !mayb(X,t.i,Y,t.j);}
 // is (p,q) closed by tool t when the rest is M (bound shape or not)?
 bool serves(const Tool&t,int p,int q,bool top,const R*r){if(t.t==0){u64 z=t.e[p*J+q];return z&(r?r->st:In[(s+t.i+t.j)&1]);}if(t.t==2){for(auto&b:t.b)if(b.p==p&&b.q==q){int sd=b.s2;for(int h=0;h<2;h++){int a=b.a-!h,c=b.b-h;if(low(a,c)&&(sd||a!=c)&&!(r&&(r->ex[a]>>c&1)))return true;}}return false;}
  const Ex&x=*t.x;int z=q-x.G[s];u32 w=raw[x.off+p];int sd=(s+t.i)&1;for(int d=0;d<8&&d<x.B;d++)if((w>>(x.B-1-d)&1)&&z>=0&&inT(d,z)&&(sd||d!=z)&&!(r&&(top?(r->top>>d&1):(r->ex[d]>>z&1))))return true;return false;}
 // the piece that serves (p,q) here, written to the certificate
 void note(const Tool&t,int p,int q,bool top,const R*r){string o;string x=X.substr(0,t.i),y=Y.substr(0,t.j);int s2=(s+t.i+t.j)&1;
  if(t.t==1){const Ex&x_=*t.x;int z=q-x_.G[s];u32 w=raw[x_.off+p];int sd=(s+t.i)&1;for(int d=0;d<8&&d<x_.B;d++)if((w>>(x_.B-1-d)&1)&&z>=0&&inT(d,z)&&(sd||d!=z)&&!(r&&(top?(r->top>>d&1):(r->ex[d]>>z&1)))){o="C "+x+" "+to_string(p)+" "+to_string(d);break;}}
  else{int a=-1,b=-1;string pl;if(t.t==0){u64 z=t.e[p*J+q]&(r?r->st:In[s2]);if(!z)abort();int f=__builtin_ctzll(z);a=T.W[f][1];b=T.W[f][2];}
   else for(auto&g_:t.b)if(a<0&&g_.p==p&&g_.q==q)for(int h=0;h<2;h++){int u=g_.a-!h,c=g_.b-h;if(low(u,c)&&(s2||u!=c)&&!(r&&(r->ex[u]>>c&1))){a=g_.a;b=g_.b;pl=g_.pl;break;}}
   if(a<0)abort();o="B "+x+" "+y+" "+to_string(s)+" "+to_string(p)+" "+to_string(q)+" "+to_string(a)+" "+to_string(b)+pl;}
  if(o.empty())abort();lock_guard<mutex> l(cm_);CERT.insert(o);}
 void noteall(const Tool&t,const P&m){if(REC)for(size_t z=m._Find_first();z<m.size();z=m._Find_next(z))note(t,z/QN,z%QN,false,0);}
 void classes(P&pp){vector<int> mt;P c;for(size_t i=0;i<pend.size();i++){auto&t=pend[i];if((pend[i].m&pp).none())continue;int m=n?n-xn[t.i]-yn[t.j]:1000;if(m<START||mayx(m,X,t.i,Y,t.j)||(int)X.size()-t.i<3||(int)Y.size()-t.j<3)continue;mt.push_back(i);c|=t.m;}c&=pp;if(c.none())return;string rY(Y.rbegin(),Y.rend());int par=(s+1+X.size()+Y.size())&1;
  vector<tuple<int,int,int,bool,const R*>> used;
  for(auto&md:mids[par]){if(c.none())return;string W=X+md.m+rY;int gm[2]={0,0},gw[2]={0,0};sides(W,0,gw);sides(md.m,X.size()&1,gm);int rd=gw[s]-gm[s];if(W.find("000")!=string::npos&&md.k==2)continue;const R*w=rest(W);int g[2]={0,0};sides(W,0,g);vector<const R*> rs;for(int i:mt)rs.push_back(rest(W.substr(pend[i].i,W.size()-pend[i].i-pend[i].j)));
   for(size_t z=c._Find_first();z<c.size();z=c._Find_next(z)){int p=z/QN,q=z%QN;for(int top=0;top<2;top++){if(top&&((!n&&q>=30)?((g[s]-1-q)&1):((g[s]-1-q)&3)))continue;if(top&&q<5)continue;if(top&&(n||q<30)&&rd>q+1)continue; /* more nodes read on that side than q + 1: q is not the top place */if(w&&(top?(w->top>>p&1):(w->ex[p]>>q&1)))continue;bool ok=false;for(size_t i=0;i<mt.size()&&!ok;i++)if(pend[mt[i]].m[z]&&(!rs[i]||serves(pend[mt[i]],p,q,top,rs[i]))){ok=true;if(REC)used.push_back({(int)z,mt[i],0,(bool)top,rs[i]});}if(!ok){c[z]=0;break;}}}}
  if(REC){P d;for(auto&[z,i,o,top,r]:used)if(c[z]){note(pend[i],z/QN,z%QN,top,r);d[z]=1;}P e=c&~d;/* w excluded in every class but the middle may be free: any tool */for(size_t z=e._Find_first();z<e.size();z=e._Find_next(z))for(int i:mt)if(pend[i].m[z]){note(pend[i],z/QN,z%QN,false,0);break;}}
  pp&=~c;}
 bool addbig(int i,int j,P&pp){Key k{Tabs::code(X.substr(0,i)),Tabs::code(Y.substr(0,j))};Tool t;t.t=2;t.i=i;t.j=j;t.e=0;t.x=0;{shared_lock<shared_mutex> l(bm);auto it=big.find(k);if(it==big.end())return false;for(auto&b:it->second)if(b.s2==((s+i+j)&1)&&b.p<5&&pp[ix(b.p,b.q)]&&closes(b.s2,b.a,b.b)){t.b.push_back(b);t.m[ix(b.p,b.q)]=1;}}if(t.b.empty())return false;add(t,pp);return true;}
 void add(Tool&t,P&pp){t.m&=pp;if(t.m.none())return;if(sure(t)){noteall(t,t.m);pp&=~t.m;}else pend.push_back(t);}
 void fresh(bool left,P&pp){int i=X.size(),j=Y.size();if(left){int z=xi.back();if(xn[i]<=max(T0,27)&&i&&(!n||n-xn[i]>=19)){const Ex*x=ex_(Tabs::code(X));if(x){Tool t;t.t=1;t.i=i;t.j=0;t.e=0;t.x=x;t.m=x->cut[s];if(!n||n-xn[i]>=23)t.m|=x->cut8[s]; /* from 23 nodes on each side has 8 nodes or more */add(t,pp);}}}
  for(int o=1;o<=(left?j:i);o++){int a=left?i:o,b=left?o:j,k=xn[a]+yn[b];if(n&&n-k<19)break;if(k<=KW){if(xi[a]<0||yi[b]<0)continue;int h=T.at[(size_t)xi[a]*T.N+yi[b]];if(h<0)continue;Tool t;t.t=0;t.i=a;t.j=b;t.e=T.R[h+s].data();t.x=0;t.m=HM[h+s];add(t,pp);}else if(k<=B)addbig(a,b,pp);if(pp.none())return;}}
 static vector<P> HM;
 bool store(const string&x,const string&y,int p,int q,int a,int b,const vector<int>&pl){int s2=(s+x.size()+y.size())&1;Big z{p,q,a,b,s2,""};for(int v:pl)z.pl+=" "+to_string(v);unique_lock<shared_mutex> l(bm);big[{Tabs::code(x),Tabs::code(y)}].push_back(z);nbig++;return true;}
 // look for one more larger block that closes (p,q) here; true if one was added
 bool seek(int p,int q,P&pp,int kmax){vector<array<int,3>> o;for(size_t i=1;i<=X.size();i++)for(size_t j=1;j<=Y.size();j++){int k=xn[i]+yn[j];if(k>KW&&k<=kmax)o.push_back({k,(int)i,(int)j});}sort(o.begin(),o.end());P one;one[ix(p,q)]=1;
  // known ones first (another thread may have found them after this branch passed)
  for(auto&z:o){bool have=false;for(auto&t:pend)if(t.t==2&&t.i==z[1]&&t.j==z[2]&&t.m[ix(p,q)])have=true;if(!have){P b=pp&one;size_t c=pend.size();addbig(z[1],z[2],b);if(b.none()){pp&=~one;return true;}if(pend.size()>c)return true;}}
  for(int pass=0;pass<2;pass++)for(auto&z:o){string x=X.substr(0,z[1]),y=Y.substr(0,z[2]),key=string(1,char('a'+pass))+x+"|"+y+"|"+char('0'+s)+to_string(p)+","+to_string(q);int s2=(s+z[1]+z[2])&1;{int g[2]={0,0};sides(x,0,g);sides(y,s,g);if(q>=g[s]||p>=g[0])continue;}
   for(int a=0;a<8;a++)for(int b=0;b<8;b++)if(!(s2==0&&a==b)&&closes(s2,a,b)){{lock_guard<mutex> l(dm);if(!dead.insert(key+","+to_string(a)+","+to_string(b)).second)continue;}if(asked++%100000==0)fprintf(stderr,"asked %ld larger %ld at s%d (%d,%d) %s ... %s try %s | %s pass %d\n",(long)asked,(long)nbig,s,p,q,X.c_str(),string(Y.rbegin(),Y.rend()).c_str(),x.c_str(),y.c_str(),pass);Two F(x,y,s,g);if(F.run(p,q,a,b,pass?EF:150,2)){store(x,y,p,q,a,b,F.pl);pend.erase(remove_if(pend.begin(),pend.end(),[&](const Tool&t){return t.t==2&&t.i==z[1]&&t.j==z[2]&&t.m==one;}),pend.end());P b2=pp&one;addbig(z[1],z[2],b2);if(b2.none())pp&=~one;return true;}}}
  return false;}
 void full(P pp){if(((X.size()+Y.size()+1)&1)!=(size_t)s)return;string w=X+string(Y.rbegin(),Y.rend());if(w.find("000")!=string::npos)return;fullw++;int L=w.size();Tree W(w);int A=W.S[0],Bq=W.S[s];for(size_t z=pp._Find_first();z<pp.size();z=pp._Find_next(z)){int p=z/QN,q=z%QN;if(p>=A||q>=Bq)pp[z]=0;else if(excluded(W,p,q)){excl++;pp[z]=0;}}if(pp.none())return;
  vector<string> pre(L+1),suf(L+1);vector<int> pn(L+1),sn(L+1),pi(L+1),si(L+1);string r(w.rbegin(),w.rend());for(int i=0;i<=L;i++){pre[i]=w.substr(0,i);suf[i]=r.substr(0,i);pn[i]=::nodes(pre[i]);sn[i]=::nodes(suf[i]);pi[i]=T.id(pre[i]);si[i]=T.id(suf[i]);}
  auto rst=[&](const string&M,int m)->u64{if(m<=T0){auto it=T.cm.find(Tabs::code(M));return it==T.cm.end()?0:it->second;}/* a state counts only through a pair of the statement that parity allows (T.open would also accept a pair outside it) */Tree Z(M);int sd=(M.size()-1)&1;u64 st=0;auto okp=[&](int p,int q){return low(p,q)&&Tabs::valid(Z,p,q)&&!excluded(Z,p,q)&&!ex25(M,p,q);};for(size_t f=0;f<T.W.size();f++)if(T.W[f][0]==sd){int a=T.W[f][1],b=T.W[f][2];if(okp(a-1,b)||okp(a,b-1))st|=1ull<<f;}return st;};
  // cuts: x exact or by the statement, y exact or by the statement
  for(int i=1;i<L&&pp.any();i++){int nx=pn[i],ny=n-nx;if(nx>T0&&(nx<START||(ny>T0&&(nx>27||!ex_(Tabs::code(pre[i]))))))continue;if(ny>T0&&ny<START)continue;string y=w.substr(i);const Ex*x=nx<=max(T0,27)?ex_(Tabs::code(pre[i])):0,*yy=ny<=T0?ex_(Tabs::code(y)):0;if((nx<=T0&&!x)||(ny<=T0&&!yy))continue;Tree XX(pre[i]);int pd=(i-1)&1,Pn=XX.S[pd],G=XX.S[s];unique_ptr<Tree> TY;if(!yy)TY.reset(new Tree(y));int sy=(s+i)&1;
   for(size_t z=pp._Find_first();z<pp.size();z=pp._Find_next(z)){int p=z/QN,q=z%QN,t=q-G;if(t<0||p>=XX.S[0])continue;int dm=min(Pn,yy?(int)yy->A:TY->S[0]);for(int d=0;d<dm;d++){int e=Pn-1-d;bool okx=(x&&(raw[x->off+p]>>e&1))||(nx>T0&&inT(p,e)&&(pd||p!=e)&&!excluded(XX,p,e)&&!ex25(pre[i],p,e)); /* pieces of 25..27 nodes: the listed places as well as the statement's */if(!okx)continue;bool oky=yy?(t<yy->B&&(raw[yy->off+d]>>t&1)):(inT(d,t)&&t<TY->S[sy]&&(sy||d!=t)&&!excluded(*TY,d,t)&&!ex25(y,d,t));if(oky){pp[z]=0;break;}}}}
  if(pp.none())return;
  for(int i=1;i<L;i++)for(int j=1;i+j<L;j++){int k=pn[i]+sn[j];if(k>B)break;int m=n-k;if(m>T0&&m<START)continue;if(k<=KW){int h=(pi[i]<0||si[j]<0)?-1:T.at[(size_t)pi[i]*T.N+si[j]];if(h<0)continue;const u64*e=T.R[h+s].data();u64 st=rst(w.substr(i,L-i-j),m);if(!st)continue;for(size_t z=pp._Find_first();z<pp.size();z=pp._Find_next(z)){int p=z/QN,q=z%QN;if(q<J&&(e[p*J+q]&st))pp[z]=0;}}
    else{shared_lock<shared_mutex> l(bm);auto it=big.find({Tabs::code(pre[i]),Tabs::code(suf[j])});if(it==big.end())continue;u64 st=rst(w.substr(i,L-i-j),m);for(auto&b:it->second)if(b.s2==((s+i+j)&1)&&pp[ix(b.p,b.q)]){int id=-1;for(size_t f=0;f<T.W.size();f++)if(T.W[f][0]==b.s2&&T.W[f][1]==b.a&&T.W[f][2]==b.b)id=f;if(id>=0&&(st>>id&1))pp[ix(b.p,b.q)]=0;}}
    if(pp.none())return;}
  for(size_t z=pp._Find_first();z<pp.size();z=pp._Find_next(z)){int p=z/QN,q=z%QN;opened++;lock_guard<mutex> l(pm);printf("OPEN %d %s %d %d\n",n,w.c_str(),p,q);}}
 void go(P pp,int left){ // a letter was just added on that side (left -1: start)
  size_t keep=pend.size();vector<Tool> save;if(left>=0){nodesv++;vector<Tool> old;old.swap(pend);save=old;for(auto&t:old){t.m&=pp;if(t.m.none())continue;if(sure(t)){noteall(t,t.m);pp&=~t.m;}else pend.push_back(t);}for(auto&t:pend)t.m&=pp;if(pp.any())fresh(left,pp);}
  int r=n?n-xn.back()-yn.back():1000;
  if(pp.any()&&r>0)classes(pp);
  if(pp.any()&&r==0){full(pp);pp.reset();}
  if(pp.any()&&xn.back()>=(far?28:LIM)&&yn.back()>=LIM&&(!n||n>=36)){int km=n?min(B,n-19):B;for(size_t z=pp._Find_first();z<pp.size();z=pp._Find_next(z)){while(pp[z]){bool im=false;for(auto&t:pend)if(t.m[z]&&((int)X.size()-t.i<3||(int)Y.size()-t.j<3||(n&&n-xn[t.i]-yn[t.j]<START)))im=true;if(im)break;if(!seek(z/QN,z%QN,pp,km)){if(!n&&xn.back()>=LIM+12&&yn.back()>=LIM+12){opened++;lock_guard<mutex> l(pm);printf("FAIL s%d (%d,%d) %s ... %s\n",s,(int)z/QN,(int)z%QN,X.c_str(),string(Y.rbegin(),Y.rend()).c_str());fflush(stdout);pp[z]=0;}break;}classes(pp);}}}
  if(pp.any()){int a=xn.back(),b=yn.back();bool l=nextleft();for(char q='0';q<'4';q++){int k=1+q-'0';if(k>r)break;string&S=l?X:Y;int L=S.size();if(q=='0'&&L>1&&S[L-1]=='0'&&S[L-2]=='0')continue;S+=q;(l?xn:yn).push_back((l?a:b)+k);(l?xi:yi).push_back(T.id(S));if(split&&X.size()+Y.size()==split){lock_guard<mutex> g(pm);jobs->push_back({X,Y});}else go(pp,l);S.pop_back();(l?xn:yn).pop_back();(l?xi:yi).pop_back();}}
  else{int d=a_(xn.back(),yn.back()),o=deepest;while(d>o&&!deepest.compare_exchange_weak(o,d));}
  pend.swap(save);if(left<0)pend.clear();(void)keep;}
 static int a_(int a,int b){return a+b;}
 size_t split=0;vector<pair<string,string>>*jobs=0;
 void init(int s_,int n_){s=s_;n=n_;X=Y="";xn=yn={0};xi=yi={-1};pend.clear();}
 // replay a prefix with all tools, then go on
 void from(P pp,const string&A,const string&C){init(s,n);size_t i=0,j=0;while(i<A.size()||j<C.size()){bool l=nextleft();char q=l?A[i++]:C[j++];string&S=l?X:Y;S+=q;(l?xn:yn).push_back((l?xn:yn).back()+1+q-'0');(l?xi:yi).push_back(T.id(S));if(i==A.size()&&j==C.size()){go(pp,l);return;}vector<Tool> old;old.swap(pend);for(auto&t:old){t.m&=pp;if(t.m.none())continue;if(sure(t)){noteall(t,t.m);pp&=~t.m;}else pend.push_back(t);}if(pp.any())fresh(l,pp);if(pp.none())return;}}
};vector<P> Run::HM;
int main(int c,char**v){int n=atoi(v[1]);KW=getenv("KW")?atoi(getenv("KW")):16;T.states(v[3]);T.load(v[2]);T0=atoi(v[5]);int th=atoi(v[7]);REC=getenv("REC");if(getenv("EFFORT"))EF=atol(getenv("EFFORT"));if(getenv("B"))B=atoi(getenv("B"));if(getenv("START"))START=atoi(getenv("START"));
 for(size_t i=0;i<T.W.size();i++)if(closes(T.W[i][0],T.W[i][1],T.W[i][2]))In[T.W[i][0]]|=1ull<<i;
 T.exact(v[4],1,T0);
 for(int m=1;m<=T0;m++){ifstream f(string(v[4])+"/L"+to_string(m),ios::binary);if(!f)abort();u64 z;int A;vector<u32> r;while(f.read((char*)&z,8)){f.read((char*)&A,4);r.resize(A);f.read((char*)r.data(),4*A);string w;int L=(63-__builtin_clzll(z))/2;for(int i=L-1;i>=0;i--)w+=char('0'+(z>>(2*i)&3));int g[2]={0,0};sides(w,0,g);if(g[0]!=A)abort();Ex x;x.off=raw.size();x.n=m;x.A=A;x.B=g[(L-1)&1];x.G[0]=g[0];x.G[1]=g[1];raw.insert(raw.end(),r.begin(),r.end());while(r.size()<5){raw.push_back(0);r.push_back(0);}
   if(m<=T0)for(int s=0;s<2;s++){int sd=(s+L)&1;for(int p=0;p<5&&p<A;p++)for(int q=1;q<QN;q++){int t=q-x.G[s];if(t<0||(!s&&p==q))continue;for(int d=0;d<8&&d<x.B;d++)if((r[p]>>(x.B-1-d)&1)&&inT(d,t)&&(sd||d!=t)){(d<6?x.cut:x.cut8)[s][ix(p,q)]=1;if(d<6)break;}}}
   if(m>=19&&m<START){bool bad=false;int sd=(L-1)&1;Tree X(w);for(int p=0;p<A&&!bad;p++)for(int q=0;q<x.B&&!bad;q++)if(inT(p,q)&&(sd||p!=q)&&!(r[p]>>q&1)&&!excluded(X,p,q))bad=true;for(int p=0;p<6;p++)for(int q=0;q<6;q++)if(low(p,q)&&(sd||p!=q)&&(p>=A||q>=x.B))bad=true;if(bad){xcount[to_string(m)]++;string y(w.rbegin(),w.rend());for(int i=0;i<=min(L,7);i++)for(int j=0;j<=min(L,7);j++)XC[m].insert(cc(w.data(),i)<<20|cc(y.data(),j));}}
   E[z]=x;}}
 if(X25)for(int i=0;i<=7;i++)for(int j=0;j<=7;j++)XC[N25].insert(cc(W25.data(),i)<<20|cc(W25.data(),j)); /* it reads the same backwards */
 fprintf(stderr,"words with an exception:");for(auto&k:xcount)fprintf(stderr," %s:%d",k.first.c_str(),k.second);fprintf(stderr,"\n");setup();
 Run::HM.resize(T.R.size());for(int x=0;x<T.N;x++)for(int y=0;y<T.N;y++){int h=T.at[(size_t)x*T.N+y];if(h<0)continue;for(int s=0;s<2;s++){int s2=(s+T.ws[x].size()+T.ws[y].size())&1;for(int p=0;p<5;p++)for(int q=0;q<J;q++)if(T.R[h+s][p*J+q]&In[s2])Run::HM[h+s][ix(p,q)]=1;}}
 {ifstream f("cuts25.lst");string l;map<string,vector<array<int,2>>> m;while(getline(f,l)){istringstream i(l);string t,w,d;int k,p,q,x;if(!(i>>t>>k>>w>>p>>q>>d))continue;vector<int> pl;while(i>>x)pl.push_back(x);Tree X(w);if(!good(X,pl,p,q))abort();m[w].push_back({p,q});}
  for(auto&k:m){Tree X(k.first);int L=k.first.size();Ex x;x.off=raw.size();x.n=X.n;x.A=X.S[0];x.B=X.S[(L-1)&1];x.G[0]=X.S[0];x.G[1]=X.S[1];vector<u32> r(X.S[0],0);for(auto&z:k.second)r[z[0]]|=1u<<z[1];raw.insert(raw.end(),r.begin(),r.end());for(int s=0;s<2;s++){int sd=(s+L)&1;for(int p=0;p<5;p++)for(int q=1;q<QN;q++){int t=q-x.G[s];if(t<0||(!s&&p==q))continue;for(int d=0;d<8&&d<x.B;d++)if((r[p]>>(x.B-1-d)&1)&&inT(d,t)&&(sd||d!=t)){(d<6?x.cut:x.cut8)[s][ix(p,q)]=1;if(d<6)break;}}}
   if(X.n>T0)E[Tabs::code(k.first)]=x;}}
 {ifstream f(v[6]);string l;while(getline(f,l)){istringstream i(l);string x,y;Big b;int s;if(!(i>>x>>y>>s>>b.p>>b.q>>b.a>>b.b))continue;string t;vector<int> pl;while(i>>t){b.pl+=" "+t;pl.push_back(atoi(t.c_str()));}b.s2=(s+x.size()+y.size())&1;mt19937 g(1);Two F(x,y,s,g);/* test from the definition */if((int)pl.size()!=F.n)abort();set<pair<int,int>> q;set<int> u;for(int i=0;i<F.n;i++){if(pl[i]<0||pl[i]>=F.S[F.sd[i]])abort();q.insert({F.sd[i],pl[i]});}for(auto&e:F.ed)u.insert(pl[e[0]]+pl[e[1]]);if((int)q.size()!=F.n||(int)u.size()!=F.n-2||*u.rbegin()!=F.n-3||pl[F.f[0]]!=b.p||pl[F.f[1]]!=b.q||F.S[F.sd[F.l[0]]]-1-pl[F.l[0]]!=b.a||F.S[F.sd[F.l[1]]]-1-pl[F.l[1]]!=b.b)abort();big[{Tabs::code(x),Tabs::code(y)}].push_back(b);nbig++;}}
 long nb0=nbig;fprintf(stderr,"ready; %ld larger blocks read\n",nb0);
 auto save=[&]{if(nbig==nb0)return;shared_lock<shared_mutex> l(bm);FILE*f=fopen((string(v[6])+".tmp").c_str(),"w");for(auto&k:big){auto de=[](u64 z){string w;for(int i=(63-__builtin_clzll(z))/2-1;i>=0;i--)w+=char('0'+(z>>(2*i)&3));return w;};string x=de(k.first.x),y=de(k.first.y);for(auto&b:k.second)fprintf(f,"%s %s %d %d %d %d %d%s\n",x.c_str(),y.c_str(),(int)((b.s2+x.size()+y.size())&1),b.p,b.q,b.a,b.b,b.pl.c_str());}fclose(f);rename((string(v[6])+".tmp").c_str(),v[6]);};
 for(int gr=0;gr<2;gr++)for(int s=0;s<2;s++){P all;for(int p=0;p<5;p++)for(int q=1;q<(n?min(QN,(3*n)/4+1):32);q++)if(inT(p,q)&&(s||p!=q)&&!(q<5&&q<p)&&(q>=12)==(gr==1))all[ix(p,q)]=1;if(getenv("PAIR")){int s0,p0,q0;sscanf(getenv("PAIR"),"%d,%d,%d",&s0,&p0,&q0);all.reset();if(s0==s&&(q0>=12)==(gr==1))all[ix(p0,q0)]=1;}
  vector<pair<string,string>> js;Run a;a.far=gr;a.init(s,n);a.split=6;a.jobs=&js;a.go(all,-1);atomic<size_t> nx{0};vector<thread> ts;for(int t=0;t<th;t++)ts.emplace_back([&,t]{Run r;r.far=gr;r.g.seed(t+1);r.s=s;r.n=n;size_t i;while((i=nx++)<js.size()){r.s=s;r.n=n;r.from(all,js[i].first,js[i].second);if(i%512==0)save();if(i%128==0)fprintf(stderr,"%d s%d job %zu of %zu, nodes %ld, asked %ld, larger %ld, full %ld, open %ld\n",gr,s,i,js.size(),(long)nodesv,(long)asked,(long)nbig,(long)fullw,(long)opened);}});for(auto&t:ts)t.join();}
 save();if(REC){ofstream f(getenv("REC"));for(auto&o:CERT)f<<o<<"\n";}
 printf("n=%d: readings %ld, deepest reading %d nodes, full words %ld, pairs excluded %ld, larger blocks %ld (new %ld), open %ld\n",n,(long)nodesv,(int)deepest,(long)fullw,(long)excl,(long)nbig,(long)nbig-nb0,(long)opened);}
