// Referee A: Theorem 3 of KLNK carried out on whole trees AT the theorem's size, strict lemma, recount from definition.
// usage: whole d1 [d2..] mode(s|d) core(path|bin|rand) bunch(eq|mix|hubs) seed [control: noC2|oneSide|hub|nolambda]
#include <bits/stdc++.h>
using namespace std; typedef long long ll;
static int k; static vector<int> D; static int ADD[64][64],NEG[64];
static void die(const string&s){printf("FAIL %s\n",s.c_str());exit(1);}
static inline int sub(int a,int b){return ADD[a][NEG[b]];}
int main(int ac,char**av){
  int p=1; while(p<ac&&isdigit(av[p][0]))D.push_back(atoi(av[p++]));
  char mode=av[p++][0]; string core=av[p++],bunch=av[p++]; int seed=atoi(av[p++]); string ctl=p<ac?av[p]:"";
  k=1;for(int d:D)k*=d; int g=D.size();
  auto dec=[&](int a){vector<int>v;for(int d:D){v.push_back(a%d);a/=d;}return v;};
  auto enc=[&](vector<int>v){int a=0;for(int j=g-1;j>=0;j--)a=a*D[j]+v[j];return a;};
  for(int a=0;a<k;a++){for(int b=0;b<k;b++){auto u=dec(a),v=dec(b);for(int j=0;j<g;j++)u[j]=(u[j]+v[j])%D[j];ADD[a][b]=enc(u);}}
  for(int a=0;a<k;a++)for(int b=0;b<k;b++)if(ADD[a][b]==0)NEG[a]=b;
  double L=log(32.0*pow(k,4)); ll W=(ll)ceil(max(4e5*L,400*g*log(16.0*g*pow(k,4))));
  mt19937_64 rng(seed);
  // tree of inner nodes
  auto bsize=[&](ll r,ll i)->ll{ if(bunch=="eq")return k-1; if(bunch=="mix") return (r%7==3)?1:(k-1);
      return (r%1000==0)?50*k:k-1; };
  // smallest i with sum min(t,k) >= 5Wk
  ll need=5*W*k, i=0, Qa=0; while(Qa<need){Qa+=min<ll>(bsize(i,0),k);i++;}
  if(i>=W*k) die("shape cannot reach 5Wk with i<Wk");
  vector<int32_t> par(i,-1); vector<uint8_t> col(i,0);
  for(ll v=1;v<i;v++){par[v]= core=="path"?v-1: core=="bin"?(v-1)/2: (int)(rng()%v); col[v]=col[par[v]]^1;}
  ll nleaf=0; for(ll r=0;r<i;r++)nleaf+=bsize(r,i); ll n=i+nleaf,m=n-1;
  bool dif=mode=='d'; if(dif&&g!=1)die("d needs cyclic");
  ll sumcol[2]={0,0},lv[2]={0,0}; for(ll r=0;r<i;r++){sumcol[col[r]]+=min<ll>(bsize(r,i),k);lv[col[r]]+=bsize(r,i);}
  int bc= sumcol[0]>=sumcol[1]?0:1;          // colour of bearers in S
  auto inS=[&](ll r){return !dif||col[r]==bc;};
  ll Q=0;for(ll r=0;r<i;r++)if(inS(r))Q+=min<ll>(bsize(r,i),k);
  ll qt= dif?lv[bc]:nleaf, qb=nleaf-qt; ll ne=qb%k, beta=qb/k;
  // E: ne bottom leaves, taken from first bottom bearers
  vector<pair<int,int>>E; vector<int> eAt; {ll left=ne;for(ll r=0;r<i&&left;r++)if(!inS(r)){ll t=min<ll>(left,bsize(r,i));for(ll h=0;h<t;h++)eAt.push_back(r);left-=t;}}
  vector<int> eCnt(i,0); for(int r:eAt)eCnt[r]++;
  vector<uint8_t>x(i),xe(ne);
  auto pat=[&](ll r)->int{return dif?x[r]:NEG[x[r]];};
  auto val=[&](int top,int bot){return sub(top,bot);};
  auto cval=[&](int a,int va,int b){ /* core edge a-b */ return 0;};
  vector<ll>Ns(k,0),Ms(k,0);
  if(dif){for(int a=0;a<k;a++){Ns[a]=(m-a)/k+1;Ms[a]=Ns[a]-(a==0);}}
  else{for(int a=0;a<k;a++){Ns[a]=n/k+(a<n%k);Ms[a]=Ns[a]-(a==0);}}
  vector<ll>N(k),M(k); vector<ll> w(k),c(k); ll Delta=(ll)ceil(sqrt(3.0*(W+1)*L)); ll M0=4*(Delta+2);
  int tries=0; int C2sum=0;
  for(;;){
    if(++tries>2000)die("no numbering");
    for(ll r=0;r<i;r++)x[r]=rng()%k; for(ll h=0;h<ne;h++)xe[h]=rng()%k;
    int c1=0; vector<int>mult(k,0); auto times=[&](int z,ll t){int o=0;for(ll h=0;h<t%k;h++)o=ADD[o][z];return o;};
    int ptop=0; for(ll r=0;r<i;r++){ll t=bsize(r,i); if(inS(r))ptop=ADD[ptop][times(pat(r),t)]; else c1=ADD[c1][times(pat(r),t-eCnt[r])];}
    vector<ll>nu(k,0),mu(k,0);
    for(ll r=0;r<i;r++)nu[x[r]]++; for(ll h=0;h<ne;h++)nu[xe[h]]++;
    for(ll v=1;v<i;v++){ll u=par[v]; mu[!dif?ADD[x[u]][x[v]]: (col[u]!=bc? val(x[u],x[v]) : val(x[v],x[u]))]++;}
    // colour 'top' = colour opposite to bc
    for(ll h=0;h<ne;h++){int r=eAt[h]; mu[!dif?ADD[x[r]][xe[h]]: val(x[r],xe[h])]++;}
    for(int a=0;a<k;a++){N[a]=Ns[a]-nu[a]-beta;M[a]=Ms[a]-mu[a]-beta;}
    int sd=0;for(int a=0;a<k;a++){for(ll h=0;h<((N[a]-M[a])%k+k)%k;h++)sd=ADD[sd][a];}
    if(c1!=0 && ctl!="noC2")continue; if(ctl!="noC2"&&ptop!=sd)continue; if(ctl=="noC2"&&(c1!=0||ptop==sd))continue;
    break;
  }
  ll mx=0;for(int a=0;a<k;a++){mx=max<ll>(mx,llabs(N[a]-qt/k));mx=max<ll>(mx,llabs(M[a]-qt/k));}
  if(mx>Delta+2+1)die("flatness");
  for(ll r=0;r<i;r++)if(inS(r)){w[pat(r)]+=min<ll>(bsize(r,i),k);c[pat(r)]+=bsize(r,i);}
  // spread
  double sp=0;{vector<int>j(g);for(int chi=1;chi<k;chi++){auto h=dec(chi);double re=0,im=0;for(int z=0;z<k;z++){auto v=dec(z);double th=0;for(int t=0;t<g;t++)th+=2*M_PI*h[t]*v[t]/D[t];re+=w[z]*cos(th);im+=w[z]*sin(th);}sp=max(sp,hypot(re,im)/Q);}}
  if(sp>0.01)die("spread");
  ll s=LLONG_MAX;for(int a=0;a<k;a++)s=min({s,N[a],M[a]});s-=M0; if(s<0)die("s<0");
  vector<ll>a(k),l(k);ll d=0,dl=0;for(int y=0;y<k;y++){a[y]=N[y]-s;l[y]=M[y]-s;d+=a[y];dl+=l[y];if(a[y]<M0||a[y]>2*M0||l[y]<M0||l[y]>2*M0)die("range");}
  if(d!=dl||d!=qt-k*s)die("sums");
  ll lam=2*(ll)ceil(log((double)M0*k)/log(5.0))+4; if(lam>Delta)die("lambda>Delta");
  if(Q<100*(d+lam*k))die("supply");
  // strict lemma: shortest augmenting path over elements, only open patterns
  vector<ll>fy=a,fl=l,use(k,0); vector<vector<ll>>P(k,vector<ll>(k,0)); ll done=0,maxj=0,longer=0;
  while(done<d){
    vector<int>prevL(k,-1),prevY(k,-1),dist(k,-1); deque<int>q;
    for(int y=0;y<k;y++)if(fy[y]){dist[y]=0;q.push_back(y);} int end=-1;
    while(!q.empty()&&end<0){int y=q.front();q.pop_front();
      for(int lv_=0;lv_<k&&end<0;lv_++){int z=sub(y,lv_); if(prevL[lv_]>=0||w[z]==0||use[z]>c[z]-lam)continue; prevL[lv_]=y; if(fl[lv_]){end=lv_;break;}
        for(int y2=0;y2<k;y2++)if(P[y2][lv_]&&dist[y2]<0){dist[y2]=dist[y]+1;prevY[y2]=lv_;q.push_back(y2);}}}
    if(end<0)die("no augmenting path");
    int ll_=end,joins=0; while(true){int y=prevL[ll_];int z=sub(y,ll_);P[y][ll_]++;use[z]++;joins++; if(dist[y]==0){fy[y]--;break;} int l2=prevY[y];P[y][l2]--;use[sub(y,l2)]--;ll_=l2;}
    fl[end]--;done++; maxj=max<ll>(maxj,joins); if(joins>1)longer++;
    if(joins>lam)die("path longer than lambda");
  }
  for(int z=0;z<k;z++)if(use[z]>c[z])die("capacity");
  // hand pairs to leaves of S
  vector<vector<int>>want(k); for(int y=0;y<k;y++)for(int lv_=0;lv_<k;lv_++)for(ll h=0;h<P[y][lv_];h++)want[sub(y,lv_)].push_back(y);
  vector<ll>off(i+1,0);for(ll r=0;r<i;r++)off[r+1]=off[r]+bsize(r,i);
  vector<uint8_t>leaf(nleaf,255);
  for(int h=0,last=-1,u=0;h<ne;h++){int r=eAt[h];if(r!=last){last=r;u=0;} leaf[off[r]+u++]=xe[h];}
  vector<vector<ll>>pool[2];pool[0].assign(k,{});pool[1].assign(k,{});
  for(ll r=0;r<i;r++){int side=inS(r)?0:1;int z=pat(r);for(ll h=off[r];h<off[r+1];h++){if(leaf[h]!=255)continue; if(side==0&&!want[z].empty()){leaf[h]=want[z].back();want[z].pop_back();}else pool[side][z].push_back(h);}}
  for(int z=0;z<k;z++)if(!want[z].empty())die("pair without leaf");
  // blocks: zero-sum k-sets (EGZ) then Hall by backtracking
  map<vector<int>,vector<int>>memo;
  auto hall=[&](const vector<int>&zs)->vector<int>&{auto it=memo.find(zs);if(it!=memo.end())return it->second;vector<int>y(k);vector<char>uy(k,0),uv(k,0);
    function<bool(int)>rec=[&](int t){if(t==k)return true;for(int a_=0;a_<k;a_++){int v=sub(a_,zs[t]);if(uy[a_]||uv[v])continue;uy[a_]=uv[v]=1;y[t]=a_;if(rec(t+1))return true;uy[a_]=uv[v]=0;}return false;};
    if(ctl=="idHall"){for(int t=0;t<k;t++)y[t]=t;} else if(!rec(0))die("Hall");return memo[zs]=y;};
  auto numberBlock=[&](int side,const vector<int>&zs){auto&y=hall(zs);for(int t=0;t<k;t++){auto&v=pool[side][zs[t]];if(v.empty())die("empty pool");leaf[v.back()]=y[t];v.pop_back();}};
  for(int side=0;side<2;side++){
    auto total=[&](){ll t=0;for(int z=0;z<k;z++)t+=pool[side][z].size();return t;};
    for(int z=0;z<k;z++)while((ll)pool[side][z].size()>=2*k)numberBlock(side,vector<int>(k,z));
    while(total()){
      ll T=total(); if(T%k)die("pool not multiple of k");
      // DP: choose k items with sum 0
      vector<int>have(k);for(int z=0;z<k;z++)have[z]=min<ll>(pool[side][z].size(),k);
      vector<vector<vector<int>>>bk(k+1,vector<vector<int>>(k*1));
      vector<vector<char>>ok(k+1,vector<char>(k,0));vector<vector<int>>take(k+1,vector<int>(k,0));
      vector<vector<vector<char>>>R(k+1,vector<vector<char>>(k+1,vector<char>(k,0)));R[0][0][0]=1;
      for(int z=0;z<k;z++){for(int cnt=0;cnt<=k;cnt++)for(int sm=0;sm<k;sm++){int zz=sm;for(int h=0;h<=have[z]&&h+cnt<=k;h++){if(R[z][cnt][sm])R[z+1][cnt+h][zz]=1;zz=ADD[zz][z];}}}
      if(!R[k][k][0])die("no zero-sum block");
      vector<int>zs;int cnt=k,sm=0;for(int z=k-1;z>=0;z--){bool f=0;for(int h=0;h<=have[z]&&h<=cnt&&!f;h++){int back=sm;for(int t=0;t<h;t++)back=sub(back,z);if(R[z][cnt-h][back]){for(int t=0;t<h;t++)zs.push_back(z);cnt-=h;sm=back;f=1;}}if(!f)die("trace");}
      sort(zs.begin(),zs.end());numberBlock(side,zs);
    }
  }
  // recount from the definition
  vector<ll>nc(k,0),vc(k,0);
  for(ll r=0;r<i;r++)nc[x[r]]++;
  auto edge=[&](int cu,int xu,int xv){ /* cu = colour of u; top colour is !bc */ vc[!dif?ADD[xu][xv]:(cu!=bc?sub(xu,xv):sub(xv,xu))]++;};
  for(ll v=1;v<i;v++)edge(col[par[v]],x[par[v]],x[v]);
  for(ll r=0;r<i;r++)for(ll h=off[r];h<off[r+1];h++){if(leaf[h]>=k)die("unnumbered");nc[leaf[h]]++;edge(col[r],x[r],leaf[h]);}
  if(!dif){ll lo=LLONG_MAX,hi=0,lo2=LLONG_MAX,hi2=0;for(int t=0;t<k;t++){lo=min(lo,nc[t]);hi=max(hi,nc[t]);lo2=min(lo2,vc[t]);hi2=max(hi2,vc[t]);}if(hi-lo>1||hi2-lo2>1)die("not cordial");}
  else for(int t=0;t<k;t++)if(nc[t]!=Ns[t]||vc[t]!=Ms[t])die("not gracious");
  printf("OK k=%d %s %s %s n=%lld i=%lld W=%lld Q/(5Wk)=%.3f spread=%.5f dev/(Delta+2)=%.2f d=%lld supplyQ/need=%.2f maxjoins=%lld lambda=%lld longpaths=%lld tries=%d\n",k,dif?"diff":"sum",core.c_str(),bunch.c_str(),n,i,W,(double)Q/need,sp,(double)mx/(Delta+2),d,(double)Q/(100.0*(d+lam*k)),maxj,lam,longer,tries);
}
