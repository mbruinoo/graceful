// Theorem 3 carried out on a whole tree; node and edge counts recounted from the definition.
// usage: whole d1[xd2..] sums|diff family scale seed [control]
//   scale 1 = the theorem's size (sum of min(t_r,k) >= 5Wk); control: noC1 noC2 nohall
#include "match.h"
#include <cstring>
#include <string>
#include <algorithm>
#include <map>
#include <complex>
using std::vector; typedef long long ll;
static uint64_t S0=1; static inline uint64_t rnd(){S0^=S0<<13;S0^=S0>>7;S0^=S0<<17;return S0;}
static void die(const char*m){printf("FAIL %s\n",m);exit(1);}
// Hall's theorem, constructively: given z_i with sum 0, y_i distinct with y_i - z_i distinct.
// Start with all z = 0, y = identity; set one row to its target at a time, the next row absorbing
// the difference; two rows are then re-seated by Hall's alternating chain.
static std::map<vector<int>,vector<int>> memo;
static vector<int> hall(const Group&G,const vector<int>&want){
  auto it=memo.find(want); if(it!=memo.end()) return it->second;
  int k=G.k; vector<int> y(k),z(k,0),row(k); for(int q=0;q<k;q++){y[q]=q;row[q]=q;}     // row[v]: who holds value v
  for(int r=0;r+1<k;r++){
    int s=r+1; if(z[r]==want[r]) continue;
    int al=y[r],be=y[s],ga=G.sub(y[r],z[r]),de=G.sub(y[s],z[s]);
    z[s]=G.sub(G.add(z[s],z[r]),want[r]); z[r]=want[r]; row[ga]=-1; row[de]=-1;
    int u=r; ll steps=0;
    while(true){
      if(++steps>4LL*k*k) die("hall chain");
      int v=G.sub(al,z[u]); y[u]=al;
      if(v==ga||v==de){ row[v]=u; int o= v==ga?de:ga; y[s]=be; if(G.sub(be,z[s])!=o) die("hall sum"); row[o]=s; break; }
      int j=row[v]; row[v]=u; int yj=y[j]; u=j; al=be; be=yj;
    }
  }
  vector<char> a(k,0),b(k,0); for(int q=0;q<k;q++){int v=G.sub(y[q],want[q]); if(z[q]!=want[q]||a[y[q]]++||b[v]++) die("hall");}
  return memo[want]=y;
}
// cut a multiset (counts per pattern, total sk, sum 0) into s zero-sum blocks of k (Erdos-Ginzburg-Ziv)
static bool blocks(const Group&G,vector<ll> cnt,vector<std::pair<vector<int>,ll>>&out){
  int k=G.k; out.clear(); ll tot=0;
  for(int z=0;z<k;z++){tot+=cnt[z]; if(cnt[z]>=k){out.push_back({vector<int>(k,z),cnt[z]/k}); tot-=cnt[z]/k*k; cnt[z]%=k;}}
  if(tot%k) return false;
  while(tot>0){
    vector<int> it; for(int z=0;z<k;z++) for(ll j=0;j<cnt[z];j++) it.push_back(z);
    int m=it.size(); // dp[c][s] = first item index reaching (count c, sum s)
    vector<int> dp((k+1)*k,-1); dp[0]=m;
    for(int i=0;i<m && dp[k*k]<0;i++) for(int c=k-1;c>=0;c--) for(int s=0;s<k;s++)
      if(dp[c*k+s]>=0 && (dp[c*k+s]==m || dp[c*k+s]<i)){int t=G.add(s,it[i]); if(dp[(c+1)*k+t]<0) dp[(c+1)*k+t]=i;}
    if(dp[k*k]<0) return false;
    vector<int> blk; int c=k,s=0; while(c){int i=dp[c*k+s]; blk.push_back(it[i]); s=G.sub(s,it[i]); c--;}
    std::sort(blk.begin(),blk.end()); out.push_back({blk,1}); for(int z:blk)cnt[z]--; tot-=k;
  }
  return true;
}
int main(int argc,char**argv){
  if(argc<6) return 2;
  vector<int> dd; {char*p=strtok(argv[1],"x"); while(p){dd.push_back(atoi(p));p=strtok(0,"x");}}
  Group G(dd); int k=G.k,g=dd.size(); bool diff=!strcmp(argv[2],"diff"); std::string fam=argv[3];
  double scale=atof(argv[4]); S0=0x9E3779B97F4A7C15ULL*(atoi(argv[5])+1); std::string ctl=argc>6?argv[6]:"";
  if(diff && g!=1) die("diff needs cyclic");
  double L=log(32.0*pow(k,4)); ll W=(ll)ceil(std::max(4e5*L, 400.0*g*log(16.0*g*pow(k,4))));
  ll need=(ll)ceil(5.0*W*k*scale);                 // required sum of min(t_r,k)
  // ---- tree: core R (inner nodes) with parent[], leaves t[v]
  // bunch size per bearer and core shape by family
  auto bunch=[&](ll idx)->ll{
    if(fam=="path"||fam=="binary") return k-1;                       // the Corollary's case
    if(fam=="random") return 1+rnd()%(2*k);
    if(fam=="star") return k;
    if(fam=="giant") return idx%1000==0 ? 50*k : k;
    if(fam=="corepath") return k;                                     // bare core nodes between bearers
    die("family"); return 0; };
  vector<int> par; vector<int> t; vector<uint8_t> col;
  {
    ll wsum=0,wcol[2]={0,0}; ll v=0;
    par.reserve((size_t)(need/(k/2+1)*3+16));
    auto done=[&](){ return diff ? std::max(wcol[0],wcol[1])>=(need+1)/2 && wsum>=need : wsum>=need; };
    while(!done()){
      int p=-1,c=0;
      if(v){ if(fam=="binary") p=(v-1)/2; else if(fam=="random") p=rnd()%v; else if(fam=="star") p=0; else p=v-1; c=col[p]^1; }
      ll tv=bunch(v);
      if(fam=="corepath" && v%3==1) tv=0;
      if(diff && fam=="binary" && c==0) tv=1;           // one colour carries almost all the weight
      par.push_back(p); col.push_back(c); t.push_back(tv); v++;
      ll wv=std::min<ll>(tv,k); wsum+=wv; wcol[c]+=wv;
    }
  }
  int i=par.size();
  { vector<uint8_t> hasChild(i,0); for(int v=1;v<i;v++) hasChild[par[v]]=1;
    for(int v=0;v<i;v++) if(!hasChild[v] && t[v]==0) t[v]=1;
    if(t[0]==0) t[0]=1; }
  if(i<2) die("core too small");
  ll p=0; vector<ll> start(i+1); for(int v=0;v<i;v++){start[v]=p; p+=t[v];} start[i]=p;
  ll n=i+p,m=n-1;
  int bcol=0; { ll wc[2]={0,0}; for(int v=0;v<i;v++) wc[col[v]]+=std::min<ll>(t[v],k); if(wc[1]>wc[0]) bcol=1; }
  auto inS=[&](int v){ return t[v]>0 && (!diff || col[v]==bcol); };
  ll Q=0,qt=0,bottom=0; for(int v=0;v<i;v++){ if(inS(v)){Q+=std::min<ll>(t[v],k); qt+=t[v];} else bottom+=t[v]; }
  // E: (bottom mod k) bottom leaves; marked
  vector<uint8_t> x(i), leaf(p,0), isE(p,0); vector<int> Ev; vector<ll> El;
  { ll e=bottom%k; for(int v=0;v<i && e>0;v++) if(!inS(v)) for(ll j=start[v];j<start[v+1]&&e>0;j++,e--){isE[j]=1; El.push_back(j); Ev.push_back(v);} }
  ll beta=(bottom-(ll)El.size())/k;
  // ---- aimed counts
  vector<ll> Ns(k,n/k),Ms(k);
  if(diff){ for(int a=0;a<k;a++) Ns[a]=m/k+(a<=m%k); Ms=Ns; Ms[0]--; }
  else { for(int a=0;a<n%k;a++) Ns[a]++; Ms=Ns; Ms[0]--; }
  auto val=[&](int par_,int child,bool childTop)->int{ // value of an edge; childTop: is 'child' the top end
    if(!diff) return G.add(par_,child); return childTop? G.sub(child,par_) : G.sub(par_,child); };
  int topcol = bcol^1;
  int D=(int)ceil(sqrt(3.0*(W+1)*L)); ll M0=4*(D+2); ll lambda=lambdaOf(M0,k);
  vector<ll> nu(k),mu(k),N(k),M(k),w(k),c(k); int tries=0;
  int C1=0,C2=0; bool flat=false,spread=false;
  while(true){
    if(++tries>200000) die("no numbering");
    for(int v=0;v<i;v++) x[v]=rnd()%k;
    for(size_t e=0;e<El.size();e++) leaf[El[e]]=rnd()%k;
    std::fill(nu.begin(),nu.end(),0); std::fill(mu.begin(),mu.end(),0);
    int sN=0,sM=0,topPat=0,botPat=0;
    for(int v=0;v<i;v++){ nu[x[v]]++; sN=G.add(sN,x[v]);
      if(v){int e=val(x[par[v]],x[v],col[v]==topcol); mu[e]++; sM=G.add(sM,e);} }
    for(size_t e=0;e<El.size();e++){ int y=leaf[El[e]],v=Ev[e]; nu[y]++; sN=G.add(sN,y); int ev=val(x[v],y,false); mu[ev]++; sM=G.add(sM,ev); }
    // pattern sums
    for(int v=0;v<i;v++){ if(!t[v]) continue; int z=diff?x[v]:G.neg(x[v]);
      ll free=t[v]; if(!inS(v)) for(ll j=start[v];j<start[v+1]&&isE[j];j++) free--;
      int zz=0; for(int r=0;r<free%k;r++) zz=G.add(zz,z);
      if(inS(v)) topPat=G.add(topPat,zz); else botPat=G.add(botPat,zz); }
    C1=botPat; C2=G.sub(topPat,G.sub(sM,sN));   // sigma(N)-sigma(M) = sigma(mu)-sigma(nu)
    if(ctl!="noC1" && C1) continue;
    if(ctl=="noC1" && !C1) continue;
    if(ctl!="noC2" && C2) continue;
    if(ctl=="noC2" && !C2) continue;
    break;
  }
  for(int a=0;a<k;a++){ N[a]=Ns[a]-nu[a]-beta; M[a]=Ms[a]-mu[a]-beta; }
  std::fill(w.begin(),w.end(),0); std::fill(c.begin(),c.end(),0);
  for(int v=0;v<i;v++) if(inS(v)){int z=diff?x[v]:G.neg(x[v]); w[z]+=std::min<ll>(t[v],k); c[z]+=t[v];}
  // hypotheses
  double maxdev=0; for(int a=0;a<k;a++){ maxdev=std::max(maxdev,fabs(N[a]-(double)qt/k)); maxdev=std::max(maxdev,fabs(M[a]-(double)qt/k)); }
  flat = maxdev<=D+2;
  double maxchar=0;
  for(int ch=1;ch<k;ch++){ std::complex<double> s=0; for(int z=0;z<k;z++){ double ang=0; int a=ch,b=z; for(int f:dd){ang+=(double)(a%f)*(b%f)/f; a/=f;b/=f;} s+=(double)w[z]*std::polar(1.0,2*M_PI*ang);} maxchar=std::max(maxchar,std::abs(s)/Q); }
  spread = maxchar<=0.01;
  ll lo=N[0]; for(int a=0;a<k;a++) lo=std::min(lo,std::min(N[a],M[a])); ll s=lo-M0;
  if(scale<1){ // small runs: the theorem's M0 does not fit; take the least excess that keeps a,l >= 1
    s=lo-1; M0=1; lambda=2; }
  if(s<0) die("s<0");
  vector<ll> a(k),l(k); ll d=0,sl=0; bool box=true;
  for(int q=0;q<k;q++){a[q]=N[q]-s; l[q]=M[q]-s; d+=a[q]; sl+=l[q]; if(a[q]<M0||a[q]>2*M0||l[q]<M0||l[q]>2*M0) box=false;}
  if(d!=sl) die("sum a != sum l");
  bool supply = Q>=100*(d+lambda*k);
  if(scale>=1){
    if(Q<5*W*k/2) die("Q"); if(i>=W*k) die("core not small: i>=Wk");
    if(!flat) die("hyp flat"); if(!spread) die("hyp spread"); if(!box) die("hyp box"); if(!supply) die("hyp supply");
    if(lambda>D) die("lambda>Delta"); if(D+2>W/360.0) die("Delta");
  }
  vector<ll> P,used; MatchResult mr=matchPairs(G,a,l,w,c,lambda,P,used); if(!mr.ok) die("matching");
  // ---- hand out leaves of S by pattern
  vector<vector<int>> bear(k); for(int v=0;v<i;v++) if(inS(v)) bear[diff?x[v]:G.neg(x[v])].push_back(v);
  vector<size_t> bi(k,0); vector<ll> bj(k,0);
  auto take=[&](int z)->ll{ while(bi[z]<bear[z].size() && bj[z]>=t[bear[z][bi[z]]]){bi[z]++;bj[z]=0;} if(bi[z]>=bear[z].size()) die("out of leaves"); return start[bear[z][bi[z]]]+bj[z]++; };
  for(int y=0;y<k;y++) for(int q=0;q<k;q++) for(ll r=0;r<P[(size_t)y*k+q];r++) leaf[take(G.sub(y,q))]=y;
  auto fill=[&](vector<ll>cnt,auto takeLeaf){
    vector<std::pair<vector<int>,ll>> bl; if(!blocks(G,cnt,bl)) die("blocks");
    for(auto&b:bl){ vector<int> y; if(ctl=="nohall"){y.resize(k); for(int q=0;q<k;q++)y[q]=q;} else y=hall(G,b.first);
      for(ll r=0;r<b.second;r++) for(int q=0;q<k;q++) leaf[takeLeaf(b.first[q])]=y[q]; } };
  { vector<ll> cnt(k,0); for(int z=0;z<k;z++) cnt[z]=c[z]-used[z]; fill(cnt,take); }
  { vector<vector<int>> bb(k); for(int v=0;v<i;v++) if(t[v] && !inS(v)) bb[diff?x[v]:G.neg(x[v])].push_back(v);
    vector<ll> cnt(k,0); vector<size_t> ci(k,0); vector<ll> cj(k,0);
    for(int z=0;z<k;z++) for(int v:bb[z]) for(ll j=start[v];j<start[v+1];j++) if(!isE[j]) cnt[z]++;
    auto tk=[&](int z)->ll{ while(ci[z]<bb[z].size()){ int v=bb[z][ci[z]]; while(cj[z]<t[v] && isE[start[v]+cj[z]]) cj[z]++; if(cj[z]<t[v]) return start[v]+cj[z]++; ci[z]++; cj[z]=0;} die("bottom"); return 0; };
    fill(cnt,tk); }
  // ---- recount from the definition: every node, every edge
  vector<ll> nc(k,0),ec(k,0);
  for(int v=0;v<i;v++){ nc[x[v]]++; if(v) ec[val(x[par[v]],x[v],col[v]==topcol)]++;
    for(ll j=start[v];j<start[v+1];j++){ int y=leaf[j]; nc[y]++; ec[val(x[v],y,(col[v]^1)==topcol)]++; } }
  for(int q=0;q<k;q++) if(nc[q]!=Ns[q]||ec[q]!=Ms[q]) die("recount");
  printf("OK k=%d %s %s scale=%g n=%lld core=%d Q=%lld d=%lld lambda=%lld tries=%d maxchar=%.4f joins<=%d long=%lld hyp(flat,spread,box,supply)=%d%d%d%d\n",
    k,argv[2],fam.c_str(),scale,n,i,Q,d,lambda,tries,maxchar,mr.maxJoins,mr.longPaths,flat,spread,box,supply);
}
