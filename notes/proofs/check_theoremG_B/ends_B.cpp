// Lemma 3W of theoremG_B.md (sections 5.2 to 5.6) as ONE piece, in original units, with all four remainders.
// Written from the page, before any earlier program of this theorem was opened.
// As on the page: J, W >= 5JR, tolerance W/(20J), closing, one place per component, tasks, loose sites, conversions,
// parity of the helpers, reverse matching.
// Scaled: T=64S in place of 4096S, windows wider, remainders mod 12 in place of 48, nodes of A placed by closing in
// [.70T,.71T] (free at this scale), places 2^10 where y' begins kept, suppliers s/4096. Shares z are dealt evenly over the
// components sorted by type: a random choice errs by about sqrt(h), which is more than mu at this size.
// The middle (depth > 3R) is kept as a list of used entries; the matching is checked through prefix counts and block by block
// on samples and at the worst places.
// CONTROL=1 in the environment: the helpers in W are forgotten in the parity; about half of the runs must then fail.
// usage: ends_B seed S h kind   kind: 0 v in A, start S1; 1 v not in A (low and high exchanged); 2,3 the same with S2
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef vector<int> vi;
mt19937_64 rng; ll rnd(ll n){return (ll)(rng()%(unsigned long long)n);}
#define CHECK(c,msg) do{ if(!(c)){ printf("FAIL %s (line %d)\n",msg,__LINE__); exit(1);} }while(0)
int h; vector<vi> adj; vector<char> col,site,inC; vi cn; vector<ll> pile,num; ll N,a,b,Q,R,W,S,T,mu; int r_;
ll X; vector<bool> ul,uh,os_,od; // used: low numbers, high numbers by outer depth, short lengths, deficits
struct Hash{ vector<ll> t; ll mask; size_t n=0; void init(int b){ t.assign(1LL<<b,-1); mask=(1LL<<b)-1; } size_t pos(ll k){ size_t i=((unsigned long long)k*0x9E3779B97F4A7C15ULL>>20)&mask; while(t[i]>=0&&t[i]!=k) i=(i+1)&mask; return i; } bool has(ll k){ return t[pos(k)]==k; } void add(ll k){ t[pos(k)]=k; n++; CHECK((ll)n*10<mask*8,"hash full"); } } H_;
bool G_(vector<bool>&A,ll i,int k){ return i<(ll)A.size()? (bool)A[i]:H_.has(i*4+k); } void P_(vector<bool>&A,ll i,int k){ if(i<(ll)A.size()) A[i]=1; else H_.add(i*4+k); }
bool usedNum(ll x){ return x<N-x? G_(ul,x,0):G_(uh,N-x,1); } void markNum(ll x){ CHECK(!usedNum(x),"number twice"); if(x<N-x) P_(ul,x,0); else P_(uh,N-x,1); }
bool usedLen(ll l){ return l<N-l? G_(os_,l,2):G_(od,N-l,3); } void markLen(ll l){ CHECK(l>0&&!usedLen(l),"length twice"); if(l<N-l) P_(os_,l,2); else P_(od,N-l,3); }
vector<pair<int,ll>> leaves; vector<ll> left_;
void leaf(int p,ll x){ leaves.push_back({p,x}); left_[p]--; markNum(x); markLen(llabs(x-num[p])); }
vi order_; const ll ZW=1100; int special_odd=-1, oddpar=0; int extras=0;
void put(int x,ll n){ CHECK(num[x]<0,"node twice"); num[x]=n; markNum(n); for(int y:adj[x]) if(num[y]>=0) markLen(llabs(n-num[y])); inC[x]=1; order_.push_back(x); for(int y:adj[x]) cn[y]++; }
void extra(int x){ // closing node, removed node or the odd node
  vi nb; for(int y:adj[x]) if(num[y]>=0) nb.push_back(y); CHECK(nb.size()<=12,"many neighbours");
  ll lo,hi,st; if(col[x]==0){ lo=(ll)(.70*T)+1; hi=(ll)(.71*T); st=4;} else { lo=(ll)(.39*T)+1; hi=lo+ZW; st=12; }
  ll cls=r_; for(ll z=lo;z<hi;z++){ ll zz=z; if(((z-cls)%st+st)%st) continue;
    if(x==special_odd && (((N-zz)%2+2)%2)!=oddpar) zz++;
    ll n=N-zz; if(usedNum(n)) continue; bool ok=1; vector<ll> L; for(int y:nb){ ll l=llabs(n-num[y]); if(l==0||usedLen(l)) ok=0; L.push_back(l);} sort(L.begin(),L.end()); for(size_t i=1;i<L.size();i++) if(L[i]==L[i-1]) ok=0;
    if(ok){ put(x,n); extras++; return; } }
  CHECK(0,"no place for an extra node"); }
