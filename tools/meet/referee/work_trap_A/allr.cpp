// allr.cpp LO [HI] [K=2] [GMAX=99]: every way to leave a zigzag line, r = number of nodes when it is left, for ALL r in LO..HI (HI = 0: no upper end). Referee's own method, not that of symb.cpp.
// Entry lemma (trap_A.md, step d): R = nodes of the bare zigzag. A new node in old gap g (1..R) enters the nested zigzag brackets at length E(g) = R-2g+1 (2g<=R, "left") or 2g-R ("right").
//   With all added nodes sorted by E, E_1<=...<=E_A, the line is graceful iff the added brackets have exactly the lengths E_i+i-1, i = 1..A.
// So a type = (place in the row of added nodes, place in the E order, which E_i+i-1 is its length) gives linear equations for the new gaps; the determinants are never 0, so the gaps are affine in R.
// Nothing is split and nothing is estimated: a family is (affine gaps, interval of R, residue class of R), cut down by each equation and inequality of its type.
// env CAPS="7 1": the legs other than the zigzag leg may not outgrow these; prints families where they are exactly these.   env DUMP=1: prints every family (read by cmp.py).
#include <bits/stdc++.h>
using namespace std;typedef long long ll;typedef __int128 LL;const ll INF=1LL<<60;
static ll chk(LL x){if(x>(LL)1e17||x<-(LL)1e17){puts("overflow");exit(2);}return(ll)x;}
struct F{ll p,q,d;};// (p R + q)/d, d>0
static F mk(LL p,LL q,LL d){if(d<0){p=-p;q=-q;d=-d;}LL a=p<0?-p:p,b=q<0?-q:q,g=d;for(LL x:{a,b}){while(x){LL t=g%x;g=x;x=t;}}return{chk(p/g),chk(q/g),chk(d/g)};}
static F operator+(F x,F y){return mk((LL)x.p*y.d+(LL)y.p*x.d,(LL)x.q*y.d+(LL)y.q*x.d,(LL)x.d*y.d);}static F operator*(ll s,F x){return mk((LL)s*x.p,(LL)s*x.q,x.d);}static F operator-(F x,F y){return x+(-1)*y;}static F operator+(F x,ll c){return x+F{0,c,1};}
static F dv(F x,ll d){return mk(x.p,x.q,(LL)x.d*d);}
struct Dom{ll lo,hi,m,c;// R in [lo,hi], R = c mod m
  bool tight(){ll t=((c-lo)%m+m)%m;lo+=t;if(hi<INF)hi-=(((hi-c)%m)+m)%m;return lo<=hi;}
  bool ge(F x){if(x.p==0)return x.q>=0;if(x.p>0){ll z=-x.q;ll k=z>=0?(z+x.p-1)/x.p:-((-z)/x.p);lo=max(lo,k);}else{ll P=-x.p,z=x.q;if(z<0)return false;hi=min(hi,z/P);}return lo<=hi&&tight();}
  bool eq(F x){if(x.p==0)return x.q==0;if(x.q%x.p)return false;ll v=-x.q/x.p;if(v<lo||v>hi||((v-c)%m))return false;lo=hi=v;return true;}
  bool in(F x){if(x.d==1)return true;ll d=x.d;for(ll t=0;t<d;t++){LL v=(LL)x.p*(c+(LL)m*t)+x.q;if(v%d==0){ // least t; the class is t + (d/gcd(p m,d))
        ll g=__gcd(chk((LL)llabs(x.p)%d*(m%d)%d),d);c=chk(c+(LL)m*t);m=chk((LL)m*(d/g));c%=m;return tight();}}return false;}};
struct N{F g;bool left;int par;};// par: -1 v, -2 zigzag tip, else index into nodes (by birth)
struct S{vector<N>n;vector<int>row,ord;vector<int>tips;vector<int>leg;Dom D;int vd,sp;string path;};
static int K,GM;static F Rf{1,0,1},T;static vector<int>caps;static set<string>seen;static map<int,ll>cnt;static map<int,vector<string>>top;static int best=0;static bool dump;static ll steps=0;
static F E(const N&x){return x.left?Rf-2*x.g+1:2*x.g-Rf;}
static bool capok(vector<int>l){if(caps.empty())return true;l.erase(l.begin());sort(l.rbegin(),l.rend());if(l.size()>caps.size())return false;for(size_t i=0;i<l.size();i++)if(l[i]>caps[i])return false;return true;}
static string show(const S&s){string o;for(size_t i=0;i<s.n.size();i++){auto&x=s.n[i];char b[120];F g=x.g;if(s.D.lo==s.D.hi)g=mk(0,(LL)g.p*s.D.lo+g.q,g.d);snprintf(b,120," %d:(%lld*R%+lld)/%lld",x.par,g.p,g.q,g.d);o+=b;}return o;}
static void go(const S&s,int added);
static vector<F> lens(const S&s){int A=s.n.size(),L=0;vector<F>pos(A);for(int i=0;i<A;i++){pos[s.row[i]]=s.n[s.row[i]].g+i;L+=s.n[i].left;}F tp=T+L;vector<int>at(A);for(int i=0;i<A;i++)at[s.row[i]]=i;vector<F>l(A);
  for(int i=0;i<A;i++){int p=s.n[i].par;if(p==-1)l[i]=pos[i];else if(p==-2)l[i]=s.n[i].left?tp-pos[i]:pos[i]-tp;else l[i]=at[i]<at[p]?pos[p]-pos[i]:pos[i]-pos[p];}return l;}
