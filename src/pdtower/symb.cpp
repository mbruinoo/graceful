// symb.cpp G LO [HI] [K=2] [S]: the bound of WRITEUP section 4 (d), with r (nodes when the tower leaves the zigzag lines) as an UNKNOWN whole number.  LO <= r <= HI, or r >= LO if HI is missing or 0.
// Prints every way to add G or more nodes that survives; "none" is safe for every r in the range. K = most legs on v; S: only the start with S leaves on v.
// CAPS="b c ..." (env): spiders with the long leg a and the others exactly b >= c >= ... ; prints every a for which a tower to the star exists that leaves the zigzag at r in the range (use G = 99).
// Every quantity is a*k+b, k a whole number in a range [lo,hi] (hi may be infinite), r itself = M*k+i. A comparison whose answer changes inside the range splits the range; a division or a parity splits k into residue classes.
// Where the candidates come from (A = nodes added so far, R = slots of the zigzag, its bracket of length D has left end floor((R-D)/2)):
//   one leaf of length l into gap g: rule T1 says the bracket of length l passes over g and the one of length l-1 does not. If one of them is an added bracket (or l is 1 or m), l is known up to 1.
//   Otherwise both are zigzag brackets, and g sits at their ends: 2g = R-l+c, 1<=c<=3A+1, or 2g = R+l+c, -A<=c<=2A.
//   two leaves, lengths L1<L2: the same at L1, and the same with l = L2-1, for one of the two gaps each.
// Conditions tested on a candidate are necessary ones only (all added brackets, and the zigzag brackets near the new gaps and near the new lengths). For a single small r the whole line is tested.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <set>
#include <map>
#include <string>
#include <algorithm>
using namespace std;typedef long long ll;const ll INF=4e18;
struct A{ll a,b;};static A operator+(A x,A y){return{x.a+y.a,x.b+y.b};}static A operator-(A x,A y){return{x.a-y.a,x.b-y.b};}static A operator+(A x,ll c){return{x.a,x.b+c};}static A operator-(A x,ll c){return{x.a,x.b-c};}
static A operator*(ll s,A x){return{s*x.a,s*x.b};}
static ll lo_,hi_;           // range of k now
static ll spl;static int par2;  // request: split after k = spl / split k by parity
static ll fl(ll p,ll q){ll d=p/q;return d*q>p?d-1:d;}
struct Stop{};
static int sg(A x){ // sign on the whole range or a request to split
  if(x.a==0)return (x.b>0)-(x.b<0);
  if(lo_==hi_){ll v=x.a*lo_+x.b;return(v>0)-(v<0);}
  ll a=x.a,b=x.b;int s=1;if(a<0){a=-a;b=-b;s=-1;} // a*k+b increasing; zero at -b/a
  ll z=fl(-b,a);bool ex=z*a==-b;              // negative for k<z (or k<=z if not exact)
  ll neg=ex?z-1:z;                             // last k with a*k+b<0
  if(lo_>neg+(ex?1:0))return s;if(hi_!=INF&&hi_<=neg)return -s;if(ex&&lo_==z&&hi_==z)return 0;
  if(lo_<=neg)spl=neg;else spl=z;throw Stop();}
static bool lt(A x,A y){return sg(x-y)<0;}static bool le(A x,A y){return sg(x-y)<=0;}static bool eq(A x,A y){return sg(x-y)==0;}
static A half(A x){if(lo_==hi_)return{0,fl(x.a*lo_+x.b,2)};if(x.a&1){par2=1;throw Stop();}return{x.a/2,fl(x.b,2)};} // floor
struct St{ll M,i,lo,hi;A R;int added,vd;vector<vector<A>>H;vector<A>tip;vector<pair<A,A>>nw;string path;int grow;vector<int>leg;}; // nw: (inner end, outer end) slots of added brackets, left end first
static int G,K=2;static ll states=0,cands=0,surv=0,maxsplit=0;static map<int,ll>byA;static set<string>seen;static vector<string>found;static vector<int>cap;static int best=0,startsp=0;static ll bestr=0;
static void sub(St&s,ll d,ll j,vector<A*>ex){auto f=[&](A&x){x={x.a*d,x.a*j+x.b};};f(s.R);for(auto&h:s.H)for(auto&x:h)f(x);for(auto&x:s.tip)f(x);for(auto&p:s.nw){f(p.first);f(p.second);}for(auto x:ex)f(*x);
  s.i+=s.M*j;s.M*=d;s.lo=-fl(-(s.lo-j),d);if(s.hi!=INF)s.hi=fl(s.hi-j,d);}
