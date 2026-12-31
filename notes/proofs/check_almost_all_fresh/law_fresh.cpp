// Fresh reader: the law of section 3 with the chain repair of 3.7, written from the page. usage: law K N eta < table lines "k t i j v" / "k f t d v" / "k p s v"
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;typedef long long ll;typedef double D;
int K;ll N,U;D eta;float nr[3][2][130][130],fr[3][2][101],ps[3][200];
vector<char>X,FL;D s_[3];ll xs;
int cellof(ll x){return x/U;}
bool freeplace(ll z){if(z<36*U)return 0;if(z<39*U)return (z-36*U)%2==0;return z<N;}
inline void psi3(ll x,ll j,D*o){ // densities*U of the table; x low coordinate, j high coordinate, both free, x+j<N
  o[0]=o[1]=o[2]=0;ll z=x+j;if(!freeplace(z))return;
  if(j==6){int i=x/U;if(i==45||i==46)for(int k=0;k<3;k++)o[k]=s_[k];return;}
  D m=z<39*U?2:1;
  if(x<11*U){int s=z/U;if(s<200)for(int k=0;k<3;k++)o[k]=m*ps[k][s];return;}
  ll i=x/U,c=j/U;int t=(x%U+j%U>=U);if(llabs(i-c)>50)return;
  if(i+c>=120)for(int k=0;k<3;k++)o[k]=fr[k][t][i-c+50];else for(int k=0;k<3;k++)o[k]=m*nr[k][t][i][c];}
template<class F>void pairs(F f){ // every unordered pair x<y=N-j that can carry Psi or G, once; f(x,j)
  #pragma omp parallel for schedule(dynamic,256)
  for(ll x=0;x<=N/2+60*U;x++){if(!X[x])continue;
    if(x<11*U){for(ll j=21*U;j<86*U;j++)f(x,j);continue;}
    ll a=max(21*U,x-52*U),b=min(N-x-1,x+52*U);
    if(x>=45*U&&x<47*U)f(x,6);
    for(ll j=a;j<=b;j++)if(X[N-j])f(x,j);}}
