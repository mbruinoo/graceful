// A learned rulebook for building graceful labellings star by star under the slicing rule:
// leaves of each added star have consecutive numbers, all on the same side of its centre as the joint,
// and after every step the lengths used form at most two blocks.
// Usage: ./rulebook TRAIN_MAX TEST_MAX [nrandom maxrand]
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef uint64_t u; typedef bitset<2048> B;
typedef vector<vector<int>> G;
static inline int runs(u x){return __builtin_popcountll(x&~(x<<1));}
// ---------- trees ----------
string ahu(const G&g,int v,int p){vector<string>c;for(int w:g[v])if(w!=p)c.push_back(ahu(g,w,v));sort(c.begin(),c.end());string s="(";for(auto&x:c)s+=x;return s+")";}
vector<int> centres(const G&g){int n=g.size();vector<int>d(n),q;for(int i=0;i<n;i++){d[i]=g[i].size();if(d[i]<=1)q.push_back(i);}int left=n;size_t h=0;while(left>2){size_t e=q.size();left-=e-h;for(;h<e;h++)for(int w:g[q[h]])if(--d[w]==1)q.push_back(w);}return vector<int>(q.begin()+h,q.end());}
string canon(const G&g){string best;for(int c:centres(g)){string s=ahu(g,c,-1);if(best.empty()||s<best)best=s;}return best;}
vector<G> trees(int upto){static vector<vector<G>> T;if(T.empty())T={{},{G(1)}};while((int)T.size()<=upto){vector<G>nx;unordered_set<string>seen;for(auto&g:T.back())for(int v=0;v<(int)g.size();v++){G h=g;h.push_back({v});h[v].push_back(h.size()-1);if(seen.insert(canon(h)).second)nx.push_back(h);}T.push_back(nx);}return T[upto];}
// ---------- cut sequence: repeatedly cut the end star with fewest leaves (tie: by code of the rest) ----------
struct Step{int joint,c;vector<int>L;vector<vector<int>>perms;int rev=0;}; // perms: leaves in order of distance from the centre
struct Plan{int n;G g;vector<Step>st;/* st[0]=core (joint -1) */};
void finish(Plan&P){const G&g=P.g;
 for(auto&b:P.st){vector<pair<pair<int,string>,int>>v;for(int w:b.L){string c=ahu(g,w,b.c);v.push_back({{-(int)c.size(),c},w});}sort(v.begin(),v.end());
  b.L.clear();vector<int>cls;for(auto&x:v){b.L.push_back(x.second);cls.push_back(b.L.size()>1&&x.first==v[b.L.size()-2].first?cls.back():(int)b.L.size()-1);}
  vector<int>a=cls;do{vector<int>pm,used(cls.size(),0);for(int c:a)for(size_t i=0;i<cls.size();i++)if(cls[i]==c&&!used[i]){used[i]=1;pm.push_back(b.L[i]);break;}b.perms.push_back(pm);if(vector<int>(a.rbegin(),a.rend())==cls)b.rev=b.perms.size()-1;}while(next_permutation(a.begin(),a.end()));}
}
Plan plan(const G&g){int n=g.size();Plan P;P.n=n;P.g=g;vector<char>in(n,1);
 auto deg=[&](int v){int c=0;for(int w:g[v])c+=in[w];return c;};
 auto far=[&](int s){vector<int>d(n,-1),q{s};d[s]=0;for(size_t i=0;i<q.size();i++)for(int w:g[q[i]])if(in[w]&&d[w]<0){d[w]=d[q[i]]+1;q.push_back(w);}return d;};
 while(true){int s=0;while(!in[s])s++;auto d=far(s);int x=max_element(d.begin(),d.end())-d.begin();d=far(x);int y=max_element(d.begin(),d.end())-d.begin(),D=d[y];
  if(D<=2){Step b;b.joint=-1;b.c=-1;for(int v=0;v<n;v++)if(in[v]&&b.c<0&&(D<2||deg(v)>1))b.c=v;for(int w:g[b.c])if(in[w])b.L.push_back(w);P.st.push_back(b);break;}
  auto e=far(y);Step best;string bk;int bsz=-1;set<int>cs;for(int v=0;v<n;v++)if(in[v]&&(d[v]==D||e[v]==D))for(int w:g[v])if(in[w])cs.insert(w);
  for(int c:cs){Step b;b.c=c;for(int w:g[c])if(in[w]){if(deg(w)==1)b.L.push_back(w);else b.joint=w;}
   if(bsz>=0&&(int)b.L.size()<bsz)continue;auto keep=in;for(int v:b.L)in[v]=0;in[c]=0;
   function<string(int,int)>f=[&](int v,int p){vector<string>ch;for(int w:g[v])if(in[w]&&w!=p)ch.push_back(f(w,v));sort(ch.begin(),ch.end());string r="(";for(auto&z:ch)r+=z;return r+")";};
   string key=f(b.joint,-1);in=keep;if((int)b.L.size()>bsz||key<bk){bsz=b.L.size();bk=key;best=b;}}
  for(int v:best.L)in[v]=0;in[best.c]=0;P.st.push_back(best);}
 reverse(P.st.begin(),P.st.end());
 finish(P);
 return P;}