size_t qpos=0;
void closeset(){ for(;;){ bool any=0; for(;qpos<order_.size();qpos++) for(int y:adj[order_[qpos]]) if(!inC[y]&&cn[y]>=2){ extra(y); any=1; } if(!any) break; } }
int main(int c_,char**v_){ ll seed=atoll(v_[1]); S=atoll(v_[2]); ll htarget=atoll(v_[3]); int kind=atoi(v_[4]); rng.seed(seed);
  T=64*S; mu=S/400; const ll J=1LL<<24; const ll ga=4096;
  // tree: hubs, then components of at most 5 nodes, each hanging at one hub
  int H=20; h=0; adj.clear(); auto add=[&](int p){ adj.push_back({}); if(p>=0){ adj[p].push_back(h); adj[h].push_back(p);} return h++; };
  add(-1); for(int i=1;i<H;i++) add(i==1?0:(int)rnd(i));
  vector<array<int,2>> comps; // first node, size
  while(h<htarget){ int sz=1+rnd(3), f=h; add((int)rnd(H)); for(int i=1;i<sz;i++) add(f+(int)rnd(i)); comps.push_back({f,sz}); }
  col.assign(h,0); { vi st={0}; vector<char> s(h,0); s[0]=1; while(st.size()){int x=st.back(); st.pop_back(); for(int y:adj[x]) if(!s[y]){s[y]=1; col[y]=!col[x]; st.push_back(y);} } }
  bool swapped=kind&1; int v=0; if(swapped) for(auto&c:col) c=!c; // colour 0 is A; v in A unless swapped
  site.assign(h,0); pile.assign(h,0); for(int i=0;i<H;i++) if(rnd(2)) site[i]=1; for(auto&c:comps) if(rnd(20)) for(int i=0;i<c[1];i++) site[c[0]+i]=1; for(int x=0;x<h;x++) if(site[x]){ pile[x]=(ll)4e9+rnd((ll)8e9); if(rnd(1000)==0) pile[x]*=50; }
  ll NN=h-1; for(ll p:pile) NN+=p; N=NN; r_=N%4; a=11*S/2; b=N-r_-a; Q=b-a; R=3*T/2-2*a; CHECK(a%4==0&&b%4==0,"a,b");
  W=5*J*R; ll P4W=4*W; X=a+3*R; CHECK(N>3*(2*P4W+2*a),"N too small"); H_.init(27);
  ul.assign(X,0);uh.assign(X,0);os_.assign(X,0);od.assign(X+2*a,0); num.assign(h,-1); inC.assign(h,0); cn.assign(h,0); left_=pile;
  auto deg=[&](int x){return (ll)adj[x].size()+pile[x];}; auto inW=[&](int x){return deg(x)%2==0;};
  // start
  int w=1; int t1=-1,t2=-1; for(int y:adj[v]) if(y!=w&&t1<0&&y>=H) t1=y; for(int y:adj[w]) if(y!=v&&t2<0&&y>=H) t2=y;
  bool s2=kind>=2; set<int> start={v,w,t1,t2}; int spareAt=s2?w:v, spare=-1; for(int y:adj[spareAt]) if(!start.count(y)&&y>=H&&!inW(y)) spare=y;
  CHECK(t1>=0&&t2>=0&&spare>=0,"start");
  // side: true = low. S1: v0 t2 1 | w0 y1 t1 2 ; S2: v0 y1 t2 2 | w0 t1 1
  auto at=[&](bool low,ll p){ if(swapped) low=!low; return low? p:N-p; };
  ll yp=1,m=16,pi=0,sp=m+yp-pi; ll ny=at(s2,1), ny2=at(!s2,m), ns=at(s2,sp);
  set<int> avoid=start; avoid.insert(spare); for(int x:start) for(int y:adj[x]) avoid.insert(y);
  int odd=-1; while(odd<0){ int x=(int)rnd(h); if(inW(x)&&!avoid.count(x)) odd=x; } special_odd=odd;
  vi As; for(int x=0;x<h;x++) if(site[x]&&col[x]==0) As.push_back(x);
  auto pickA=[&](){ for(;;){ int x=As[rnd(As.size())]; if(!avoid.count(x)&&x!=odd) return x; } };
  int y=pickA(); int y2; do y2=pickA(); while(y2==y);
  // clusters, by the tree alone: dry run of the closing
  vector<array<int,11>> cl; { vi c2(h,0); vector<char> in(h,0); vi q; size_t qp=0; auto ad=[&](int x){ if(in[x]) return; in[x]=1; q.push_back(x); }; auto clo=[&](){ for(;qp<q.size();qp++) for(int z:adj[q[qp]]) if(++c2[z]>=2) ad(z); };
    for(int x:start) ad(x); ad(spare);ad(y);ad(y2);ad(odd);clo(); vi o=As; stable_sort(o.begin(),o.end(),[&](int p,int q){return pile[p]>pile[q];});
    for(int j=0;j<2;j++){ array<int,11> c; int i=0; for(int x:o) if(!in[x]&&i<11) c[i++]=x; for(int x:c) ad(x); clo(); cl.push_back(c);} }
  // parity wanted for the odd node
  { ll s=0; auto ct=[&](int x,ll n){ if(inW(x)) s+=n&1; }; ct(v,at(1,0)); ct(t2,at(1,s2?2:1)); ct(w,at(0,0)); ct(t1,at(0,s2?1:2)); ct(spare,ns); ct(y,ny); ct(y2,ny2);
    if(!getenv("CONTROL")) for(auto&c:cl) ct(c[8],1),ct(c[10],3); oddpar=s&1; }
  put(v,at(1,0)); put(t2,at(1,s2?2:1)); put(w,at(0,0)); put(t1,at(0,s2?1:2)); put(spare,ns); put(y,ny); put(y2,ny2); if(!inC[odd]) extra(odd); closeset();
  for(auto&c:cl){ // value d in units of four
    bool done=0; for(ll d=(4*mu+ZW)/4/3*3+4;8*d<S*98/1000&&!done;d+=3){ if(d<=mu) continue; int of[8]={1,-1,2,-2,1,-1,2,-2}; bool ok=1; set<ll> ns_,ls; for(int i=0;i<8;i++){ ll n=(i<4?a:b)+4*of[i]*d; if(usedNum(n)||!ns_.insert(n).second) ok=0; for(int z:adj[c[i]]) if(num[z]>=0){ ll l=llabs(n-num[z]); if(usedLen(l)||!ls.insert(l).second) ok=0; } }
      if(ok){ for(int i=0;i<8;i++) put(c[i],(i<4?a:b)+4*of[i]*d); done=1; } } CHECK(done,"no d");
    for(int i=8;i<11;i++){ bool dn=0; for(ll e=-(3*S/10);e<-(S/5)&&!dn;e++) if(((e%4)+4)%4==i-7){ ll n=a+e; bool ok=!usedNum(n); for(int z:adj[c[i]]) if(num[z]>=0&&usedLen(llabs(n-num[z]))) ok=0; if(ok){ put(c[i],n); dn=1; } } CHECK(dn,"no helper place"); }
    closeset(); }
  for(int x=0;x<H;x++) if(!inC[x]){ extra(x); closeset(); }
  // fixed places
  struct Sup{ll p; int node;}; vector<pair<ll,bool>> lowP,highP; map<ll,pair<vector<ll>,vector<ll>>> sup; // scale -> places
  auto residue=[&](bool low){ for(ll c=(low?0:r_);;c+=4){ bool ok=1; for(ll q:{(ll)0,(ll)1,(ll)2,m,sp,yp}){ ll n=low?q:N-q; bool there=usedNum(n); if(!there) continue; bool isA=0; for(int x:order_) if(num[x]==n&&col[x]==0) isA=1; if(isA) for(int e=-1;e<=1;e++) if((((c-q-e)%12)+12)%12==0) ok=0; } if(ok) return c%12; CHECK(c<12,"residue"); } };
  ll rl=residue(1), rh=residue(0); ll s0=0;
  for(ll s=1024;s<=T;s*=2) if(s>=8*ga){ if(!s0) s0=s; ll q=s/ga; for(ll p=(ll)ceil(.150*s);p<=.160*s&&(ll)sup[s].first.size()<q;p++) if(((p-rl)%12+12)%12==0) sup[s].first.push_back(p);
      for(ll p=(ll)ceil(.095*s);p<=.098*s&&(ll)sup[s].second.size()<q;p++) if(((p-rh)%12+12)%12==0) sup[s].second.push_back(p); CHECK((ll)sup[s].first.size()==q&&(ll)sup[s].second.size()==q,"window"); }
  vector<ll> lows,highs; for(auto&s:sup){ for(ll p:s.second.first) lows.push_back(p); for(ll p:s.second.second) highs.push_back(p); }
  for(ll i=-mu;i<=mu;i++){ lows.push_back(a+4*i); highs.push_back(N-(b+4*i)); }
  // one site in each of m0 components
  int deep=25; vector<pair<ll,int>> cand; // (outer depth of closed neighbour or -1, site)
  { vi id(comps.size()); iota(id.begin(),id.end(),0); shuffle(id.begin(),id.end(),rng); size_t need=lows.size()+highs.size();
    for(int i:id){ if(cand.size()==need) break; int f=comps[i][0],z=comps[i][1]; bool bad=0; int best=-1; for(int x=f;x<f+z;x++){ if(inC[x]) bad=1; if(col[x]==0&&site[x]&&(best<0||rnd(2))) best=x; } if(bad||best<0) continue;
      ll e=-1; for(int q:adj[best]) if(inC[q]) e=N-num[q]; if(e<0&&deep--<=0) continue; cand.push_back({e,best}); } CHECK(cand.size()==need,"too few components"); }
  vector<pair<ll,int>> cL(cand.begin(),cand.begin()+lows.size()), cH(cand.begin()+lows.size(),cand.end()); sort(cL.begin(),cL.end()); sort(cH.begin(),cH.end()); sort(lows.begin(),lows.end()); sort(highs.rbegin(),highs.rend());
  unordered_map<ll,int> who; for(size_t i=0;i<lows.size();i++){ put(cL[i].second,lows[i]); } for(size_t i=0;i<highs.size();i++) put(cH[i].second,N-highs[i]);
  closeset(); for(int x:order_) who[num[x]]=x;
  for(int x:order_) CHECK((num[x]<N-num[x]?num[x]:N-num[x])<1.42*T,"closed node too far in");
  // provisional leaves
  vector<char> cntpaid; ll maxprov=0; map<int,ll> prov; ll jmax=2*a+r_+R; CHECK(jmax==3*T/2+r_,"jmax");
  ll Dd=3; auto pay=[&](int p,ll j){ if(od[j]) return; ll n=num[p]; ll x=n<N-n? N-(j-n): j-(N-n); leaf(p,x); prov[p]++; };
  ll lowone=num[y]<N-num[y]?num[y]:num[y2], highone=num[y]<N-num[y]?N-num[y2]:N-num[y]; int yl=num[y]<N-num[y]?y:y2, yh=yl==y?y2:y;
  for(ll j=Dd;j<1024;j++) if(j!=m+yp) pay(y,j);
  for(ll s=1024;s<=T;s*=2) for(int half=0;half<2;half++){ ll lo=half?3*s/2:s, hi=min(half?2*s:3*s/2,jmax+1); if(lo>=hi) continue;
      if(!sup.count(s)){ for(ll j=lo;j<hi;j++) pay(half?yh:yl,j); continue; }
      vector<ll> P=half?sup[s].second:sup[s].first; sort(P.rbegin(),P.rend()); ll q=P.size(), run=(s/2+q-1)/q; for(ll j=lo;j<hi;j++){ ll p=P[(j-lo)/run]; pay(who[half?N-p:p],j); } }
  (void)lowone;(void)highone; for(ll j=0;j<=jmax;j++) CHECK(od[j],"deficit unpaid");
  for(ll j=jmax+1;j<X;j++) CHECK(!od[j],"deficit beyond R"); for(ll j=R+1;j<X;j++) CHECK(!os_[j],"length beyond R");
  for(auto&p:prov) maxprov=max(maxprov,p.second);
  // tasks
  struct Task{char kind; ll j;}; vector<Task> task(h,{0,0}); vector<Task> tl; for(ll j=-a;j<=R;j++) if(!ul[a+j]) tl.push_back({'i',j}); for(ll j=-a-r_;j<=R;j++) if(!uh[a+r_+j]) tl.push_back({'I',j}); for(ll j=1;j<=R;j++) if(!os_[j]) tl.push_back({'o',j});
  { stable_sort(tl.begin(),tl.end(),[](const Task&p,const Task&q){return make_pair(p.kind,((p.j%4)+4)%4)<make_pair(q.kind,((q.j%4)+4)%4);}); vi s,ci(comps.size()); iota(ci.begin(),ci.end(),0); stable_sort(ci.begin(),ci.end(),[&](int p,int q){return comps[p][1]<comps[q][1];}); { vi c2; for(int st=0;st<3;st++) for(size_t i=st;i<ci.size();i+=3) c2.push_back(ci[i]); ci=c2; } for(int i:ci) for(int x=comps[i][0];x<comps[i][0]+comps[i][1];x++) if(site[x]&&!inC[x]) s.push_back(x); CHECK(s.size()>=tl.size(),"sites for tasks"); for(size_t i=0;i<tl.size();i++) task[s[i]]=tl[i]; }
  // demands by remainder: D[e] = inputs - outputs
  auto md=[&](ll x){return (int)(((x%4)+4)%4);}; ll D[4]={0,0,0,0}; ll din=0;
  auto coord=[&](int x){ return num[x]<N-num[x]? num[x]-a: num[x]-b; };
  for(int x=0;x<h;x++) if(!inC[x]){ D[0]++; din++; for(int q:adj[x]) if(inC[q]) D[md(coord(q))]--; else if(q<x) D[0]--; Task t=task[x]; if(t.kind=='i') D[md(t.j)]--; if(t.kind=='I') D[md(-t.j)]--; if(t.kind=='o') D[md(t.j)]++,din++; }
  // loose sites and helpers
  struct Conv{int node; bool high; int e;}; vector<Conv> cv; vi help1; int nl=0; set<int> h1; for(auto&c:cl) h1.insert(c[8]);
  for(int x:order_) if(num[x]%4&&!h1.count(x)){ CHECK(x==v||x==w||x==t1||x==t2||x==spare||x==y||x==y2||x==odd||col[x]==0,"unexpected loose node"); nl++; if(site[x]&&left_[x]%2){ cv.push_back({x,false,0}); D[0]++; D[md(-coord(x))]--; } }
  ll D0[4]; copy(D,D+4,D0); ll ncv=0; CHECK(D[0]+D[1]+D[2]+D[3]==0,"demands differ");
  vector<ll> plan; vi H1(h1.begin(),h1.end()); map<int,ll> use; size_t hp=0; auto conv=[&](int node,bool high,int e){ cv.push_back({node,high,e}); D[e]++; D[high?(e+1)%4:(e+3)%4]--; use[node]++; ncv++; };
  // lower or raise along the cycle of remainders
  for(int e=0;e<4;e++) while(D[e]<0){ int f=-1,g=-1; for(int k:{1,3,2}) if(D[(e+k)%4]>0&&f<0) f=(e+k)%4,g=k; // needs an output more than input at e: use inputs of e
      if(g==3){ conv(H1[hp++%H1.size()],false,e);} else if(g==1) conv(H1[hp++%H1.size()],true,e); else { conv(H1[hp++%H1.size()],true,e); conv(H1[hp++%H1.size()],true,(e+1)%4); } }
  for(int e=0;e<4;e++) CHECK(D[e]==0,"not balanced");
  vi oddh; for(int x:H1) if((left_[x]-use[x])%2) oddh.push_back(x); CHECK(oddh.size()%2==0,"PARITY of the helpers"); int pairs=0;
  for(size_t i=0;i+1<oddh.size();i+=2){ conv(oddh[i],false,0); conv(oddh[i+1],true,3); pairs++; } for(int e=0;e<4;e++) CHECK(D[e]==0,"not balanced after pairs");
  // shares: even over the types
  vector<pair<unsigned long long,int>> ty; for(int i=0;i<(int)comps.size();i++){ unsigned long long k=comps[i][1]; int f=comps[i][0]; bool any=0; for(int x=f;x<f+comps[i][1];x++){ if(inC[x]) { k=k*7+5; continue; } any=1; k=k*7+col[x]; k=k*5+(task[x].kind=='i'?1:task[x].kind=='I'?2:task[x].kind=='o'?3:0); k=k*4+md(task[x].j); int q0=0; for(int q:adj[x]) if(inC[q]) q0=num[q]<N-num[q]?1+md(coord(q)):5+md(coord(q)); k=k*9+q0; } if(any) ty.push_back({k,i}); }
  sort(ty.begin(),ty.end()); ll tol=W/(20*J); int ntypes=0; ll cin_=0,tries=0,maxtry=0; 
  auto freeIn=[&](bool high,ll d){ return high? !uh[a+r_+d]:!ul[a+d]; };
  auto centre=[&](ll i){ return (ll)((__int128)(2*i+1)*W/(2*J)); }; double ph=0; unsigned long long last=~0ULL; (void)0;
  for(auto&tt:ty){ if(tt.first!=last){ last=tt.first; ntypes++; } ph+=0.6180339887498949; if(ph>=1) ph-=1; ll zi=(ll)(ph*J);  int f=comps[tt.second][0],sz=comps[tt.second][1];
    for(int x=f;x<f+sz;x++) if(!inC[x]){ ll sh=centre(col[x]?J-1-zi:zi); ll tr=0; for(;;){ CHECK(++tr<100000,"no place in a component"); ll t=sh-tol+rnd(2*tol+1); ll n=b-4*t; if(usedNum(n)) continue; vector<ll> ls; ll ln=-1,d; Task k=task[x];
        for(int q:adj[x]) if(num[q]>=0) ls.push_back(llabs(n-num[q])); if(k.kind=='i') ln=a+k.j; if(k.kind=='I') ln=b-k.j; if(k.kind=='o') ln=n-k.j; if(k.kind) ls.push_back(llabs(ln-n)); (void)d;
        if(k.kind=='o'&&usedNum(ln)) continue; bool ok=1; sort(ls.begin(),ls.end()); for(size_t i=0;i<ls.size();i++) if((k.kind=='o'&&ls[i]==k.j)?false:(usedLen(ls[i])||(i&&ls[i]==ls[i-1]))) ok=0; if(!ok) continue;
        num[x]=n; markNum(n); for(int q:adj[x]) if(num[q]>=0) markLen(llabs(n-num[q])); if(k.kind) leaf(x,ln); cin_++; break; } tries+=tr; maxtry=max(maxtry,tr); } }
  CHECK(cin_==h-(ll)order_.size(),"all placed");
  size_t ci=0; for(auto&c:cv){ double q_=fmod(0.5+0.6180339887498949*ci++,1.0); ll sh=centre((ll)(q_*J)); for(ll tr=0;;tr++){ CHECK(tr<100000,"no place for a conversion"); ll d=4*(sh-tol+rnd(2*tol+1))+c.e; ll x=c.high?b-d:a+d; if(usedNum(x)||usedLen(llabs(x-num[c.node]))) continue; leaf(c.node,x); break; } }
  // ends full, demands between R and 4W
  for(ll j=0;j<=a+R;j++) CHECK(ul[j],"low end not full"); for(ll j=0;j<=a+r_+R;j++) CHECK(uh[j],"high end not full"); for(ll j=1;j<=R;j++) CHECK(os_[j],"short end not full"); for(ll j=0;j<=jmax;j++) CHECK(od[j],"long end not full");
  // the middle: used entries by class, list and side
  vector<pair<ll,bool>> UI[4],UO[4]; for(ll k:H_.t) if(k>=0){ int q=k&3; ll i=k>>2, d=q==0?i-a:q==1?i-a-r_:q==2?i:i-2*a-r_; CHECK(d>R&&d<P4W,"demand not between R and 4W"); (q<2?UI:UO)[d%4].push_back({d/4,q&1}); }
  for(ll i=a+R+1;i<X;i++) CHECK(!ul[i]&&!os_[i],"used just beyond R"); for(ll i=a+r_+R+1;i<X;i++) CHECK(!uh[i],"used just beyond R"); for(ll i=2*a+r_+R+1;i<X+2*a;i++) CHECK(!od[i],"used just beyond R");
  // everything so far again, from the edges and the leaves (sorted lists)
  { vector<ll> n_(num.begin(),num.end()),l_; for(int x=0;x<h;x++) for(int q:adj[x]) if(q<x) l_.push_back(llabs(num[x]-num[q])); for(auto&l:leaves){ n_.push_back(l.second); l_.push_back(llabs(l.second-num[l.first])); } sort(n_.begin(),n_.end()); sort(l_.begin(),l_.end()); CHECK(n_.size()==l_.size()+1,"sizes"); CHECK(unique(n_.begin(),n_.end())==n_.end(),"number twice, from the edges"); CHECK(unique(l_.begin(),l_.end())==l_.end(),"length twice, from the edges"); CHECK(n_[0]==0&&l_[0]==1&&n_.back()==N&&l_.back()==N,"range"); }
  ll beta=mu/10, maxch=0, maxdiff=0, samples=0; ll mxdon=0;
  for(int e=0;e<4;e++){ auto&I=UI[e];auto&O=UO[e]; CHECK(I.size()==O.size(),"class counts differ"); sort(I.begin(),I.end()); sort(O.begin(),O.end()); ll v0=(R+1-e+3)/4, v1=(2*P4W-e+3)/4; // places v0..v1-1, two sides
    vector<pair<ll,ll>> worst; { size_t i=0,o=0; while(i<I.size()||o<O.size()){ ll v=min(i<I.size()?I[i].first:LLONG_MAX,o<O.size()?O[o].first:LLONG_MAX); while(i<I.size()&&I[i].first==v) i++; while(o<O.size()&&O[o].first==v) o++; ll df=llabs((ll)i-(ll)o); maxdiff=max(maxdiff,df); worst.push_back({df,v}); } nth_element(worst.begin(),worst.begin()+min((size_t)20000,worst.size()-1),worst.end(),greater<>()); worst.resize(min((size_t)20000,worst.size())); for(int q=0;q<20000;q++) worst.push_back({0,v0+rnd((v1-v0)/2)}); worst.push_back({0,v0}); worst.push_back({0,v1-1}); }
    ll total=2*(v1-v0)-(ll)I.size();
    auto used=[&](vector<pair<ll,bool>>&U,ll v){ return (ll)(lower_bound(U.begin(),U.end(),make_pair(v,false))-U.begin()); }; // used entries below v
    auto take=[&](vector<pair<ll,bool>>&U,ll k,ll n,vector<pair<ll,bool>>&out){ // unused entries of rank k..k+n-1
      ll lo=v0,hi=v1; while(hi-lo>1){ ll m=(lo+hi)/2; if(2*(m-v0)-used(U,m)<=k) lo=m; else hi=m; } ll c=2*(lo-v0)-used(U,lo); for(ll v=lo;v<v1&&(ll)out.size()<n;v++) for(int s=0;s<2&&(ll)out.size()<n;s++) if(!binary_search(U.begin(),U.end(),make_pair(v,(bool)s))){ if(c++>=k) out.push_back({v,(bool)s}); } };
    for(auto&w_:worst){ ll k=2*(w_.second-v0)-used(I,w_.second); k=max(0LL,min(k,total-1)); k-=k%beta; ll n=min(beta,total-k); vector<pair<ll,bool>> A,B; take(I,k,n,A); take(O,k,n,B); CHECK((ll)A.size()==n&&(ll)B.size()==n,"block"); map<pair<int,ll>,int> bu; samples++;
      for(ll i=0;i<n;i++){ auto in=A[i],ou=B[n-1-i]; ll df=in.first-ou.first; maxch=max(maxch,llabs(df)); CHECK(llabs(df)<=mu,"change of depth above mu"); ll off=in.second?-df:df; bool hi=in.second!=ou.second; ll par=(hi?b:a)+4*off; CHECK(who.count(par),"no donor there"); ll jn=4*in.first+e, jo=4*ou.first+e; ll x=in.second?b-jn:a+jn; CHECK(llabs(x-par)==(ou.second?Q-jo:jo),"rule (4)"); int u=++bu[{hi,off}]; CHECK(u<=2,"donor more than twice in a block"); } } }
  (void)mxdon; int nloose=0; ll sw=0; for(int x:order_) if(num[x]%4){ nloose++; if(site[x]) CHECK(left_[x]%2==0,"odd number of leaves left at a loose site"); }
  for(int x=0;x<h;x++) if(inW(x)) sw+=num[x]&1; CHECK(sw%2==0,"sum over W");
  printf("ok seed %lld kind %d h %d N mod 4 = %d: closed %zu (extra %d), tasks %zu, D before %lld %lld %lld %lld, conversions %lld (+%d cancelling pairs), loose %d, types %d, prefix difference %lld, change of depth <= %lld of %lld in %lld blocks, supplier max %lld, tries max %lld\n",seed,kind,h,r_,order_.size(),extras,tl.size(),D0[0],D0[1],D0[2],D0[3],ncv,pairs,nloose,ntypes,maxdiff,maxch,mu,samples,maxprov,maxtry);
}