static A sh(A x,const vector<A>&g){A y=x;for(auto&q:g)if(le(q,x))y=y+1;return y;}
struct Cand{int n;int att[2];int side[2];A g[2];}; // att: tip index or -1 = v
static bool check(const St&s,const Cand&c,St&o){ // necessary conditions; fills the next state
  int j=c.n;A m=s.R+(ll)(s.added+0);// slots now: r + added, r = R + spares; use nodes count below
  A r={s.M,s.i};m=r+s.added;vector<A>g(c.g,c.g+j);
  for(auto&x:g)if(lt(x,{0,1})||lt(m,x))return false;if(j==2&&lt(g[1],g[0]))return false;
  A n[2]={g[0],j==2?g[1]+1:A{0,0}};A p[2],l[2];
  for(int q=0;q<j;q++){p[q]=c.att[q]<0?A{0,0}:sh(s.tip[c.att[q]],g);A d=n[q]-p[q];int z=sg(d);if(z==0||(z>0)!=(c.side[q]>0))return false;l[q]=z>0?d:A{0,0}-d;}
  A L1=l[0],L2=l[0];if(j==2){int z=sg(l[0]-l[1]);if(z==0)return false;if(z>0)L1=l[1];else L2=l[1];}
  o.grow=s.grow;o.leg=s.leg;for(int q=0;q<j;q++){if(c.att[q]<0)o.leg.push_back(1);else if(c.att[q]==0)o.grow++;else o.leg[c.att[q]-1]++;}
  if(cap.size()){vector<int>z=o.leg;sort(z.rbegin(),z.rend());for(size_t q=0;q<z.size();q++)if(z[q]>cap[q])return false;}
  auto rule=[&](A old,int cr){if(j==1)return lt(old,L1)?cr==0:cr==1;if(lt(old,L1))return cr==0;if(le(L2,old+1))return cr==2;A w=old+cr;return !eq(w,L1)&&!eq(w,L2);};
  o.nw.clear();vector<A>NL;
  for(auto&b:s.nw){A x=sh(b.first,g),y=sh(b.second,g);A od=b.second-b.first,nd=y-x;int cr=(int)((nd-od).b);if(!rule(od,cr))return false;o.nw.push_back({x,y});NL.push_back(nd);}
  auto orig=[&](A D,A&od,A&nd)->bool{ // zigzag bracket of start length D: length before and after this step
    if(lt(D,{0,1})||lt(s.R-1,D))return false;A x=half(s.R-D),y=x+D;for(auto&h:s.H){x=sh(x,h);y=sh(y,h);}od=y-x;nd=sh(y,g)-sh(x,g);return true;};
  int B=s.added;
  for(int q=0;q<j;q++)for(int k=0;k<=B+3;k++){A D=(q?L2:L1)-(ll)k,od,nd;if(orig(D,od,nd)){if(!rule(od,(int)((nd-od).b)))return false;}}
  for(auto&x:NL)for(int k=0;k<=B+j;k++){A od,nd;if(orig(x-(ll)k,od,nd)&&eq(nd,x))return false;}
  for(int q=0;q<j;q++){A x=c.g[q]; // number of start slots in front of the gap
    for(int h=(int)s.H.size()-1;h>=0;h--){auto&hg=s.H[h];int cnt=0;for(size_t e=0;e<hg.size();e++)if(lt(hg[e]+(ll)e,x))cnt++;x=x-(ll)cnt;}
    vector<A>v;for(int d=-5;d<=5;d++){A D=s.R-2*x+(ll)d;int z=sg(D);if(z==0)continue;if(z<0)D=A{0,0}-D;A od,nd;if(!orig(D,od,nd))continue;if(!rule(od,(int)((nd-od).b)))return false;v.push_back(nd);}
    int dz=0;for(size_t a=0;a<v.size();a++)for(size_t b=0;b<a;b++)if(eq(v[a],v[b]))dz++;
    if(dz){bool cen=false;A z=s.R-2*x;if(lt({0,-12},z)&&lt(z,{0,12}))cen=true;if(!cen)return false;}} // near the centre the same bracket is met from both sides
  o.M=s.M;o.i=s.i;o.lo=lo_;o.hi=hi_;o.R=s.R;o.added=s.added+j;o.vd=s.vd;o.H=s.H;o.H.push_back(g);o.tip.clear();for(auto&t:s.tip)o.tip.push_back(sh(t,g));
  bool canon=s.added==0;
  for(int q=0;q<j;q++){if(c.att[q]<0){o.vd++;o.tip.push_back(n[q]);if(canon&&lt(c.g[q],s.R))canon=false;}else{o.tip[c.att[q]]=n[q];if(canon&&!(c.att[q]==0&&eq(l[q],{0,1})))canon=false;}
    o.nw.push_back(c.side[q]>0?make_pair(p[q],n[q]):make_pair(n[q],p[q]));}
  if(canon)return false; // again a zigzag line (new leaves of v among the spares, new node of length 1 at the tip)
  if(lo_==hi_){ll r0=s.M*lo_+s.i;if(r0<=4000){ // whole line
      int N=(int)r0+o.added;vector<char>u(N+1,0);auto put=[&](ll d){if(d<1||d>=N||u[d])return false;u[d]=1;return true;};for(auto&b:o.nw)if(!put((b.second-b.first).a*lo_+(b.second-b.first).b))return false;
      ll R0=s.R.a*lo_+s.R.b;vector<vector<ll>>h;for(auto&v:o.H){h.push_back({});for(auto&x:v)h.back().push_back(x.a*lo_+x.b);}
      for(ll D=1;D<R0;D++){ll x=(R0-D)/2,y=x+D;for(auto&v:h){int a=0,b=0;for(ll q:v){a+=q<=x;b+=q<=y;}x+=a;y+=b;}if(!put(y-x))return false;}}}
  return true;}