static void match(S&s,const vector<F>&l,const vector<F>&miss,size_t i,unsigned used,int added){ // every remaining added bracket gets one of the missing lengths
  if(i==l.size()){ // done: s.D holds exactly the R of this type
    bool open=false;{int A=s.n.size();int tipc=0,vl=0;for(int q=0;q<A;q++){if(s.n[q].par==-1&&s.n[q].g.p==1&&s.n[q].g.q==0&&s.n[q].g.d==1)vl++;else if(s.n[q].par==-2){Dom D=s.D;if(D.eq(E(s.n[q])-F{0,1,1})&&D.lo==s.D.lo&&D.hi==s.D.hi)tipc++;}}
      if(vl+tipc==A)open=true;else if(s.D.lo==s.D.hi&&added<=2){int k=0;for(int q=0;q<A;q++){ll R=s.D.lo;F g=s.n[q].g;ll G=(g.p*R+g.q)/g.d;if(s.n[q].par==-1&&G==R)k++;else if(s.n[q].par==-2){F e=E(s.n[q]);if((e.p*R+e.q)/e.d==1)k++;}}if(k==A)open=true;}}
    if(open)return;
    string key=to_string(s.D.lo)+","+to_string(s.D.hi)+","+to_string(s.D.m)+","+to_string(s.D.c)+"|"+to_string(s.sp)+show(s)+" row";for(int x:s.row)key+=" "+to_string(x);
    if(!seen.insert(key).second)return;cnt[added]++;best=max(best,added);if(top[added].size()<4)top[added].push_back(key);if(dump)printf("F %d %s\n",added,key.c_str());
    if(caps.size()){auto z=s.leg;ll a=z[0];z.erase(z.begin());sort(z.rbegin(),z.rend());if(z==caps){printf("tower: a = R%+lld, R in [%lld,%s] mod %lld = %lld\n",a,s.D.lo,s.D.hi>=INF/2?"inf":to_string(s.D.hi).c_str(),s.D.m,s.D.c);fflush(stdout);}}
    if(added<GM)go(s,added);return;}
  for(size_t j=0;j<miss.size();j++)if(!(used>>j&1)){Dom D=s.D;if(!s.D.eq(l[i]-miss[j])){s.D=D;continue;}match(s,l,miss,i+1,used|1u<<j,added);s.D=D;}}
struct Pl{int i,k;bool left;};// place in row, place in E order, among the old added nodes
static void finish(S t,int j,int added){ // gaps of the new nodes solved: put every inequality, then all lengths
  int A=t.n.size();for(int q=A-j;q<A;q++){auto&x=t.n[q];if(!t.D.in(x.g))return;if(x.left){if(!t.D.ge(x.g+(-1))||!t.D.ge(Rf-2*x.g))return;}else if(!t.D.ge(2*x.g-Rf+(-1))||!t.D.ge(Rf-x.g))return;}
  for(int i=0;i+1<A;i++){if(!t.D.ge(t.n[t.row[i+1]].g-t.n[t.row[i]].g))return;if(!t.D.ge(E(t.n[t.ord[i+1]])-E(t.n[t.ord[i]])))return;}
  auto l=lens(t);for(auto&x:l){Dom D=t.D;if(!D.ge(x+(-1)))return;t.D=D;}vector<F>miss;for(int i=0;i<A;i++)miss.push_back(E(t.n[t.ord[i]])+i);match(t,l,miss,0,0,added);}