// ---------- states and moves ----------
const int ND=2048, NA=1968, NC=1280;
struct State{int n,i;vector<int>lab;u N=0,E=0;}; // N numbers used, E lengths used (bit l)
struct Mv{int c,s,j=0,t=-1,p=0;unsigned set=0;}; // p: which leaf gets which number // j core leaves sit in a second block, from t, on the other side // centre number, lowest leaf number
struct Run{int lo,hi;};
static void getruns(u m,int lo,int hi,Run*r,int&k){k=0;for(int x=lo;x<=hi;x++)if(m>>x&1){if(k&&r[k-1].hi==x-1)r[k-1].hi=x;else r[k++]={x,x};}}
bool apply(const Plan&P,State&S,const Mv&mv,bool commit){ // place step S.i
 int n=S.n;const Step&t=P.st[S.i];int k=t.L.size(),mc=mv.c;if(mc<0||mc>=n||(S.N>>mc&1))return false;u N=S.N|1ull<<mc,E=S.E;
 int x=-1;if(t.joint>=0){x=S.lab[t.joint];int l=abs(mc-x);if(E>>l&1)return false;E|=1ull<<l;}
 auto block=[&](int s,int m){if(!m)return true;if(s<0||s+m>n)return false;u R=((1ull<<m)-1)<<s;if(N&R)return false;if(!(s>mc||s+m-1<mc))return false;static const bool S0=getenv("ANYSIDE");if(!S0&&x>=0&&((s>mc)!=(x>mc)))return false;
  int lo=s>mc?s-mc:mc-(s+m-1);u F=((1ull<<m)-1)<<lo;if(E&F)return false;E|=F;N|=R;return true;};
 if(mv.j&&(t.joint>=0||mv.j>=k))return false;
 if(t.joint<0){if(__builtin_popcount(mv.set)!=k||(mv.set&N)||(mv.set>>n))return false;N|=mv.set;for(unsigned q=mv.set;q;q&=q-1){int l=abs(__builtin_ctz(q)-mc);if(E>>l&1)return false;E|=1ull<<l;}}
 else if(!block(mv.s,k-mv.j)||!block(mv.t,mv.j))return false;
 if(runs(E)>2)return false;
 static const bool L1=getenv("L1");if(L1&&t.joint<0&&!(E>>1&1))return false; // the length 1 stays in the rest after every cut
 if(commit){S.lab[t.c]=mc;vector<int>pos;if(t.joint<0){for(unsigned q=mv.set;q;q&=q-1)pos.push_back(__builtin_ctz(q));}else for(int q=0;q<k;q++)pos.push_back(mv.s+q);stable_sort(pos.begin(),pos.end(),[&](int a,int b){return abs(a-mc)<abs(b-mc);});for(int q=0;q<k;q++)S.lab[t.perms[mv.p][q]]=pos[q];S.N=N;S.E=E;S.i++;}return true;}
// all raw moves
static void moves0(const Plan&P,State&S,vector<Mv>&out){out.clear();int n=S.n,k=P.st[S.i].L.size();for(int c=0;c<n;c++){if(S.N>>c&1)continue;if(P.st[S.i].joint<0){for(unsigned z=(1u<<k)-1;z<(1u<<n);){unsigned lo=z&-z,hi=z+lo;unsigned nz=k?(((hi^z)>>2)/lo)|hi:(1u<<n);Mv m{c,0};m.set=z;if(apply(P,S,m,false))out.push_back(m);z=nz;}continue;}if(!k){Mv m{c,-1};if(apply(P,S,m,false))out.push_back(m);continue;}
  for(int s=0;s+k<=n;s++){Mv m{c,s};if(apply(P,S,m,false))out.push_back(m);}
}}
void moves(const Plan&P,State&S,vector<Mv>&out){moves0(P,S,out);size_t base=out.size(),np=P.st[S.i].perms.size();for(size_t p=1;p<np;p++)for(size_t i=0;i<base;i++){Mv m=out[i];m.p=p;out.push_back(m);}}
// descriptor -> move (odd descriptors: the leaf carrying most goes farthest from the centre). Every anchor is an end (or one off an end) of a block of owed lengths or free numbers.
static bool desc0(const Plan&P,const State&S,int a,Mv&m){int n=S.n;const Step&t=P.st[S.i];int k=t.L.size();
 if(t.joint<0){ // core: centre from a short list; leaves in one block, or split between the two sides
  int cs[16]={0,1,2,3,4,5,6,k,k+1,(n-1)/2,(n-1)/2-1,n/2+1,2*k,2,n-2-k,n/3};int c=cs[a%16],w=a/16;if(c<0||c>=n)return false;
  if(w<16){int ss[16]={c+1,n-k,c-k,0,c+2,c+3,c+4,c+k+1,n-k-1,n-k-2,n-k-3,c-k-1,c-k-2,1,2,n-2*k};int s=-1;if(k)s=ss[w];else if(w)return false;m={c,s};return true;}
  if(w<40){int q=w-16;int js[6]={1,2,3,k/2,k-1,k-2};int j=js[q%6],v=q/6;if(j<1||j>=k)return false; // j leaves below
   int up=(v&1)?n-(k-j):c+1,dn=(v&2)?0:c-j;m={c,up,j,dn};return up>c&&dn+j<=c&&dn>=0;}
  return false;}
 int x=S.lab[t.joint];
 if(a>=864){ // both numbers read off the free blocks: centre at an end of one (or next to the joint), leaf block at an end of one
  int e=(a-864)%12,d=(a-864)/12;if(!k)return false;u fr=((1ull<<n)-1)&~S.N;Run f[40];int nf;getruns(fr,0,n-1,f,nf);if(!nf)return false;
  int idx[5]={0,nf-1,min(1,nf-1),max(0,nf-2),0};for(int i=1;i<nf;i++)if(f[i].hi-f[i].lo>f[idx[4]].hi-f[idx[4]].lo)idx[4]=i;
  int c= e<10?((e&1)?f[idx[e/2]].hi:f[idx[e/2]].lo): e==10?x+1:x-1;if(c<0||c>=n||(S.N>>c&1))return false;u f2=fr&~(1ull<<c);getruns(f2,0,n-1,f,nf);if(!nf)return false;
  int j2[5]={0,nf-1,min(1,nf-1),max(0,nf-2),0};for(int i=1;i<nf;i++)if(f[i].hi-f[i].lo>f[j2[4]].hi-f[j2[4]].lo)j2[4]=i;
  Run R=f[j2[d/2]];if(R.hi-R.lo+1<k)return false;m={c,(d&1)?R.hi-k+1:R.lo};return true;}
 u ow=((1ull<<n)-2)&~S.E;Run r[8];int nr;getruns(ow,1,n-1,r,nr);if(!nr)return false;
 auto pick=[&](Run*q,int nq,int which){int idx= which==0?nq-1 : which==1?max(0,nq-2) : 0;return q[idx];};
 auto block=[&](int D,int&dlo)->bool{Run R=pick(r,nr,(D%6)/2);int off=D/6;if(R.hi-R.lo+1<k+off)return false;dlo= (D&1)?R.lo+off:R.hi-k+1-off;return true;};
 int D=a%12,q=a/12;int dlo=0;u dm=0;if(k){if(!block(D,dlo))return false;dm=((1ull<<k)-1)<<dlo;}else if(D)return false;
 int c;
 if(q<36){int J=q%18,sg=q/18;int off=J/6;J%=6;u rest=ow&~dm;Run r2[8];int n2;getruns(rest,1,n-1,r2,n2);if(!n2)return false;Run R=pick(r2,n2,J/2);int l=(J&1)?R.lo+off:R.hi-off;if(l<R.lo||l>R.hi)return false;c= sg?x-l:x+l;}
 else{int e=q-36;int off=e/12;e%=12;u fr=((1ull<<n)-1)&~S.N;Run f[40];int nf;getruns(fr,0,n-1,f,nf);if(!nf)return false;
  int idx[6]={0,nf-1,min(1,nf-1),max(0,nf-2),0,0};int big=0;for(int i=1;i<nf;i++)if(f[i].hi-f[i].lo>f[big].hi-f[big].lo)big=i;idx[4]=big;
  Run R;if(e<10){R=f[idx[e/2]];c=(e&1)?R.hi-off:R.lo+off;if(c<R.lo||c>R.hi)return false;}
  else{c= e==10? x+1+off : x-1-off;}}
 if(c<0||c>=n)return false;int s=-1;if(k)s= x>c? c+dlo : c-dlo-k+1;m={c,s};return true;}