static void go(const St&s);
static void eval(St s,Cand c){ // range splitting
  if(s.hi!=INF&&s.lo>s.hi)return;cands++;lo_=s.lo;hi_=s.hi;spl=0;par2=0;St o;
  try{if(!check(s,c,o))return;}
  catch(Stop){if(par2){for(int j=0;j<2;j++){St t=s;Cand d=c;sub(t,2,j,d.n==2?vector<A*>{&d.g[0],&d.g[1]}:vector<A*>{&d.g[0]});eval(t,d);}return;}
    ll z=spl;maxsplit=max(maxsplit,s.M*z+s.i);St t=s;t.hi=z;eval(t,c);t=s;t.lo=z+1;eval(t,c);return;}
  // a new line
  char b[200];string key;auto w=[&](A x){if(o.lo==o.hi)x={0,x.a*o.lo+x.b};snprintf(b,200,"%lld,%lld;",x.a,x.b);key+=b;};
  if(o.lo==o.hi){snprintf(b,200,"r%lld|",o.M*o.lo+o.i);}else snprintf(b,200,"%lld,%lld,%lld,%lld|",o.M,o.i,o.lo,o.hi);key+=b;for(auto&h:o.H){for(auto&x:h)w(x);key+="/";}vector<string>es;{string k0=key;for(auto&t:o.tip){key.clear();w(t);es.push_back(key);}sort(es.begin(),es.end());key=k0;for(auto&e:es)key+=e;es.clear();}{string k0=key;key.clear();for(auto&e:o.nw){w(e.first);w(e.second);es.push_back(key);key.clear();}sort(es.begin(),es.end());key=k0;for(auto&e:es)key+=e;}snprintf(b,200,"R%d",(int)s.tip.size());key+=b;
  if(!seen.insert(key).second)return;
  surv++;byA[o.added]++;
  if(o.added>best||(o.added==best&&o.lo==o.hi)){best=max(best,o.added);bestr=o.M*o.lo+o.i;}
  for(int q=0;q<c.n;q++){snprintf(b,200," %s%s@%lldk%+lld",c.att[q]<0?"v":("t"+to_string(c.att[q])).c_str(),c.side[q]>0?">":"<",c.g[q].a,c.g[q].b);o.path+=b;}o.path+=";";
  if(cap.size()){vector<int>z=o.leg;sort(z.rbegin(),z.rend());if(z==cap){ll c0=o.i-1-(o.H.empty()?0:0)-startsp+o.grow;if(o.lo==o.hi)printf("a = %lld\n",o.M*o.lo+c0);else printf("a = %lldk%+lld, k from %lld to %s\n",o.M,c0,o.lo,o.hi==INF?"infinity":to_string(o.hi).c_str());}}
  if(o.added>=G){snprintf(b,200,"r = %lldk%+lld, k from %lld to %s:",o.M,o.i,o.lo,o.hi==INF?"infinity":to_string(o.hi).c_str());found.push_back(b+o.path);if(found.size()<=20){printf("  %d nodes added: %s\n",o.added,found.back().c_str());fflush(stdout);}return;}
  go(o);}
