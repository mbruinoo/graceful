// The matching lemma alone, at its own constants, on large groups (Z_p and Z_2^g).
// Spread is verified exactly; supply Q >= 100(d + lambda k) is asserted. Some patterns get capacities
// below or barely above lambda, so that the "open" rule bites. Also tested: the two growth claims.
// usage: lemma group(p:<p>:<e> | two:<g>) seed [control: nosupply | nospread]
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <complex>
#include <algorithm>
#include <cstdint>
using std::vector; typedef long long ll;
static uint64_t S=1; static inline uint64_t rnd(){S^=S<<13;S^=S>>7;S^=S<<17;return S;}
static void die(const char*m){printf("FAIL %s\n",m);exit(1);}
int main(int argc,char**argv){
  if(argc<3)return 2; std::string ctl=argc>3?argv[3]:""; S=0x9E3779B97F4A7C15ULL*(atoi(argv[2])+1);
  bool two=!strncmp(argv[1],"two:",4); int k,e=1,g=0;
  if(two){g=atoi(argv[1]+4);k=1<<g;} else {sscanf(argv[1],"p:%d:%d",&k,&e);}
  auto sub=[&](int x,int y){ return two? x^y : (x>=y? x-y : x-y+k); };
  // support of the heavy patterns
  vector<char> in(k,0);
  if(ctl=="nospread"){ for(int z=0;z<k;z++) in[z]= two? !(z&1) : z<k/2; }
  else if(two){ int h=g/2; for(int z=0;z<k;z++) in[z]=__builtin_parity((z&((1<<h)-1))&(z>>h)); }   // bent
  else { for(ll x=1;x<k;x++){ ll r=1,b=x; for(int q=e;q;q>>=1){ if(q&1) r=r*b%k; b=b*b%k; } in[r]=1; } } // e-th powers
  vector<int> supp; for(int z=0;z<k;z++) if(in[z]) supp.push_back(z);
  // demands in [M,2M], block shaped
  ll M=1; vector<ll> a(k,M),b(k,M);
  for(int y=0;y<k/2;y++) a[y]=2*M;
  for(int y=0;y<k/2;y++) b[two? (y^1) : y+k/2]=2*M;
  if(ctl=="nospread" && two){ for(int y=0;y<k;y++){ a[y]= (y&1)?M:2*M; b[y]= (y&1)?2*M:M; } }
  ll d=0,d2=0; for(int y=0;y<k;y++){d+=a[y];d2+=b[y];} if(d!=d2)die("sums");
  int ex=0; {double pw=1; while(pw<(double)M*k){pw*=5;ex++;}} ll lambda=2*ex+4;
  ll Q0=100*(d+lambda*k);
  vector<ll> w(k,0),c(k,0); ll per=(Q0*102/100)/supp.size()+lambda;
  for(int z:supp){ w[z]=per; c[z]=per; }
  // awkward patterns: closed from the start, or closing after one use (total weight under Q/300)
  { ll budget=Q0/500; for(int z=0;z<k && budget>2*lambda;z++) if(!in[z] && ctl!="nospread"){ ll v=(rnd()&1)? lambda-1 : lambda; w[z]=v; c[z]=v; budget-=v; }
    for(size_t q=0;q<supp.size();q+=997){ int z=supp[q]; w[z]=c[z]=lambda; } }
  if(ctl=="nosupply") for(int z=0;z<k;z++) if(w[z]) c[z]=w[z]=lambda+(rnd()%8==0);
  ll Q=0; for(int z=0;z<k;z++)Q+=w[z];
  // spread, exactly
  double mx=0;
  if(two){ vector<ll> f=w; for(int s=1;s<k;s<<=1) for(int q=0;q<k;q++) if(!(q&s)){ll u=f[q],v=f[q|s];f[q]=u+v;f[q|s]=u-v;}
    for(int q=1;q<k;q++) mx=std::max(mx,std::fabs((double)f[q])/Q); }
  else { // |w^(chi)| for the e coset representatives of the e-th powers; the awkward part is bounded by its total
    vector<char> seen(k,0); ll odd=0; for(int z=0;z<k;z++) if(w[z] && w[z]!=per) odd+=std::llabs(w[z]-(in[z]?per:0));
    for(int ch=1;ch<k;ch++){ if(seen[ch])continue; for(int z:supp) seen[(ll)ch*z%k]=1;
      std::complex<double> s=0; for(int z:supp) s+=std::polar((double)per,2*M_PI*(double)((ll)ch*z%k)/k);
      mx=std::max(mx,(std::abs(s)+odd)/Q); if(ctl=="nospread")break; } }
  bool spread=mx<=0.01, supply=Q>=Q0;
  if(ctl=="" && (!spread||!supply)){ printf("mx=%f\n",mx); die("hypothesis"); }
  vector<ll> used(k,0); auto open=[&](int z){ return w[z]>0 && used[z]<=c[z]-lambda; };
  vector<int> all; for(int z=0;z<k;z++) if(w[z])all.push_back(z);
  // pairs: partners[l] = list of y
  vector<vector<int>> part(k); vector<int> freeY,freeL;
  auto fa=a,fb=b;
  for(int y=k-1;y>=0;y--) if(fa[y]) freeY.push_back(y);
  ll pairs=0; int maxJ=0; ll longP=0, closedMax=0, growthChecks=0;
  vector<int> fromL(k,-1),fromY(k,-1),touchL,touchY,queue;
  auto growth=[&](){ // random sets S with |S| <= k/100 reach >= 10|S| elements; larger S miss <= k/16
    for(int sz: {1,2,7,k/1000,k/100, k/50}){ if(sz<1)continue; vector<char>mark(k,0); ll T=0; int off=rnd()%k; bool block=rnd()&1;
      for(int q=0;q<sz;q++){ int y=block? (off+q)%k : rnd()%k; for(int z:all) if(open(z)){int l=sub(y,z); if(!mark[l]){mark[l]=1;T++;}} if(T==k)break; }
      if(sz<=k/100){ if(T<10*(ll)sz) die("growth claim"); } else if(k-T>k/16) die("large-set claim");
      growthChecks++; } };
  while(pairs<d){
    if(pairs%(d/6+1)==0 || pairs==d-1) growth();
    while(!fa[freeY.back()]) freeY.pop_back();
    int y0=freeY.back(), end=-1;
    // one join: try random open patterns first (same path length as BFS level 0)
    for(int t=0;t<200 && end<0;t++){ int z=all[rnd()%all.size()]; int l=sub(y0,z); if(open(z)&&fb[l]>0){end=l;fromL[l]=y0;touchL.push_back(l);} }
    fromY[y0]=k; touchY.push_back(y0);
    if(end<0){ queue.assign(1,y0);
      for(size_t h=0;h<queue.size()&&end<0;h++){ int y=queue[h];
        // direct hit for this y at this level before expanding
        for(int z:all){ if(!open(z))continue; int l=sub(y,z); if(fromL[l]>=0)continue; fromL[l]=y; touchL.push_back(l);
          if(fb[l]>0){end=l;break;}
          for(int y2:part[l]) if(fromY[y2]<0){fromY[y2]=l;touchY.push_back(y2);queue.push_back(y2);} } } }
    if(end<0){ printf("stuck after %lld of %lld pairs\n",pairs,d); die("matching"); }
    int joins=0,l=end;
    while(true){ int y=fromL[l]; joins++; int z=sub(y,l); part[l].push_back(y); used[z]++; if(used[z]>c[z]) die("capacity");
      if(fromY[y]==k)break; int l2=fromY[y]; auto&v=part[l2]; auto it=std::find(v.begin(),v.end(),y); if(it==v.end())die("path"); v.erase(it); used[sub(y,l2)]--; l=l2; }
    if(joins>lambda) die("path longer than lambda");
    fa[y0]--; fb[end]--; pairs++; if(joins>maxJ)maxJ=joins; if(joins>1)longP++;
    for(int q:touchL)fromL[q]=-1; for(int q:touchY)fromY[q]=-1; touchL.clear(); touchY.clear();
  }
  // recount
  { vector<ll> ca(k,0),cb(k,0),cz(k,0); for(int q=0;q<k;q++) for(int y:part[q]){ca[y]++;cb[q]++;cz[sub(y,q)]++;}
    ll closed=0; for(int z=0;z<k;z++){ if(cz[z]>c[z])die("recount cap"); if(w[z]&&cz[z]>c[z]-lambda)closed++; } closedMax=closed;
    for(int q=0;q<k;q++) if(ca[q]!=a[q]||cb[q]!=b[q]) die("recount demand"); }
  printf("OK %s k=%d d=%lld lambda=%lld maxchar=%.4f joins<=%d paths_longer_than_1=%lld not_open_at_end=%lld growth_checks=%lld\n",argv[1],k,d,lambda,mx,maxJ,longP,closedMax,growthChecks);
}