int main(int c_,char**v){K=atoi(v[1]);N=atoll(v[2]);eta=atof(v[3]);U=1;for(int i=1;i<K;i++)U*=3;ll n=N+1;
  string a,b;while(cin>>a>>b){int k=a=="I"?0:a=="1"?1:2;if(b=="p"){int s;D w;cin>>s>>w;ps[k][s]=w;}else if(b=="f"){int t,d;D w;cin>>t>>d>>w;fr[k][t][d+50]=w;}else{int t=stoi(b),i,j;D w;cin>>i>>j>>w;nr[k][t][i][j]=w;}}
  X.assign(n,1);auto use=[&](ll x){if(!X[x]){puts("clash");exit(1);}X[x]=0;};for(int i:{0,6,7,8,9,10,11})use(i);for(int i=0;i<6;i++)use(N-i);
  vector<ll>sl,sh;vector<pair<ll,ll>>pr;
  for(ll q=1;q<=U;q*=3)for(ll r=0;r<q;r++){use(4*q+r);sl.push_back(4*q+r);use(N-7*q-r);sh.push_back(N-7*q-r);use(15*q+r);use(N-20*q-r);pr.push_back({15*q+r,N-20*q-r});for(int t=8;t<20;t++)use(N-t*q-r);for(int t:{17,18,19,20,21,22,23,24,25,26,27,30})use(t*q+r);}
  ll f=0;for(char x:X)f+=x;xs=N-6;ll hs=3*U-1,hp=hs/2,h0=hs+hp,mL=(f+2)/3,m=f-mL;D rho=(D)mL/m,lam=(D)mL/f;s_[0]=1-lam;s_[1]=s_[2]=lam/2;
  ll fl=0;for(ll z=0;z<N;z++)fl+=freeplace(z);printf("N=%lld U=%lld N/U=%.0f eps~%.2e f=%lld free lengths %lld = h0+m+mL %lld; |sl|=%zu hs/2=%lld |pr|=%zu\n",N,U,(D)N/U,3.*U/n,f,fl,h0+f,sl.size(),hs/2,pr.size());
  // wide edges
  ll wid=(ll)(0.52*N);vector<ll>pre(n+1,0);for(ll i=0;i<n;i++)pre[i+1]=pre[i]+X[i];vector<D>w(n,0),Wl(n,0);
  for(ll x=0;x<n;x++)if(X[x])w[x]=eta/n*(pre[min(N,x+wid)+1]-pre[max(0ll,x-wid)]-1);
  vector<ll>us;for(ll i=0;i<n;i++)if(!X[i])us.push_back(i);vector<int>both(n,0);for(size_t i=0;i<us.size();i++)for(size_t j=0;j<i;j++)both[us[i]-us[j]]++;
  for(ll l=1;l<=wid;l++){ll c=(N+1-l)-((N-l+1)-pre[N-l+1])-((n-l)-(pre[n]-pre[l]))+both[l];Wl[l]=2*eta/n*c;}
  int T=omp_get_max_threads();
  auto reduce=[&](vector<vector<D>>&B,vector<D>&o){o.assign(n,0);for(auto&t:B)for(ll i=0;i<n;i++)o[i]+=t[i];};
  vector<D>SP,SG;{vector<vector<D>>B(T,vector<D>(n,0)),C=B;pairs([&](ll x,ll j){int t=omp_get_thread_num();D o[3];psi3(x,j,o);ll z=x+j;B[t][z]+=(o[0]+o[1]+o[2])/U;if(llabs(x-j)<50*U)C[t][z]+=1./(50*U);});reduce(B,SP);reduce(C,SG);}
  D e1=0;for(ll z=36*U;z<N-1;z++)if(freeplace(z))e1=max(e1,fabs(SP[z]-1));printf("place sums of Psi: off 1 by at most %.2e\n",e1);
  vector<D>c(n,0),H,phi(n+1),fac(n,0),Dd;for(ll x=0;x<n;x++)if(X[x])c[x]=(D)m/f;D q0;ll A=(ll)floor(.49*N),B_=(ll)ceil(.51*N);
  auto q=[&](ll x){return x<=.49*N?1.:x>=.51*N?0.:q0;};
  auto setup=[&](){D s1=0,s2=0;for(ll x=0;x<n;x++){if(x<=.49*N)s1+=c[x];else if(x<.51*N)s2+=c[x];}q0=(m/2.-s1)/s2;
    vector<vector<D>>B(T,vector<D>(n,0));
    #pragma omp parallel for
    for(ll x=0;x<n;x++)if(X[x]){int t=omp_get_thread_num();D qq=q(x),g=c[x]/m*2;if(qq>0)for(ll e:sl)B[t][llabs(x-e)]+=g*qq;if(qq<1)for(ll e:sh)B[t][llabs(x-e)]+=g*(1-qq);
      for(auto&p:pr){if(qq>0)B[t][llabs(x-p.first)]+=c[x]/m*qq;if(qq<1)B[t][llabs(x-p.second)]+=c[x]/m*(1-qq);}}
    reduce(B,H);D r=0;for(ll z=0;z<N;z++){r+=H[N-z];phi[z]=1-r/h0;}
    for(ll z=0;z<N;z++){D E=phi[z]*SP[z]+(1-phi[z])*SG[z];fac[z]=freeplace(z)?(1-H[N-z]-Wl[N-z])/E:0;}};
  auto FF=[&](ll x,ll j,D*o){psi3(x,j,o);ll z=x+j;if(!freeplace(z)){o[0]=o[1]=o[2]=0;return;}D g=llabs(x-j)<50*U?(1-phi[z])/50:0;for(int k=0;k<3;k++)o[k]=(phi[z]*o[k]+g*s_[k])*fac[z]/U;};
  vector<D>P0,L0;
  auto rows=[&](){vector<vector<D>>B(T,vector<D>(n,0)),C=B,E=B;pairs([&](ll x,ll j){int t=omp_get_thread_num();D o[3];FF(x,j,o);ll y=N-j;D s=o[0]+o[1]+o[2];B[t][x]+=s;B[t][y]+=s;C[t][x]+=o[1];E[t][y]+=o[1];C[t][y]+=o[2];E[t][x]+=o[2];});reduce(B,Dd);reduce(C,P0);reduce(E,L0);for(ll x=0;x<n;x++){Dd[x]+=2*w[x];P0[x]+=w[x];L0[x]+=w[x];}};
  for(int it=0;it<40;it++){setup();rows();D ch=0,S=0;for(ll x=0;x<n;x++)if(X[x]){D nc=(1-lam)*(Dd[x]-1);ch=max(ch,fabs(nc-c[x]));c[x]=nc;S+=nc;}if(it<3||ch<1e-12)printf("it %d change %.2e sum c - m %.1e q0 %.4f\n",it,ch,S-m,q0);if(ch<1e-12)break;}
  setup();rows();
  D cm=9,cM=0,mid=0,Hm=0,Hf=0;for(ll x=0;x<n;x++)if(X[x]){cm=min(cm,c[x]);cM=max(cM,c[x]);if(min(x,N-x)>=90*U)mid=max(mid,fabs(c[x]-2./3));}for(ll l=1;l<=N;l++){Hm=max(Hm,H[l]);if(H[l]>1e-15&&!freeplace(N-l))Hf=1;}printf("c in [%.4f,%.4f]; |c-2/3| from 90U on %.5f; H max %.2e; H on used length? %.0f\n",cm,cM,mid,Hm,Hf);
  vector<D>ra(n,0),rb(n,0);D sa=0,sb=0;for(ll x=0;x<n;x++)if(X[x]){ra[x]=lam*(Dd[x]-1)-P0[x];rb[x]=1-(1-lam)*(Dd[x]-1)-L0[x];sa+=ra[x];sb+=rb[x];}printf("sum a - sum b %.1e\n",sa-sb);
  // Lemma 3 flux
  {D r1=0,r2=0,m1=0,m2=0;ll last=(N/2-51*U)/U;for(ll C=0;C<last;C++){for(ll x=C*U;x<(C+1)*U;x++){if(X[x]){r1+=ra[x];r2-=rb[x];}if(X[N-x]){r1-=rb[N-x];r2+=ra[N-x];}}m1=max(m1,fabs(r1)/U);m2=max(m2,fabs(r2)/U);}printf("largest |R1| %.2e |R2| %.2e\n",m1,m2);}
  // blocks
  vector<int>bl(n,-1);vector<pair<ll,ll>>bk; // [lo,hi] intervals
  {vector<ll>lo;for(ll i=11;(i+1)*U<=N/2;i++)if(X[i*U])lo.push_back(i);vector<ll>hi;for(ll j=21;(j+1)*U<=N/2;j++)hi.push_back(j);
   for(ll i:lo)bk.push_back({i*U,(i+1)*U-1});ll s=bk.back().second+1,e=N-(hi.back()+1)*U;/* s..e left over */ll h=(e-s+1)/2;int nl=bk.size();bk.back().second+=h;for(size_t k=hi.size();k--;)bk.push_back({N-(hi[k]+1)*U+1,N-hi[k]*U});bk[nl].first=s+h;
   ll tot=0,mn=1e18,mx=0;for(size_t k=0;k<bk.size();k++){ll z=bk[k].second-bk[k].first+1;mn=min(mn,z);mx=max(mx,z);for(ll x=bk[k].first;x<=bk[k].second;x++){if(bl[x]>=0||!X[x])puts("block clash");bl[x]=k;tot++;}}
   printf("blocks %zu sizes %lld..%lld cover %lld of %lld (thin %lld)\n",bk.size(),mn,mx,tot,f,f-tot-1);
   int I0=nl-1,I1=nl,nb=bk.size();auto low=[&](int k){return k<nl;};auto cell=[&](int k){return low(k)?bk[k].first/U:(N-bk[k].second)/U;};
   auto partner=[&](int p,int r){if(p==r)return false;if(p==I0||p==I1||r==I0||r==I1||low(p)==low(r)){return bk[p].second+bk[r].second-N<=35*U&&bk[p].first+bk[r].first-N>=-35*U;}ll i=low(p)?cell(p):cell(r),j=low(p)?cell(r):cell(p);return llabs(i-j)<=35&&i+j>=39;};
   vector<vector<int>>pa(nb);vector<D>pM(nb,0);for(int p=0;p<nb;p++){int r0=max(0,nb-1-p-60),r1=min(nb-1,nb-1-p+60);for(int r=r0;r<=r1;r++)if(partner(p,r)){pa[p].push_back(r);pM[p]+=bk[r].second-bk[r].first+1;}}
   // step 0
   vector<D>da(n,0),db(n,0);// what thin and x* add
   vector<D>ta(n,0),tb(n,0);// per pair amounts
   auto zero=[&](ll x,vector<ll>&Y){D A=ra[x]/Y.size(),B=rb[x]/Y.size();ta[x]=A;tb[x]=B;for(ll y:Y){rb[y]-=A;ra[y]-=B;}ra[x]=rb[x]=0;};
   for(ll x=0;x<11*U;x++)if(X[x]){vector<ll>Y;for(ll z=50*U;z<81*U;z++)Y.push_back(N-(z-x));zero(x,Y);}{vector<ll>Y;for(ll x=45*U;x<47*U;x++)Y.push_back(x);zero(xs,Y);}
   // step i
   vector<D>pa_x(n,0);vector<D>add(nb,0);for(ll x=0;x<n;x++)if(bl[x]>=0){pa_x[x]=ra[x]/pM[bl[x]];for(int r:pa[bl[x]])add[r]+=pa_x[x];}for(ll y=0;y<n;y++)if(bl[y]>=0)rb[y]-=add[bl[y]];
   // step ii
   vector<D>mean(nb,0),le(n,0);for(ll y=0;y<n;y++)if(bl[y]>=0)mean[bl[y]]+=rb[y];for(int k=0;k<nb;k++)mean[k]/=bk[k].second-bk[k].first+1;for(ll y=0;y<n;y++)if(bl[y]>=0)le[y]=(rb[y]-mean[bl[y]])/pM[bl[y]];
   // step iii: ch[leaf block][parent block - offset]
   vector<unordered_map<int,D>>ch(nb);D Phi=0,PM=0;size_t cp=1e9;for(int k=0;k+1<nb;k++){ll z=bk[k].second-bk[k].first+1,z2=bk[k+1].second-bk[k+1].first+1;Phi+=mean[k]*z;PM=max(PM,fabs(Phi)/U);vector<int>C;D M=0;for(int r:pa[k])if(partner(k+1,r)){C.push_back(r);M+=bk[r].second-bk[r].first+1;}cp=min(cp,C.size());for(int r:C){ch[k][r]+=Phi/z/M;ch[k+1][r]-=Phi/z2/M;}}
   printf("chain: largest |Phi|/U %.2e, left at the end %.1e, least common partner blocks %zu\n",PM,(Phi+mean[nb-1]*U)/U,cp);
   // the changed J, written out for every pair, and everything summed again
   vector<vector<unsigned char>>isp;vector<vector<D>>cht(nb,vector<D>(125,0));vector<vector<char>>ptab(nb,vector<char>(125,0));auto off=[&](int p,int r){return r-(nb-1-p)+62;};
   for(int p=0;p<nb;p++){for(int r:pa[p])ptab[p][off(p,r)]=1;for(auto&e:ch[p])cht[p][off(p,e.first)]=e.second;}
   vector<vector<D>>Bp(T,vector<D>(n,0)),Bl=Bp,Bi=Bp,Bz=Bp;vector<array<D,8>>mins(T);for(auto&z:mins)z.fill(9);
   vector<vector<D>>jl=Bp;
   pairs([&](ll x,ll j){int t=omp_get_thread_num();D o[3];FF(x,j,o);ll y=N-j,z=x+j;D wd=y-x<=wid?eta/n:0;D J1=o[1]+wd,J2=o[2]+wd,tot=o[0]+o[1]+o[2]+2*wd;bool chg=0;
     if(x<11*U){if(z>=50*U&&z<81*U){J1+=ta[x];J2+=tb[x];chg=1;}}
     else if(j==6){J2+=ta[y];J1+=tb[y];chg=1;}
     else{int p=bl[x],r=bl[y];int q1=off(r,p),q2=off(p,r);if(q1>=0&&q1<125&&ptab[r][q1]){J1+=pa_x[x]+le[y]+cht[r][q1];J2+=pa_x[y]+le[x]+cht[p][q2];chg=1;}}
     D JI=tot-J1-J2;auto&M=mins[t];D e=min(J1,J2)*U,ei=JI*U;bool mdl=(x>=90*U&&j>=90*U);
     if(chg){int s=x<11*U?4:j==6?6:mdl?2:0;M[s]=min(M[s],e);M[s+1]=min(M[s+1],ei);}else if(e<-1e-12||ei<-1e-12)M[0]=-99;
     // (L4)(b)
     if(x>=11*U&&j>=21*U&&llabs(x/U-j/U)<=35&&freeplace(z)&&y-x>N/2&&e<1e-4)M[7]=-55;
     Bp[t][x]+=J1;Bl[t][y]+=J1;Bp[t][y]+=J2;Bl[t][x]+=J2;Bi[t][x]+=JI;Bi[t][y]+=JI;Bz[t][z]+=tot;jl[t][z]+=J1+J2;});
   vector<D>p,l,i,zz,jj;reduce(Bp,p);reduce(Bl,l);reduce(Bi,i);reduce(Bz,zz);reduce(jl,jj);
   // wide edges on pairs not visited: subtract those visited
   vector<vector<D>>vw(T,vector<D>(n,0)),vz=vw;pairs([&](ll x,ll j){int t=omp_get_thread_num();if(N-j-x<=wid){vw[t][x]+=eta/n;vw[t][N-j]+=eta/n;vz[t][x+j]+=2*eta/n;}});vector<D>vv,vq;reduce(vw,vv);reduce(vz,vq);
   D e1=0,e2=0,e3=0,e4=0,jm=9;for(ll x=0;x<n;x++)if(X[x]){D r=w[x]-vv[x];e1=max(e1,fabs(p[x]+r-rho*c[x]));e2=max(e2,fabs(l[x]+r-(1-c[x])));e3=max(e3,fabs(i[x]-2*c[x]));}
   for(ll z=0;z<N;z++){D g=zz[z]+Wl[N-z]-vq[z]+H[N-z];e4=max(e4,fabs(g-(freeplace(z)?1:0)));if(freeplace(z))jm=min(jm,jj[z]+Wl[N-z]-vq[z]);}
   printf("(L1) errors: parents %.1e leaves %.1e inner %.1e; (L2) error %.1e; least J(l) %.4f\n",e1,e2,e3,e4,jm);
   array<D,8>M;M.fill(9);for(auto&t:mins)for(int k=0;k<8;k++)M[k]=min(M[k],t[k]);
   printf("least entry x U on changed pairs, J / J_I: ends %.5f / %.5f; from cell 90 on with middle %.5f / %.5f; thin %.5f / %.5f; x* %.5f; L4b flag %.0f\n",M[0],M[1],M[2],M[3],M[4],M[5],M[6],M[7]);}
}