static void go(const S&s,int added){steps++;int A=s.n.size(),L=0;for(auto&x:s.n)L+=x.left;vector<Pl>P;
  for(int i=0;i<=A;i++)for(int k=0;k<=A;k++)for(int left=0;left<2;left++){if(left?i>L:i<L)continue;Dom D=s.D;auto eg=[&](int o){F e=E(s.n[o]);return left?dv(Rf+1-e,2):dv(Rf+e,2);}; // g with that entry length on this side
      vector<F>lo{left?F{0,1,1}:dv(Rf+1,2)},hi{left?dv(Rf,2):Rf};if(i)lo.push_back(s.n[s.row[i-1]].g);if(i<A)hi.push_back(s.n[s.row[i]].g);if(k)(left?hi:lo).push_back(eg(s.ord[k-1]));if(k<A)(left?lo:hi).push_back(eg(s.ord[k]));
      bool ok=true;for(auto&a:lo)for(auto&b:hi)if(ok&&!D.ge(b-a))ok=false;if(ok)P.push_back({i,k,(bool)left});}
  vector<int>par=s.tips;if(s.vd<K)par.push_back(-1);
  auto grow=[&](S&t,int p){int id=t.n.size()-1;if(p==-1){t.vd++;t.tips.push_back(id);t.leg.push_back(1);}else for(size_t q=0;q<t.tips.size();q++)if(t.tips[q]==p){t.tips[q]=id;t.leg[q]++;break;}};
  // the length of a node as (sgn*g + const) is read off by setting the new gaps to 0 and to 1
  for(int p:par)for(auto&a:P){S t=s;t.n.push_back({F{0,0,1},a.left,p});t.row.insert(t.row.begin()+a.i,A);t.ord.insert(t.ord.begin()+a.k,A);grow(t,p);if(!capok(t.leg))break;
      F c0=lens(t)[A];t.n[A].g={0,1,1};F c1=lens(t)[A]-c0;int e=a.left?-2:2;F e0=a.left?Rf+1:(-1)*Rf;
      for(int m=0;m<=A;m++){ // length = E_m + m
        ll co=c1.q;F rhs;if(t.ord[m]==A){co-=e;rhs=e0+m-c0;}else rhs=E(s.n[t.ord[m]])+m-c0;if(!co){puts("degenerate");exit(1);}S u=t;u.n[A].g=dv(rhs,co);finish(u,1,added+1);}}
  for(size_t x=0;x<par.size();x++)for(size_t y=x;y<par.size();y++){if(x==y&&!(par[x]==-1&&s.vd+2<=K))continue;{S t=s;t.n.push_back({F{0,0,1},true,par[x]});grow(t,par[x]);t.n.push_back({F{0,0,1},true,par[y]});grow(t,par[y]);if(!capok(t.leg))continue;}
    for(auto&a:P)for(auto&b:P)for(int o1=0;o1<(a.i==b.i?2:1);o1++)for(int o2=0;o2<(a.k==b.k?2:1);o2++){S t=s;t.n.push_back({F{0,0,1},a.left,par[x]});grow(t,par[x]);t.n.push_back({F{0,0,1},b.left,par[y]});grow(t,par[y]);
        auto put=[&](vector<int>&v,int i,int j,int o){bool f=i<j||(i==j&&!o);if(f){v.insert(v.begin()+j,A+1);v.insert(v.begin()+i,A);}else{v.insert(v.begin()+i,A);v.insert(v.begin()+j,A+1);}};put(t.row,a.i,b.i,o1);put(t.ord,a.k,b.k,o2);
        if(a.i==b.i&&a.left!=b.left&&(o1==0)!=a.left)continue;
        auto l0=lens(t);F c[2]={l0[A],l0[A+1]};ll sg[2];for(int q=0;q<2;q++){t.n[A+q].g={0,1,1};sg[q]=(lens(t)[A+q]-c[q]).q;t.n[A+q].g={0,0,1};}
        ll e[2]={a.left?-2:2,b.left?-2:2};F e0[2]={a.left?Rf+1:(-1)*Rf,b.left?Rf+1:(-1)*Rf};
        for(int m=0;m<A+2;m++)for(int k=0;k<A+2;k++)if(m!=k){ll M[2][2]={{sg[0],0},{0,sg[1]}};F h[2];int w[2]={m,k};for(int q=0;q<2;q++){int z=t.ord[w[q]];if(z>=A){M[q][z-A]-=e[z-A];h[q]=e0[z-A]+w[q]-c[q];}else h[q]=E(s.n[z])+w[q]-c[q];}
            ll d=M[0][0]*M[1][1]-M[0][1]*M[1][0];if(!d){puts("degenerate");exit(1);}S u=t;u.n[A].g=dv(M[1][1]*h[0]-M[0][1]*h[1],d);u.n[A+1].g=dv(M[0][0]*h[1]-M[1][0]*h[0],d);finish(u,2,added+2);}}}}
int main(int c,char**v){ll lo=atoll(v[1]),hi=c>2?atoll(v[2]):0;if(!hi)hi=INF;K=c>3?atoi(v[3]):2;GM=c>4?atoi(v[4]):99;dump=getenv("DUMP");if(getenv("CAPS")){stringstream q(getenv("CAPS"));int x;while(q>>x)caps.push_back(x);K=caps.size()+1;}
  for(int sp=0;sp<K;sp++)for(int pr=0;pr<2;pr++){T=pr?mk(1,-1,2):mk(1,0,2);S s;s.D={lo-sp,hi>=INF?INF:hi-sp,2,pr};if(!s.D.tight())continue;s.tips={-2};s.leg={-1};s.sp=sp;s.vd=1+sp;for(int i=0;i<sp;i++){s.n.push_back({Rf,false,-1});s.row.push_back(i);s.ord.push_back(i);s.tips.push_back(i);s.leg.push_back(1);}if(capok(s.leg))go(s,0);}
  printf("K=%d r>=%lld: most nodes added %d; families by nodes added:",K,lo,best);for(auto&x:cnt)printf(" %d:%lld",x.first,x.second);printf("; lines expanded %lld\n",steps);if(!dump)for(auto&x:top[best])printf("  %s\n",x.c_str());}