static u newlen(const Plan&P,const State&S,const Mv&m);
void keepLongest(const Plan&P,const State&S,vector<Mv>&mv);
static bool pickv(const vector<Mv>&mv,int v,Mv&m){if(mv.empty())return false;
 auto k=[&](const Mv&a){return make_tuple((v&1)?-a.c:a.c,(v&2)?-(a.p):a.p,(v&4)?-(int)(a.set?a.set:a.s):(int)(a.set?a.set:a.s));};
 m=*min_element(mv.begin(),mv.end(),[&](const Mv&a,const Mv&b){return k(a)<k(b);});return true;}
bool deflt(const Plan&P,const State&S,int v,Mv&m){State T=S;vector<Mv>mv;moves(P,T,mv);keepLongest(P,S,mv);return pickv(mv,v,m);}
const int DF=2040;
bool desc(const Plan&P,const State&S,int a,Mv&m){if(a>=DF)return deflt(P,S,a-DF,m);m=Mv{0,-1};if(!desc0(P,S,a>>1,m))return false;m.p=(a&1)?P.st[S.i].rev:0;
 if(P.st[S.i].joint<0){int k=P.st[S.i].L.size();for(int q=0;q<k;q++){int v=q<k-m.j?m.s+q:m.t+q-(k-m.j);if(v<0||v>=S.n||(m.set>>v&1))return false;m.set|=1u<<v;}m.s=0;m.j=0;m.t=-1;}return true;}
// ---------- features (all bounded) ----------
const int NF=100; int USE=NF; /* FEATURES=34, 80 or 100 */ typedef array<int8_t,NF> Feat;
const char*FN[NF]={"first-step","k","k-parity","k-mod3","owed-runs","top-run-len","top-run-parity","bot-run-len","bot-run-parity","top-fits-k","bot-fits-k","x-from-end","x-vs-mid","x-vs-toprun","x-vs-botrun","x-free-below","x-free-above","x+1-free","x-1-free","free-blocks","joint-deg-placed","joint-deg-final","joint-in-core","joint-was-centre","joint-more-stars-later","steps-left","steps-left-parity","next-k","next-same-joint","next-joint-new","leaves-left-parity","x-mod4","toprun-mod3","n-unused",
 "next1-state","next1-vs-x","next1-from-end","next1-free-below","next1-free-above","next1-mod2","next1-vs-toprun","next1-gap","next2-state","next2-vs-x","next2-from-end","next2-free-below","next2-free-above","next2-mod2","next2-vs-toprun","next2-gap",
 "free-first-len","free-last-len","free-first-at-0","free-last-at-end","free-big-len","mid-run-len","top-run-hi-from-n","bot-run-lo","x-minus-free-lo","free-hi-minus-x","x-vs-toprunlo","x-vs-botrunhi","used-0","used-n1","k2","nextk2",
 "stars-on-centre","stars-on-leaves","leaves-with-stars","next-on-centre-k","next-on-leaf-k","n-mod2","n-mod3","n-mod4","n-mod6","nodes-left","nodes-left-mod4","depth-below-new","core-k","k-mod4",
 "fut-k1","fut-k2","fut-k3+","fut-joints","fut-on-unplaced","joint-height","dist-next-joint","next-joint-deg","next2-joint-deg","joint-leaf-nbrs-final",
 "parent-deg","joint-depth","joint-nbr-max","joint-nbr-min","c-final-deg","fut-on-joint-nbrs","runs-owed-top2-gap","x-mod3","x-mod6","rest-size"};