static void solve(const St&s,Cand c,ll d0,A n0,ll d1,A n1){ // d0*g0 = n0 (and d1*g1 = n1), d > 0
  if(c.n==1){d1=1;n1={0,0};}
  auto ok=[&](A x,ll d){return x.a%d==0;};
  if(ok(n0,d0)&&ok(n1,d1)){if(n0.b%d0||n1.b%d1)return;c.g[0]={n0.a/d0,n0.b/d0};c.g[1]={n1.a/d1,n1.b/d1};eval(s,c);return;}
  ll d=max(d0,d1);if(max(d0,d1)%min(d0,d1))d=d0*d1; 
  for(ll j=0;j<d;j++){A x={n0.a*d,n0.a*j+n0.b},y={n1.a*d,n1.a*j+n1.b};if(x.b%d0||y.b%d1)continue;St t=s;sub(t,d,j,{});c.g[0]={x.a/d0,x.b/d0};c.g[1]={y.a/d1,y.b/d1};eval(t,c);}}
static void go(const St&s){
  states++;int B=s.added;A r={s.M,s.i},m=r+B;vector<A>kn={{0,1},m};for(auto&b:s.nw){kn.push_back(b.second-b.first);kn.push_back(b.second-b.first+1);}
  vector<int>at;for(size_t i=0;i<s.tip.size();i++)at.push_back(i);if(s.vd<K)at.push_back(-1);
  auto T=[&](int a){return a<0?A{0,0}:s.tip[a];};
  auto fits=[&](int a,int b){if(cap.empty())return true;vector<int>z=s.leg;for(int q:{a,b}){if(q==-1)z.push_back(1);else if(q>0)z[q-1]++;}sort(z.rbegin(),z.rend());if(z.size()>cap.size())return false;for(size_t q=0;q<z.size();q++)if(z[q]>cap[q])return false;return true;};
  for(int a:at)for(int sd:{1,-1}){if(a<0&&sd<0)continue;if(!fits(a,0))continue;A t=T(a);Cand c;c.n=1;c.att[0]=a;c.side[0]=sd; // l = sd*(g - t) + (sd<0)
    A cst=sd>0?A{0,0}-t:t+1;                                                                        // l = sd*g + cst
    for(auto&k:kn)solve(s,c,1,sd*(k-cst),1,{0,0});
    for(int w:{-1,1})for(int e=(w<0?1:-B);e<=(w<0?3*B+1:2*B);e++){ll co=2-w*sd;solve(s,c,co,s.R+w*cst+(ll)e,1,{0,0});}} // 2g = R + w*l + e
  for(int a:at)for(int b:at){if(a==b&&!(a<0&&s.vd+2<=K))continue;if(!fits(a,b))continue;
    for(int s1=0;s1<3;s1++)for(int s2=0;s2<3;s2++){ // shift of the old end of node 1 (0: right of it; 1,2: left) and of node 2 (0,1: right; 2: left)
      if((a<0&&s1)||(b<0&&s2==2)||(b<0&&s2==1))continue;Cand c;c.n=2;c.att[0]=a;c.att[1]=b;c.side[0]=s1?-1:1;c.side[1]=s2==2?-1:1;
      A k1=(ll)(-c.side[0])*(T(a)+(ll)s1),k2=(ll)c.side[1]*(A{0,1}-T(b)-(ll)s2);           // l1 = side1*g1 + k1, l2 = side2*g2 + k2
      struct E{ll x,y;A z;};                                                                   // x*g1 + y*g2 = z
      for(int pm=0;pm<2;pm++){vector<E>e[2];                                                    // pm: node 1 has the shorter (0) or longer (1) bracket
        for(int h=0;h<2;h++){int q=pm^h;ll sq=c.side[q];A kq=(q?k2:k1)-(ll)h;                  // l = sq*g_q + kq, minus 1 for the longer one
          for(auto&k:kn)e[h].push_back(q?E{0,1,sq*(k-kq)}:E{1,0,sq*(k-kq)});
          for(int gi=0;gi<2;gi++)for(int w:{-1,1})for(int f=(w<0?1:-B);f<=(w<0?3*B+1:2*B);f++){ll x=gi==0?2:0,y=gi==1?2:0;(q?y:x)-=w*sq;e[h].push_back({x,y,s.R+w*kq+(ll)f});}}
        for(auto&u:e[0])for(auto&v:e[1]){ll d=u.x*v.y-u.y*v.x;if(!d){printf("degenerate\n");exit(1);}A n0=v.y*u.z-u.y*v.z,n1=u.x*v.z-v.x*u.z;if(d<0){d=-d;n0=-1*n0;n1=-1*n1;}solve(s,c,d,n0,d,n1);}}}}}