static int cap(int v,int c){return v>c?c:v;}
Feat feats(const Plan&P,const State&S){Feat F{};int n=S.n;const Step&t=P.st[S.i];int k=t.L.size(),left=P.st.size()-S.i-1;
 F[0]=S.i==0;F[1]=cap(k,6);F[2]=k&1;F[3]=k%3;F[25]=cap(left,4);F[26]=left&1;int ll=0;for(size_t j=S.i+1;j<P.st.size();j++)ll+=P.st[j].L.size();F[30]=ll&1;
 F[27]=left?cap(P.st[S.i+1].L.size(),4):-1;F[28]=left&&P.st[S.i+1].joint==t.joint;F[29]=left&&P.st[S.i+1].joint==t.c;
 {int oc=0,ol=0,kc=0,kl=0,nl=0;set<int>lv;for(size_t j=S.i+1;j<P.st.size();j++){int q=P.st[j].joint;if(q==t.c){oc++;if(!kc)kc=P.st[j].L.size();}for(int v:t.L)if(v==q){ol++;lv.insert(v);if(!kl)kl=P.st[j].L.size();}}
  F[66]=cap(oc,3);F[67]=cap(ol,3);F[68]=cap(lv.size(),3);F[69]=cap(kc,4);F[70]=cap(kl,4);F[71]=n&1;F[72]=n%3;F[73]=n%4;F[74]=n%6;
  int nl2=0;for(size_t j=S.i+1;j<P.st.size();j++)nl2+=P.st[j].L.size()+1;F[75]=cap(nl2,8);F[76]=nl2%4;
  vector<char>mine(P.n,0);mine[t.c]=1;for(int v:t.L)mine[v]=1;int dep=0;vector<int>dp2(P.n,0);for(size_t j=S.i+1;j<P.st.size();j++){int q=P.st[j].joint;if(mine[q]){int d=dp2[q]+1;dep=max(dep,d);mine[P.st[j].c]=1;dp2[P.st[j].c]=d;for(int v:P.st[j].L){mine[v]=1;dp2[v]=d+1;}}}
  F[77]=cap(dep,3);F[78]=cap(P.st[0].L.size(),5);F[79]=k%4;}
{ int c1=0,c2=0,c3=0,unp=0;set<int>js;for(size_t j=S.i+1;j<P.st.size();j++){int q=P.st[j].joint,z=P.st[j].L.size();(z==1?c1:z==2?c2:c3)++;js.insert(q);unp+=S.lab[q]<0;}
  F[80]=cap(c1,4);F[81]=cap(c2,3);F[82]=cap(c3,3);F[83]=cap(js.size(),4);F[84]=cap(unp,4);
  int root=t.joint<0?t.c:t.joint;vector<int>d(P.n,-1),q{root};d[root]=0;for(size_t i=0;i<q.size();i++)for(int w:P.g[q[i]])if(d[w]<0){d[w]=d[q[i]]+1;q.push_back(w);}
  F[85]=cap(d[q.back()],6);
  auto dg=[&](int v){return cap(P.g[v].size(),5);};
  if(left){int nj=P.st[S.i+1].joint;F[86]=cap(d[nj],4);F[87]=dg(nj);}if(left>1)F[88]=dg(P.st[S.i+2].joint);
  int lv=0,mx=0,mn=9;for(int w:P.g[root]){lv+=P.g[w].size()==1;mx=max(mx,dg(w));mn=min(mn,dg(w));}F[89]=cap(lv,4);F[92]=mx;F[93]=mn;F[94]=dg(t.c);
  int pa=-1,dep=0;{vector<int>e(P.n,-1),w{P.st[0].c};e[P.st[0].c]=0;vector<int>par(P.n,-1);for(size_t i=0;i<w.size();i++)for(int y:P.g[w[i]])if(e[y]<0){e[y]=e[w[i]]+1;par[y]=w[i];w.push_back(y);}pa=par[root];dep=e[root];}
  F[90]=pa<0?0:dg(pa);F[91]=cap(dep,4);int on=0;for(size_t j=S.i+1;j<P.st.size();j++)for(int w:P.g[root])on+=P.st[j].joint==w;F[95]=cap(on,3);F[99]=cap(P.n-__builtin_popcountll(S.N),12);}
 if(t.joint<0)return F;
 int x=S.lab[t.joint];
 u ow=((1ull<<n)-2)&~S.E;Run r[8];int nr;getruns(ow,1,n-1,r,nr);F[4]=nr;
 if(nr){Run T=r[nr-1],Bt=r[0];int tl=T.hi-T.lo+1,bl=Bt.hi-Bt.lo+1;F[5]=cap(tl,6);F[6]=tl&1;F[7]=cap(bl,6);F[8]=bl&1;F[9]=tl<k+1?0:tl==k+1?1:2;F[10]=bl<k?0:bl==k?1:2;F[32]=tl%3;
  int m=max(x,n-1-x); // longest length reachable from x
  F[13]= m<T.lo?0 : m<T.hi?1 : m==T.hi?2 : 3; F[14]= m<Bt.lo?0: m<Bt.hi?1: m==Bt.hi?2:3;}
 F[11]=cap(min(x,n-1-x),4);F[12]=2*x<n-1?-1:2*x>n-1?1:0;
 u fr=((1ull<<n)-1)&~S.N;F[15]=cap(__builtin_popcountll(fr&((1ull<<x)-1)),4);F[16]=cap(__builtin_popcountll(fr>>(x+1)),4);F[17]=x+1<n&&(fr>>(x+1)&1);F[18]=x>0&&(fr>>(x-1)&1);
 Run f[40];int nf;getruns(fr,0,n-1,f,nf);F[19]=cap(nf,4);
 int dp=0;for(int w:P.g[t.joint])dp+=S.lab[w]>=0;F[20]=cap(dp,4);F[21]=cap(P.g[t.joint].size(),5);
 F[22]=t.joint==P.st[0].c?2:0;for(int v:P.st[0].L)if(v==t.joint)F[22]=1;
 for(int j=1;j<S.i;j++)if(P.st[j].c==t.joint)F[23]=1;
 int more=0;for(size_t j=S.i+1;j<P.st.size();j++)more+=P.st[j].joint==t.joint;F[24]=cap(more,3);
 F[31]=x&3;F[33]=cap(__builtin_popcountll(fr),12);
 auto sg=[](int v){return v<0?-1:v>0?1:0;};
 { // the next two joints, other than this one, that stars still to come will hang on
  int got=0,prev=-1;for(size_t j=S.i+1;j<P.st.size()&&got<2;j++){int q=P.st[j].joint;if(q==t.joint||q==prev)continue;prev=q;int b=34+8*got++;int y=S.lab[q];
   if(y<0){F[b]=q==t.c?1:2;continue;}F[b]=3;F[b+1]=sg(y-x);F[b+2]=cap(min(y,n-1-y),4);F[b+3]=cap(__builtin_popcountll(fr&((1ull<<y)-1)),4);F[b+4]=cap(__builtin_popcountll(fr>>(y+1)),4);F[b+5]=y&1;
   int my=max(y,n-1-y);if(nr){Run T=r[nr-1];F[b+6]=my<T.lo?0:my<T.hi?1:my==T.hi?2:3;}F[b+7]=cap(abs(y-x),6);}}
 F[50]=cap(f[0].hi-f[0].lo+1,6);F[51]=cap(f[nf-1].hi-f[nf-1].lo+1,6);F[52]=f[0].lo==0;F[53]=f[nf-1].hi==n-1;{int big=0;for(int i=0;i<nf;i++)big=max(big,f[i].hi-f[i].lo+1);F[54]=cap(big,8);}
 if(nr>2)F[55]=cap(r[1].hi-r[1].lo+1,6);if(nr){F[56]=cap(n-1-r[nr-1].hi,6);F[57]=cap(r[0].lo,6);F[60]=sg(x-r[nr-1].lo);F[61]=sg(x-r[0].hi);}
 if(nr>1)F[96]=cap(r[nr-1].lo-r[nr-2].hi-1,6);F[97]=x%3;F[98]=x%6;
 F[58]=sg(x-f[0].lo)*cap(abs(x-f[0].lo),6);F[59]=sg(f[nf-1].hi-x)*cap(abs(f[nf-1].hi-x),6);F[62]=S.N&1;F[63]=(S.N>>(n-1))&1;F[64]=k>=2;F[65]=left&&P.st[S.i+1].L.size()>=2;
 return F;}