int main(int c,char**v){G=atoi(v[1]);ll lo=atoll(v[2]),hi=c>3?atoll(v[3]):0;if(c>4)K=atoi(v[4]);if(getenv("CAPS")){char*e=getenv("CAPS");while(*e){cap.push_back(strtol(e,&e,10));while(*e==' ')e++;}K=cap.size()+1;}if(!hi)hi=INF;
  for(int sp=0;sp<K;sp++)if(c<=5||atoi(v[5])==sp)for(int pr=0;pr<2;pr++){St s;s.M=2;s.i=pr;s.lo=-fl(-(lo-pr),2);s.hi=hi==INF?INF:fl(hi-pr,2);if(hi!=INF&&s.lo>s.hi)continue;A r={2,pr};s.R=r-(ll)sp;s.added=0;s.vd=1+sp;s.grow=0;s.leg.assign(sp,1);startsp=sp;
    ll q=pr-sp;A t=q%2==0?A{1,q/2}:A{1,fl(q-1,2)};s.tip={t};for(int i=0;i<sp;i++){A x=s.R+(ll)i;s.tip.push_back(x);s.nw.push_back({{0,0},x});}
    go(s);}
  printf("r from %lld to %s, at most %d legs on v: %s with %d or more nodes added (%zu); most added %d; lines by nodes added:",lo,hi==INF?"infinity":to_string(hi).c_str(),K,found.empty()?"none":"SOME",G,found.size(),best);for(auto&x:byA)printf(" %d:%lld",x.first,x.second);
  printf("; %lld candidates\n",cands);}