void mirror(State&S){int n=S.n;u N=0;for(int&v:S.lab)if(v>=0){v=n-1-v;N|=1ull<<v;}S.N=N;}
void norm(const Plan&P,State&S){if(S.i>0&&S.i<(int)P.st.size()){int x=S.lab[P.st[S.i].joint];if(2*x>S.n-1)mirror(S);}}
State start(const Plan&P){State S;S.n=P.n;S.i=0;S.lab.assign(P.n,-1);return S;}
// ---------- table ----------
string key(const State&S){string k(S.lab.size()+1,0);k[0]=S.i+1;for(size_t i=0;i<S.lab.size();i++)k[i+1]=S.lab[i]+2;return k;}
struct Row{Feat f;B m;long long w;int n;string ex;int tid;};
struct Ex{ // first example of a row
 string tree;int i;vector<int>lab;};
typedef pair<Feat,string> Key;
static string pk(const B&m){string s(256,0);for(int i=0;i<2048;i++)if(m[i])s[i>>3]|=1<<(i&7);return s;}
static B upk(const string&s){B m;for(int i=0;i<2048;i++)if(s[i>>3]>>(i&7)&1)m[i]=1;return m;}
struct Tab{map<Key,pair<long long,int>>rows;map<Key,string>ex;map<Key,int>tid;long long states=0,inexpr=0,trees=0,nosol=0,moves_=0;string inex;};
string show(const Plan&P,const State&S){string s="edges";for(int i=0;i<P.n;i++)for(int j:P.g[i])if(j>i)s+=" "+to_string(i)+"-"+to_string(j);s+=" | numbers";for(int v:S.lab)s+=" "+(v<0?string("."):to_string(v));s+=" | joint "+to_string(P.st[S.i].joint)+" centre "+to_string(P.st[S.i].c)+" leaves";for(int v:P.st[S.i].L)s+=" "+to_string(v);return s;}
void tabulate(const G&g,Tab&T,int id){Plan P=plan(g);unordered_map<string,bool>memo;int S_=P.st.size();
 function<bool(State&)>win=[&](State&S)->bool{if(S.i==S_)return true;string k=key(S);auto it=memo.find(k);if(it!=memo.end())return it->second;vector<Mv>mv;moves(P,S,mv);bool r=false;for(auto&m:mv){State R=S;apply(P,R,m,true);norm(P,R);if(win(R)){r=true;break;}}return memo[k]=r;};
 State s0=start(P);T.trees++;if(!win(s0)){T.nosol++;return;}
 // walk the winning states
 unordered_set<string>seen;vector<State>st{s0};seen.insert(key(s0));vector<Mv>mv;
 while(!st.empty()){State S=st.back();st.pop_back();moves(P,S,mv);vector<Mv>good;for(auto&m:mv){State R=S;apply(P,R,m,true);norm(P,R);if(win(R)){good.push_back(m);if(R.i<S_&&seen.insert(key(R)).second)st.push_back(R);}}
  B mask;for(int a=0;a<(S.i?NA:NC);a++){Mv m;if(!desc(P,S,a,m))continue;for(auto&q:good)if(q.c==m.c&&q.s==m.s&&q.set==m.set&&q.p==m.p){mask[a]=1;break;}}
  {vector<Mv>lg=mv;keepLongest(P,S,lg);for(int v=0;v<8;v++){Mv m;if(!pickv(lg,v,m))break;for(auto&q:good)if(q.c==m.c&&q.s==m.s&&q.set==m.set&&q.p==m.p){mask[DF+v]=1;break;}}}
  T.states++;if(mask.none()){T.inexpr++;if(T.inex.empty())T.inex=show(P,S);continue;}
  Key K(feats(P,S),pk(mask));auto&z=T.rows[K];if(!z.first){z.second=P.n;string g_=" | winning moves (centre:first leaf):";for(auto&q:good)g_+=" "+to_string(q.c)+":"+(q.set?"{"+to_string(q.set)+"}":to_string(q.s))+(q.p?"~"+to_string(q.p):"");T.ex[K]=show(P,S)+g_;T.tid[K]=id;}else if(T.tid[K]!=id)T.tid[K]=-1;z.first++;}}
void merge(Tab&A,Tab&b){for(auto&x:b.rows){auto&z=A.rows[x.first];if(!z.first){z.second=x.second.second;A.ex[x.first]=b.ex[x.first];A.tid[x.first]=b.tid[x.first];}else if(A.tid[x.first]!=b.tid[x.first])A.tid[x.first]=-1;z.first+=x.second.first;z.second=min(z.second,x.second.second);}A.states+=b.states;A.inexpr+=b.inexpr;A.trees+=b.trees;A.nosol+=b.nosol;if(A.inex.empty())A.inex=b.inex;}
// ---------- learner: decision tree whose leaves name one move ----------
struct Node{int feat=-1,val=0,act=-1;int yes=-1,no=-1;int born=0;};
struct Book{vector<Node>N;int leaves=0,conflicts=0;pair<int,int>smallest{-1,-1};
 int find(const Feat&f)const{int v=0;while(N[v].feat>=0)v=f[N[v].feat]<=N[v].val?N[v].yes:N[v].no;return v;}};
static inline bool has(const B&m,int a){return a>=0&&m[a];}
template<class F>static void each(const B&m,F f){for(size_t i=m._Find_first();i<m.size();i=m._Find_next(i))f((int)i);}
void grow(Book&K,int v,vector<const Row*>&R,int size){
 long long cnt[ND]={0},tot=0;for(auto r:R){tot++;each(r->m,[&](int i){cnt[i]++;});}
 int ba=max_element(cnt,cnt+ND)-cnt;auto leaf=[&](){K.N[v].feat=-1;K.N[v].act=ba;K.N[v].born=size;K.leaves++;};
 for(int v=0;v<8;v++)if(cnt[DF+v]==tot){ba=DF+v;leaf();return;}
 if(cnt[ba]==tot){leaf();return;}
 // best split: greatest number of rows covered by one move on each side; tie by entropy-like score
 double best=-1;int bf=-1,bv=0;
 for(int f=0;f<USE;f++){int lo=127,hi=-128;for(auto r:R){lo=min(lo,(int)r->f[f]);hi=max(hi,(int)r->f[f]);}if(lo==hi)continue;int nv=hi-lo+1;
  vector<array<int,ND+1>>c(nv);for(auto&a:c)a.fill(0);for(auto r:R){auto&a=c[r->f[f]-lo];a[ND]++;each(r->m,[&](int i){a[i]++;});}
  array<int,ND+1>acc{},rest{};for(auto&a:c)for(int i=0;i<=ND;i++)rest[i]+=a[i];
  for(int t=0;t<nv-1;t++){for(int i=0;i<=ND;i++){acc[i]+=c[t][i];rest[i]-=c[t][i];}if(!acc[ND]||!rest[ND])continue;
   double sc=0;for(auto*a:{&acc,&rest}){double nn=(*a)[ND],s2=0;int mx=0;for(int i=0;i<ND;i++){int q=(*a)[i];if(q){double p=q/nn;s2+=p*p*p*p*p*p*p*p;}mx=max(mx,q);}sc+=nn*(pow(mx/nn,4)+0.02*s2);}
   if(sc>best){best=sc;bf=f;bv=lo+t;}}}
 if(bf<0){ // identical features, no common move: the description cannot separate these
  K.conflicts++;int sz=0;for(auto r:R)sz=max(sz,r->n);leaf();return;}
 vector<const Row*>a,b;for(auto r:R)(r->f[bf]<=bv?a:b).push_back(r);R.clear();R.shrink_to_fit();
 int y=K.N.size();K.N.push_back({});K.N.push_back({});K.N[v].feat=bf;K.N[v].val=bv;K.N[v].yes=y;K.N[v].no=y+1;grow(K,y,a,size);grow(K,y+1,b,size);}
Book learn(const vector<Row>&rows,int upto){Book K;K.N.push_back({});vector<const Row*>R;for(auto&r:rows)if(r.n<=upto)R.push_back(&r);grow(K,0,R,upto);return K;}
// incremental: keep the book, only regrow leaves that give wrong advice on rows up to 'upto'
int extend(Book&K,const vector<Row>&rows,int upto){map<int,vector<const Row*>>at;set<int>bad;for(auto&r:rows)if(r.n<=upto){int v=K.find(r.f);at[v].push_back(&r);if(!has(r.m,K.N[v].act))bad.insert(v);}int before=K.leaves;for(int v:bad){K.leaves--;grow(K,v,at[v],upto);}return K.leaves-before;}
// merge sibling leaves when one move serves both (distilling)
int distil(Book&K,const vector<Row>&rows){int merged=0;for(bool again=true;again;){again=false;map<int,vector<const Row*>>at;for(auto&r:rows)at[K.find(r.f)].push_back(&r);
  for(int v=0;v<(int)K.N.size();v++){auto&n=K.N[v];if(n.feat<0)continue;if(K.N[n.yes].feat>=0||K.N[n.no].feat>=0)continue;
   for(int a:{K.N[n.yes].act,K.N[n.no].act}){bool ok=a>=0;for(int c:{n.yes,n.no})for(auto r:at[c])if(!has(r->m,a)){ok=false;break;}if(ok){n.feat=-1;n.act=a;K.leaves--;merged++;again=true;break;}}
   if(again)break;}}return merged;}
// ---------- play ----------
bool play(const Plan&P,const Book&K,int*reached){State S=start(P);while(S.i<(int)P.st.size()){int a=K.N[K.find(feats(P,S))].act;Mv m;if(a<0||!desc(P,S,a,m)||!apply(P,S,m,true)){if(reached)*reached=S.i;return false;}norm(P,S);}
 // verify graceful
 set<int>nu,le;for(int v=0;v<P.n;v++){nu.insert(S.lab[v]);for(int w:P.g[v])if(w>v)le.insert(abs(S.lab[v]-S.lab[w]));}if((int)nu.size()!=P.n||(int)le.size()!=P.n-1){puts("BUG");exit(1);}return true;}
static bool nocommon(const string&a,const string&b){auto mv=[](const string&s){set<string>r;size_t p=s.find("(centre:first leaf):");size_t q=s.find(" | ",p);stringstream ss(s.substr(p+20,q==string::npos?q:q-p-20));string t;while(ss>>t)r.insert(t);return r;};auto A=mv(a),B_=mv(b);for(auto&t:A)if(B_.count(t))return false;return true;}
// ---------- longest lengths first as the default; every cut order ----------
// all cut sequences (up to sym: stars that leave the same code are one choice), at most cap of them
vector<Plan> plans(const G&g,int cap){int n=g.size();vector<Plan>out;vector<char>in(n,1);vector<Step>st;vector<int>mark(n,0);
 auto deg=[&](int v){int c=0;for(int w:g[v])c+=in[w];return c;};
 auto far=[&](int s){vector<int>d(n,-1),q{s};d[s]=0;for(size_t i=0;i<q.size();i++)for(int w:g[q[i]])if(in[w]&&d[w]<0){d[w]=d[q[i]]+1;q.push_back(w);}return d;};
 function<void()>rec=[&](){if((int)out.size()>=cap)return;int s=0;while(!in[s])s++;auto d=far(s);int x=max_element(d.begin(),d.end())-d.begin();d=far(x);int y=max_element(d.begin(),d.end())-d.begin(),D=d[y];
  if(D<=2){Step b;b.joint=-1;b.c=-1;for(int v=0;v<n;v++)if(in[v]&&b.c<0&&(D<2||deg(v)>1))b.c=v;for(int w:g[b.c])if(in[w])b.L.push_back(w);
   Plan P;P.n=n;P.g=g;P.st=st;P.st.push_back(b);reverse(P.st.begin(),P.st.end());finish(P);out.push_back(P);return;}
  auto e=far(y);set<int>cs;for(int v=0;v<n;v++)if(in[v]&&(d[v]==D||e[v]==D))for(int w:g[v])if(in[w])cs.insert(w);set<string>seen;
  for(int c:cs){Step b;b.c=c;for(int w:g[c])if(in[w]){if(deg(w)==1)b.L.push_back(w);else b.joint=w;}auto keep=in;for(int v:b.L)in[v]=0;in[c]=0;
   // two choices are one only if a symmetry of the whole tree, keeping the earlier cuts, takes one to the other
   function<string(int,int)>f=[&](int v,int p){vector<string>ch;for(int w:g[v])if(w!=p)ch.push_back(f(w,v));sort(ch.begin(),ch.end());string r="("+to_string(mark[v])+(v==c?"*":"");for(auto&z:ch)r+=z;return r+")";};
   string code;for(int z:centres(g)){string q=f(z,-1);if(code.empty()||q<code)code=q;}
   if(seen.insert(code).second){st.push_back(b);for(int v:b.L)mark[v]=st.size();mark[c]=st.size();rec();for(int v:b.L)mark[v]=0;mark[c]=0;st.pop_back();}in=keep;}};
 rec();return out;}
static u newlen(const Plan&P,const State&S,const Mv&m){State A=S;apply(P,A,m,true);return A.E&~S.E;}
void keepLongest(const Plan&P,const State&S,vector<Mv>&mv){u best=0;vector<Mv>o;for(auto&m:mv){u l=newlen(P,S,m);if(l>best){best=l;o.clear();}if(l==best)o.push_back(m);}mv=o;}
// can the plan be built? greedy: every step a longest-lengths move (ties free)
bool exists(const Plan&P,bool greedy){unordered_set<string>dead;function<bool(State&)>win=[&](State&S)->bool{if(S.i==(int)P.st.size())return true;string k=key(S);if(dead.count(k))return false;vector<Mv>mv;moves(P,S,mv);if(greedy)keepLongest(P,S,mv);for(auto&m:mv){State R=S;apply(P,R,m,true);norm(P,R);if(win(R))return true;}dead.insert(k);return false;};State S=start(P);return win(S);}
string cutname(const Plan&P){string s="core "+to_string(P.st[0].L.size());map<int,int>id;int k=0;id[P.st[0].c]=k++;for(int v:P.st[0].L)id[v]=k++;for(size_t i=1;i<P.st.size();i++){s+="; "+to_string(P.st[i].L.size())+" on "+to_string(id[P.st[i].joint]);id[P.st[i].c]=k++;for(int v:P.st[i].L)id[v]=k++;}return s;}
static string edges(const G&g){string s;for(size_t i=0;i<g.size();i++)for(int j:g[i])if(j>(int)i)s+=to_string(i)+"-"+to_string(j)+" ";return s;}
void exceptions(int upto){printf("# X n, trees | fixed order: no build, no longest-first build | every order: no build, no longest-first build | (rule%s)\n",getenv("L1")?" with length 1 kept":"");
 for(int n=4;n<=upto;n++){auto V=trees(n);vector<array<int,4>>r(V.size());
  #pragma omp parallel for num_threads(4) schedule(dynamic,4)
  for(int i=0;i<(int)V.size();i++){Plan P=plan(V[i]);r[i]={!exists(P,0),!exists(P,1),0,0};if(r[i][1]){auto all=plans(V[i],400);bool a=false,b=false;for(auto&Q:all){if(!b&&exists(Q,1)){a=b=true;break;}}if(!a&&r[i][0])for(auto&Q:all)if(exists(Q,0)){a=true;break;}if(!r[i][0])a=true;r[i][2]=!a;r[i][3]=!b;}}
  int c[4]={0};for(auto&a:r)for(int j=0;j<4;j++)c[j]+=a[j];printf("X %d %zu | %d %d | %d %d\n",n,V.size(),c[0],c[1],c[2],c[3]);
  for(size_t i=0;i<V.size();i++)if(r[i][2])printf("F %d %s cuts=%zu\n",n,edges(V[i]).c_str(),plans(V[i],100000).size());int shown=0;for(size_t i=0;i<V.size();i++)if(r[i][3]&&shown<100000){Plan P=plan(V[i]);printf("E %d %s| %s\n",n,edges(V[i]).c_str(),cutname(P).c_str());shown++;}fflush(stdout);}}
// lead: the book as a move order inside a backtracking search. mode 0 random, 1 book's move first, 2 moves ranked by how often each descriptor was right
static mt19937_64 rr(11);
bool search(const Plan&P,const Book&K,const vector<int>&rank,int mode,State&S,long long&budget){if(S.i==(int)P.st.size())return true;vector<Mv>mv;moves(P,S,mv);shuffle(mv.begin(),mv.end(),rr);
 auto same=[](const Mv&a,const Mv&b){return a.c==b.c&&a.s==b.s&&a.set==b.set&&a.p==b.p;};size_t front=0;
 auto pull=[&](int a){Mv m;if(a<0||!desc(P,S,a,m))return;for(size_t i=front;i<mv.size();i++)if(same(mv[i],m)){swap(mv[i],mv[front++]);return;}};
 if(mode==1)pull(K.N[K.find(feats(P,S))].act);
 if(mode==2)for(int q=0;q<(int)rank.size()&&q<40;q++)if(rank[q]<(S.i?NA:NC))pull(rank[q]);
 if(mode==3||mode==4){ // control: longest new lengths first
  u ow=S.E;stable_sort(mv.begin(),mv.end(),[&](const Mv&a,const Mv&b){State A=S,B_=S;apply(P,A,a,true);apply(P,B_,b,true);return (A.E&~ow)>(B_.E&~ow);});}
 if(mode==4){Mv m;int a=K.N[K.find(feats(P,S))].act;if(a>=0&&desc(P,S,a,m))for(size_t i=0;i<mv.size();i++)if(same(mv[i],m)){rotate(mv.begin(),mv.begin()+i,mv.begin()+i+1);break;}}
 for(auto&m:mv){if(--budget<0)return false;State R=S;apply(P,R,m,true);norm(P,R);if(search(P,K,rank,mode,R,budget))return true;if(budget<0)return false;}return false;}
int main(int ac,char**av){if(getenv("FEATURES"))USE=atoi(getenv("FEATURES"));if(string(av[1])=="exc"){exceptions(atoi(av[2]));return 0;}int TR=atoi(av[1]),TE=atoi(av[2]);int nrand=ac>3?atoi(av[3]):200;
 vector<Row>rows;map<Key,pair<long long,int>>all;map<Key,string>ex;map<Key,int>tid;
 printf("# table: n, trees, trees with no solution in this cut order, winning positions, positions with no move in the vocabulary, new distinct rows\n");
 for(int n=2;n<=TE;n++){auto v=trees(n);vector<G>V=v;Tab T;
  #pragma omp parallel num_threads(4)
  {Tab t;
   #pragma omp for schedule(dynamic,4)
   for(int i=0;i<(int)V.size();i++)tabulate(V[i],t,i);
   #pragma omp critical
   merge(T,t);}
  long long nw=0;for(auto&x:T.rows){auto&z=all[x.first];if(!z.first){z.second=n;ex[x.first]=T.ex[x.first];tid[x.first]=T.tid[x.first];nw++;}else tid[x.first]=-1;z.first+=x.second.first;}
  printf("T %d %lld %lld %lld %lld %lld\n",n,T.trees,T.nosol,T.states,T.inexpr,nw);if(!T.inex.empty())printf("I %d %s\n",n,T.inex.c_str());fflush(stdout);}
 for(auto&x:all)rows.push_back({x.first.first,upk(x.first.second),x.second.first,x.second.second,ex[x.first],tid[x.first]});
 if(getenv("DUMP")){FILE*o=fopen(getenv("DUMP"),"w");for(auto&r:rows){fprintf(o,"%d\t%lld\t%s\t",r.n,r.w,r.ex.c_str());each(r.m,[&](int i){fprintf(o,"%d ",i);});fprintf(o,"\n");}fclose(o);}
 // (1) learn to TR, count wrong advice on larger sizes; then add rules size by size
 Book K=learn(rows,min(8,TR));printf("L upto %d rules %d conflicts %d\n",min(8,TR),K.leaves,K.conflicts);
 for(int n=min(8,TR)+1;n<=TE;n++){long long bad=0,tot=0;for(auto&r:rows)if(r.n==n){tot++;bad+=!has(r.m,K.N[K.find(r.f)].act);}
  int tree_ok=0;auto v=trees(n);for(auto&g:v){Plan P=plan(g);tree_ok+=play(P,K,0);}
  int c0=K.conflicts;int add=extend(K,rows,n);{set<int>born;for(auto&r:rows)if(r.n<=n){int v=K.find(r.f);if(K.N[v].born==n&&K.N[v].feat<0)born.insert(v);}
   map<int,set<pair<int,int>>>back;for(auto&r:rows)if(r.n<=n){int v=K.find(r.f);if(born.count(v)){back[v].insert({r.n,r.tid});if(r.tid<0)back[v].insert({-1,-1});}}
   int nd=0,rl=0,own=0;set<pair<int,int>>exc;for(auto&x:back){if(K.N[x.first].act==DF){nd++;continue;}if(x.second.size()>1)rl++;else{own++;if(x.second.begin()->first==n)exc.insert(*x.second.begin());}}
   printf("X size %d: new leaves: plain default %d, rules (two trees or more) %d, single-tree rules %d, trees of this size needing their own %zu\n",n,nd,rl,own,exc.size());}
  printf("L size %d: new rows %lld, book wrong on %lld; book solves %d of %zu trees unseen; new rules %d, total %d, new conflicts %d\n",n,tot,bad,tree_ok,v.size(),add,K.leaves,K.conflicts-c0);fflush(stdout);}
 // (2) fresh book from all sizes, distilled
 Book F=learn(rows,TE);printf("F fresh book to %d: rules %d conflicts %d\n",TE,F.leaves,F.conflicts);int m=distil(F,rows);printf("F distilled: rules %d (merged %d)\n",F.leaves,m);
 for(int n=2;n<=TE;n++){auto v=trees(n);int ok=0;for(auto&g:v){Plan P=plan(g);ok+=play(P,F,0);}printf("P %d solved %d of %zu\n",n,ok,v.size());}
 mt19937_64 rg(7);for(int n:{16,20,30,40}){int ok=0;double depth=0;for(int q=0;q<nrand;q++){G g(n);for(int i=1;i<n;i++){int p=rg()%i;g[i].push_back(p);g[p].push_back(i);}Plan P=plan(g);int r=P.st.size();ok+=play(P,F,&r);depth+=double(r)/P.st.size();}
  printf("Q random trees %d nodes: solved %d of %d; mean share of steps done %.2f\n",n,ok,nrand,depth/nrand);}
 {vector<long long>cnt(ND);for(auto&r:rows)each(r.m,[&](int i){cnt[i]++;});vector<int>rank(ND);iota(rank.begin(),rank.end(),0);sort(rank.begin(),rank.end(),[&](int a,int b){return cnt[a]>cnt[b];});
  for(int n:{16,20,24,30,36}){mt19937_64 g2(n);int ok[5]={0};for(int q=0;q<nrand;q++){G g(n);for(int i=1;i<n;i++){int p=g2()%i;g[i].push_back(p);g[p].push_back(i);}Plan P=plan(g);for(int md=0;md<5;md++){rr.seed(q);State S=start(P);long long b=2000;ok[md]+=search(P,F,rank,md,S,b);}}
   printf("B backtracking, 2000 moves, %d random trees of %d nodes: random order %d, book first %d, popular-moves first %d, longest-lengths first %d, book then longest %d\n",nrand,n,ok[0],ok[1],ok[2],ok[3],ok[4]);}}
 // (3) indistinguishable pair: smallest two rows with equal features and no common move
 {map<Feat,vector<const Row*>>by;for(auto&r:rows)by[r.f].push_back(&r);int best=999;const Row*a=0,*b=0;long long bad=0;
  for(auto&x:by){B m;m.set();for(auto r:x.second)m&=r->m;if(m.any())continue;bad++;for(auto p:x.second)for(auto q:x.second)if((!getenv("LATER")||!p->f[0])&&(p->m&q->m).none()&&nocommon(p->ex,q->ex)&&max(p->n,q->n)<best){best=max(p->n,q->n);a=p;b=q;}}
  printf("C feature classes %zu, with no common move %lld; smallest opposed pair at %d nodes\n",by.size(),bad,a?best:-1);
  if(a)for(auto p:{a,b}){printf("C  %s | good moves:",p->ex.c_str());for(int i=0;i<ND;i++)if(has(p->m,i))printf(" %d",i);printf("\n");}}
}
