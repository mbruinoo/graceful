// Referee A: the law with extra stars (LEAFY section 3), adapted from reader B's law.cpp for the previous theorem.
// usage: python3 -I tab_A.py table.json | ./law_A K N eta
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef long long ll; typedef double db;
int K;ll U,N,Q3;db rho,lam,eta;const int R=60,T=160;const db TQ=6e7;
db nearv[3][2][170][170],farv[3][2][121],psi[3][170];
vector<db> S_;ll h1;
bool fullL(ll i){return i==11||i==12||i==13||i==14||i==16||i==28||i==29||i>=31;}
db tab(int k,int t,ll i,ll j){if(!fullL(i)||j<21||llabs(i-j)>R||i+j+t<36)return 0;return i+j>=T?farv[k][t][i-j+R]:nearv[k][t][i][j];}
vector<char> fr;                       // free numbers
vector<db> H,phi,nrm,Q1,Q2,c,D,par,lea,w;  // by place z (H too) / by number
db share(int k){return k==0?1-lam:lam/2;}
bool freeplace(ll z){return z>=39*U||(z>=36*U&&(z-36*U)%2==0);}
db sq(const vector<db>&q,ll a,ll b){a=max(a,0LL);b=min(b,N);return a<b?q[b]-q[a]:0;}   // sum over places a..b-1 (place <N)
vector<array<ll,2>> thin;              // intervals of thin numbers
void row(ll x,db*lo,db*hi){            // lo[k]: x is the smaller end; hi[k]: x is the larger end
  for(int k=0;k<3;k++)lo[k]=hi[k]=0;
  if(x<11*U){for(int k=0;k<3;k++)for(int s=36;s<115;s++)if(psi[k][s])lo[k]+=psi[k][s]*sq(Q1,s*U,(s+1)*U);}
  else {ll i=x/U;for(ll j=max(21LL,i-R);j<=i+R;j++)for(int k=0;k<3;k++){db t0=tab(k,0,i,j),t1=tab(k,1,i,j);if(t0)lo[k]+=t0*sq(Q1,x+j*U,(i+j+1)*U);if(t1)lo[k]+=t1*sq(Q1,(i+j+1)*U,x+(j+1)*U);}
    db g=sq(Q2,2*x-50*U+1,2*x+50*U)/50;for(int k=0;k<3;k++)lo[k]+=share(k)*g;
    if(i==45||i==46)for(int k=0;k<3;k++)lo[k]+=share(k)*sq(Q1,x+6,x+7);}
  ll y=N-x;
  if(y==6){for(int k=0;k<3;k++)hi[k]=share(k)*sq(Q1,45*U+6,47*U+6);}
  else if(y>=21*U){ll j=y/U;for(ll i=max(11LL,j-R);i<=j+R;i++)for(int k=0;k<3;k++){db t0=tab(k,0,i,j),t1=tab(k,1,i,j);if(t0)hi[k]+=t0*sq(Q1,y+i*U,(i+j+1)*U);if(t1)hi[k]+=t1*sq(Q1,(i+j+1)*U,y+(i+1)*U);}
    if(j<125)for(auto&I:thin){ll a=I[0]+y,b=I[1]+y;while(a<b){ll s=a/U,e=min(b,(s+1)*U);if(s<115)for(int k=0;k<3;k++)if(psi[k][s])hi[k]+=psi[k][s]*sq(Q1,a,e);a=e;}}
    db g=sq(Q2,2*y-50*U+1,2*y+50*U)/50;for(int k=0;k<3;k++)hi[k]+=share(k)*g;}
  for(int k=0;k<3;k++)lo[k]/=U,hi[k]/=U;
}
db entry(int k,ll x,ll y){             // part k of F at the pair x<y (explicit formula)
  ll j=N-y,z=x+j;if(!fr[x]||!fr[y]||!freeplace(z))return 0;db t=0;
  if(j==6)t=(x/U==45||x/U==46)?share(k):0;
  else if(x<11*U)t=z/U<115?psi[k][z/U]:0;
  else t=tab(k,(x%U+j%U>=U),x/U,j/U);
  db g=llabs(x-j)<50*U?share(k)/50:0;
  return nrm[z]*(phi[z]*t+(1-phi[z])*g)/U;}
struct Bl{ll a,b;ll cell;int end;};    // block of numbers [a,b); cell number, end 0 low 1 high
vector<Bl> B;vector<int> bl;
bool partner(int p,int q){             // may J(x->y), x in block p, y in block q, be changed?
  if(p==q)return false;const Bl&X=B[p],&Y=B[q];
  if(X.end!=Y.end&&X.b-X.a==U&&Y.b-Y.a==U)return llabs(X.cell-Y.cell)<=42&&X.cell+Y.cell>=39;
  ll mn=X.a+Y.a-N,mx=X.b-1+Y.b-1-N;return mn>=-35*U&&mx<=35*U;}
int main(int c_,char**v){K=atoi(v[1]);N=atoll(v[2]);eta=atof(v[3]);Q3=1;for(int i=0;i<K;i++)Q3*=3;U=Q3/3;ll n=N+1;
  {int ty,k,a,b,cc;ll val;while(scanf("%d%d%d%d%d%lld",&ty,&k,&a,&b,&cc,&val)==6){if(ty==0)psi[k][b]=val/TQ;else if(ty==2)farv[k][a][b+R]=val/TQ;else nearv[k][a][b][cc]=val/TQ;}}
  // front numbers from the front theorem
  fr.assign(N+1,1);auto use=[&](ll x){assert(fr[x]);fr[x]=0;};
  use(0);use(N);for(int j=1;j<=5;j++)use(N-j);for(int i=6;i<=11;i++)use(i);
  vector<array<ll,2>> loS,hiS,loP,hiP; // hook places as intervals of low / high coordinates
  for(ll q=1;q<Q3;q*=3){loS.push_back({4*q,5*q});hiS.push_back({7*q,8*q});loP.push_back({15*q,16*q});hiP.push_back({20*q,21*q});
    for(ll r=0;r<q;r++){use(4*q+r);use(15*q+r);use(N-7*q-r);use(N-20*q-r);for(int t=8;t<=19;t++)use(N-t*q-r);for(int t=17;t<=27;t++)use(t*q+r);use(30*q+r);}}
  ll nf=0;for(ll x=0;x<=N;x++)nf+=fr[x];h1=2*llround(1.367428*U/2);ll h0=3*(Q3-1)/2;ll m=llround((nf-13*h1)/1.25),mL=nf-m-h1;rho=db(mL-12*h1)/m;lam=.2;
  ll nl=0;for(ll z=0;z<N;z++)nl+=freeplace(z);assert(nl==h0+nf);
  for(ll x=0;x<11*U;)if(fr[x]){ll y=x;while(y<11*U&&fr[y])y++;thin.push_back({x,y});x=y;}else x++;
  ll ts=0;for(auto&I:thin)ts+=I[1]-I[0];assert(ts==3*U);
  printf("K %d U %lld N %lld N/U %.0f eps %.2e eta %.1e threads %d; free numbers %lld m %lld m_L %lld hooks %lld; thin intervals %zu\n",K,U,N,db(N)/U,db(Q3)/n,eta,omp_get_max_threads(),nf,m,mL,h0,thin.size());
  // table sums on places, G sums on places
  ll LW=ll(.52*N);vector<db> PT(N),W(N,0.);
  {vector<array<db,2>>S(500);for(int s=36;s<500;s++)for(int t=0;t<2;t++){db q=0;if(s<T+4)for(int i=11;i<s;i++)for(int k=0;k<3;k++)q+=tab(k,t,i,s-t-i);else q=1;S[s][t]=q;}
   for(ll z=0;z<N;z++){if(!freeplace(z)){PT[z]=0;continue;}ll s=z/U,r=z%U;if(s>=T+4){PT[z]=1;continue;}db ps=0;for(int k=0;k<3;k++)ps+=psi[k][s];
     PT[z]=((r+1)*S[s][0]+(U-1-r)*S[s][1])/U+3*ps;if((z-6)/U==45||(z-6)/U==46)PT[z]+=1./U;}}
  // wide edges: number of free pairs at each distance <=.52N, by intervals of used numbers
  w.assign(N+1,0.);{vector<ll>pf(N+2,0);for(ll x=0;x<=N;x++)pf[x+1]=pf[x]+fr[x];
   #pragma omp parallel for
   for(ll x=0;x<=N;x++)if(fr[x])w[x]=eta/n*(pf[min(N,x+LW)+1]-pf[max(0LL,x-LW)]-1);
   vector<array<ll,2>>us;for(ll x=0;x<=N;)if(!fr[x]){ll y=x;while(y<=N&&!fr[y])y++;us.push_back({x,y});x=y;}else x++;
   vector<ll>d2(2*N+6,0);auto D2=[&](ll q)->ll&{return d2[q+N+2];};
   for(auto&I:us)for(auto&J:us){D2(J[0]-I[1]+1)++;D2(J[0]-I[0]+1)--;D2(J[1]-I[1]+1)--;D2(J[1]-I[0]+1)++;}
   ll d1=0,e=0;vector<ll>both(N+1,0);for(ll q=-N-2;q<=N;q++){d1+=D2(q);e+=d1;if(q>=1)both[q]=e;}
   for(ll l=1;l<=LW;l++){ll used_lo=(N-l+1)-pf[N-l+1],used_hi=(N+1-l)-(pf[N+1]-pf[l]);W[N-l]=2*eta/n*((N+1-l)-used_lo-used_hi+both[l]);}}
  
  // extra-star share s, read off the table
  S_.assign(N+1,0.);{
    vector<db> meas(11,0),mom(11,0);for(auto&I:thin)for(ll x=I[0];x<I[1];x++){int cc=x/U;meas[cc]+=1./U;mom[cc]+=(x%U+.5)/U/U;}
    auto rd=[&](int end,ll cell,int a){db v[3]={0,0,0};for(int k=0;k<3;k++){for(ll o=max(0LL,cell-R);o<=cell+R;o++)v[k]+=end==0?tab(k,a,cell,o):tab(k,a,o,cell);
        if(end)for(int cc=0;cc<11;cc++)v[k]+=meas[cc]*psi[k][cc+cell]+mom[cc]*(psi[k][cc+cell+1]-psi[k][cc+cell]);}
      db L=end==0?v[2]:v[1];return max(0.,1-L-v[0]/2);};
    db vt[3]={0,0,0};for(int k=0;k<3;k++)for(int s=36;s<115;s++)vt[k]+=psi[k][s];db st=max(0.,1-vt[2]-vt[0]/2);
    for(auto&I:thin)for(ll x=I[0];x<I[1];x++)S_[x]=st;
    for(ll i=11;i<112;i++){if(fullL(i)){db s0=rd(0,i,0),s1=rd(0,i,1);for(ll r=0;r<U;r++)S_[i*U+r]=s0+(s1-s0)*(r+.5)/U;}}
    for(ll j=21;j<112;j++){db s0=rd(1,j,0),s1=rd(1,j,1);for(ll r=0;r<U;r++)S_[N-j*U-r]=s0+(s1-s0)*(r+.5)/U;}
    for(int end=0;end<2;end++){db tot=0;for(ll x=0;x<=N/2;x++){ll y=end?N-x:x;if(fr[y])tot+=S_[y];else S_[y]=0;}
      db f=(h1/2)/tot;printf("s at end %d: sum/U %.6f, scaled by %.6f\n",end,tot/U,f);for(ll x=0;x<=N/2;x++)S_[end?N-x:x]*=f;}
  }
  c.assign(N+1,0.);for(ll x=0;x<=N;x++)if(fr[x])c[x]=.8-.6*0;
  H.assign(N,0.);phi.assign(N,1.);nrm.assign(N,0.);Q1.assign(N+1,0.);Q2.assign(N+1,0.);D.assign(N+1,0.);par=D;lea=D;
  for(int it=0;;it++){
    db s1=0,s2=0;ll A=ll(.49*N),Z=ll(.51*N);for(ll x=0;x<=N;x++){if(x<=A)s1+=c[x];else if(x<Z)s2+=c[x];}db qm=(m/2.-s1)/s2;assert(qm>=0&&qm<=1);
    vector<db>cl(N+2,0.),ch(N+2,0.);for(ll x=0;x<=N;x++){db q=x<=A?1:x>=Z?0:qm;cl[x+1]=cl[x]+c[x]*q;ch[x+1]=ch[x]+c[N-x]*(1-(N-x<=A?1:N-x>=Z?0:qm));}
    auto cnt=[&](const vector<db>&p,const array<ll,2>&I,ll l){auto s=[&](ll a,ll b){a=max(a,0LL);b=min(b,N+1);return a<b?p[b]-p[a]:0.;};return s(I[0]+l,I[1]+l)+s(I[0]-l,I[1]-l);};
    #pragma omp parallel for
    for(ll z=0;z<N;z++){ll l=N-z;db q=0;for(auto&I:loS)q+=2*cnt(cl,I,l);for(auto&I:hiS)q+=2*cnt(ch,I,l);for(auto&I:loP)q+=cnt(cl,I,l);for(auto&I:hiP)q+=cnt(ch,I,l);H[z]=q/m;}
    // extra stars: q(x) mixture, diagonal removed, symmetric rank-one-off-diagonal correction at each end
    {db mm=0,mf=0;for(int end=0;end<2;end++){
        vector<ll>sup;for(ll x=0;x<=N/2;x++){ll y=end?N-x:x;if(S_[y]>0)sup.push_back(y);}
        vector<db>d(sup.size()),u(sup.size());db sd=0;for(size_t i=0;i<sup.size();i++){ll x=sup[i];db q=x<=A?1:x>=Z?0:qm;d[i]=c[x]*(end?1-q:q)*S_[x]/(h1/2);sd+=d[i];mm=max(mm,d[i]/sd*0+d[i]);}
        for(size_t i=0;i<u.size();i++)u[i]=d[i]/sqrt(sd);
        for(int w_=0;w_<50;w_++){db su=0;for(db v:u)su+=v;for(size_t i=0;i<u.size();i++)u[i]=d[i]/(su-u[i]);}
        {db su=0;for(db v:u)su+=v;for(size_t i=0;i<u.size();i++){mf=max(mf,fabs(u[i]*(su-u[i])-d[i]));}}
        ll span=sup.empty()?0:llabs(sup.back()-sup.front())+1;vector<db>uu(span,0.),sv(span,0.);ll b0=min(sup.front(),sup.back());
        for(size_t i=0;i<sup.size();i++){uu[sup[i]-b0]=u[i];sv[sup[i]-b0]=S_[sup[i]];}
        vector<db>corr(span,0.);
        #pragma omp parallel for schedule(dynamic,64)
        for(ll l=1;l<span;l++){db t=0;for(ll i=0;i+l<span;i++)t+=uu[i]*uu[i+l];corr[l]=2*t;}
        for(ll l=1;l<span;l++)H[N-l]+=db(h1)/m*corr[l];
      }
      // main term: x anywhere, y in the support of s
      vector<pair<ll,db>>sp;for(ll y=0;y<=N;y++)if(S_[y]>0)sp.push_back({y,S_[y]});
      #pragma omp parallel for schedule(dynamic,256)
      for(ll l=1;l<N;l++){db t=0;for(auto&p:sp){ll y=p.first;bool low=y<N/2;for(int sg=-1;sg<=1;sg+=2){ll x=y+sg*l;if(x<0||x>N||!fr[x])continue;db q=x<=A?1:x>=Z?0:qm;t+=c[x]*(low?q:1-q)*p.second/(h1/2);}}H[N-l]+=db(h1)/m*t;}
      if(it==0)printf("diagonal: largest d x U %.3e, residual of the solve %.1e\n",mm*U,mf);
    }
    db sH=0,mH=0;for(ll z=0;z<N;z++){sH+=H[z];mH=max(mH,H[z]);phi[z]=min(1.,max(0.,1-sH/(h0+h1)));if(H[z]>1e-300)assert(freeplace(z));}
    for(ll z=0;z<N;z++){if(freeplace(z)){db PG=(z%2?50*U:50*U-1)/db(50*U);nrm[z]=(1-H[z]-W[z])/(phi[z]*PT[z]+(1-phi[z])*PG);}Q1[z+1]=Q1[z]+nrm[z]*phi[z];Q2[z+1]=Q2[z]+nrm[z]*(1-phi[z]);}
    db ch2=0;
    #pragma omp parallel for reduction(max:ch2) schedule(dynamic,4096)
    for(ll x=0;x<=N;x++)if(fr[x]){db lo[3],hi[3];row(x,lo,hi);D[x]=lo[0]+lo[1]+lo[2]+hi[0]+hi[1]+hi[2]+2*w[x];par[x]=lo[1]+hi[2]+w[x];lea[x]=lo[2]+hi[1]+w[x];db cn=(D[x]-1-11*S_[x])/(1+rho);ch2=max(ch2,fabs(cn-c[x]));c[x]=cn;}
    db sc=0;for(ll x=0;x<=N;x++)sc+=c[x];
    if(ch2<1e-11||it>30){printf("fixed point after %d rounds, change %.1e; sum of hook and star edges %.9f of %lld, largest H %.2e; sum c - m = %.1e; q in the middle %.4f\n",it,ch2,sH,h0+h1,mH,sc-m,qm);break;}}
  db cmin=9,cmax=0,cb=0,cm=0;for(ll x=0;x<=N;x++)if(fr[x]){cmin=min(cmin,c[x]);cmax=max(cmax,c[x]);ll t=min(x,N-x);if(t>=115*U){db q=fabs(c[x]-.8);if(t<N/2-70*U)cb=max(cb,q);else cm=max(cm,q);}}
  printf("c between %.4f and %.4f; |c-4/5| at most %.5f in the strip, %.5f in the middle\n",cmin,cmax,cb,cm);
  // blocks
  ll M=(N+1)/(2*U),rem=N+1-2*M*U;for(ll i=11;i<M;i++)if(fullL(i))B.push_back({i*U,(i+1)*U,i,0});B.back().b+=rem/2;ll st=B.back().b;
  for(ll j=M-1;j>=21;j--){ll b=N+1-j*U;B.push_back({st,b,j,1});st=b;}int nb=B.size();bl.assign(N+1,-1);for(int i=0;i<nb;i++)for(ll x=B[i].a;x<B[i].b;x++){assert(fr[x]);bl[x]=i;}
  ll cov=0;for(ll x=0;x<=N;x++)cov+=fr[x]&&bl[x]<0;assert(cov==3*U+1);
  vector<db>a(N+1,0.),b(N+1,0.),a0,b0;db ra=0,rb=0,rs=0;for(ll x=0;x<=N;x++)if(fr[x]){a[x]=rho*c[x]+12*S_[x]-par[x];b[x]=1-c[x]-S_[x]-lea[x];ra=max(ra,fabs(a[x]));rb=max(rb,fabs(b[x]));if(min(x,N-x)>=115*U)rs=max(rs,max(fabs(a[x]),fabs(b[x])));}
  {db sa_=0,sb_=0,mL_=1;for(ll x=0;x<=N;x++)if(fr[x]){sa_+=a[x];sb_+=b[x];mL_=min(mL_,1-c[x]-S_[x]);}printf("sum a %.3e sum b %.3e, least leaf share %.4f\n",sa_,sb_,mL_);ll at=0;db g=9;for(ll x=0;x<=N;x++)if(fr[x]&&1-c[x]-S_[x]<g){g=1-c[x]-S_[x];at=x;}printf("  at x/U %.3f (N-x)/U %.3f: c %.4f s %.4f D %.4f H-at %.2e\n",db(at)/U,db(N-at)/U,c[at],S_[at],D[at],0.);}
  printf("residuals before repair: parents %.2e leaves %.2e (at least 115 cells from the ends: %.2e)\n",ra,rb,rs);
  // step 0: thin numbers, N-6
  a0=a;b0=b;{vector<db>pa(11*U+1,0.),pb(11*U+1,0.);for(ll x=0;x<11*U;x++){pa[x+1]=pa[x]+(fr[x]?a[x]:0);pb[x+1]=pb[x]+(fr[x]?b[x]:0);}
    for(ll j=39*U;j<81*U;j++){ll l=max(0LL,50*U-j),h=min(11*U,81*U-j);if(l<h){b[N-j]-=(pa[h]-pa[l])/(31*U);a[N-j]-=(pb[h]-pb[l])/(31*U);}}
    ll s=N-6;for(ll x=45*U;x<47*U;x++){b[x]-=a[s]/(2*U);a[x]-=b[s]/(2*U);}}
  // partners
  vector<vector<int>>PL(nb),PP(nb);vector<ll>SL(nb,0),SP(nb,0);
  for(int p=0;p<nb;p++){int mir=nb-1-p;for(int q=max(0,mir-95);q<=min(nb-1,mir+95);q++)if(partner(p,q)){PL[p].push_back(q);SL[p]+=B[q].b-B[q].a;PP[q].push_back(p);SP[q]+=B[p].b-B[p].a;}}
  // (i)
  vector<db>sa(nb,0.);for(ll x=0;x<=N;x++)if(bl[x]>=0)sa[bl[x]]+=a[x];vector<db>sh(nb,0.);for(int p=0;p<nb;p++)for(int q:PL[p])sh[q]+=sa[p]/SL[p];
  vector<db>sb(nb,0.),amax(nb,0.),dmax(nb,0.);for(ll x=0;x<=N;x++)if(bl[x]>=0){b[x]-=sh[bl[x]];sb[bl[x]]+=b[x];amax[bl[x]]=max(amax[bl[x]],fabs(a[x]));}
  // (ii)
  vector<db>dev(N+1,0.);for(ll x=0;x<=N;x++)if(bl[x]>=0){int q=bl[x];dev[x]=b[x]-sb[q]/(B[q].b-B[q].a);dmax[q]=max(dmax[q],fabs(dev[x]));}
  // (iii)
  vector<unordered_map<int,db>>del(nb);db F=0,fend=0,fstrip=0,fmid=0;size_t mc=999;for(int q=0;q+1<nb;q++){F+=sb[q];vector<int>co;ll s=0;for(int p:PP[q])if(partner(p,q+1)){co.push_back(p);s+=B[p].b-B[p].a;}mc=min(mc,co.size());
    ll t=min(B[q].a,N-B[q].a);db f=fabs(F)/U;(t<115*U?fend:t<N/2-70*U?fstrip:fmid)=max(t<115*U?fend:t<N/2-70*U?fstrip:fmid,f);
    for(int p:co){del[q][p]+=F/s/(B[q].b-B[q].a);del[q+1][p]-=F/s/(B[q+1].b-B[q+1].a);}}
  F+=sb[nb-1];printf("chain: %d blocks, least number of common partners %zu; flux in units of U: ends %.2e strip %.2e middle %.2e, left at the end %.1e\n",nb,mc,fend,fstrip,fmid,F/U);
  auto J=[&](ll x,ll y)->db{           // x parent, y leaf; everything
    if(x==y||!fr[x]||!fr[y])return 0;db r=x<y?entry(1,x,y):entry(2,y,x);if(llabs(x-y)<=LW)r+=eta/n;ll s=N-6;
    ll z=N-llabs(x-y);if((x<11*U&&y>x)||(y<11*U&&x>y)){if(z>=50*U&&z<81*U)r+=(x<11*U&&y>x?a0[x]:b0[y])/(31*U);return r;}
    if(x==s||y==s){ll o=x==s?y:x;if(o/U==45||o/U==46)r+=(x==s?a0[s]:b0[s])/(2*U);return r;}
    int p=bl[x],q=bl[y];if(p<0||q<0)return r;if(partner(p,q)){r+=a[x]/SL[p]+dev[y]/SP[q];auto f=del[q].find(p);if(f!=del[q].end())r+=f->second;}return r;};
  auto JI=[&](ll x,ll y)->db{if(x>y)swap(x,y);if(x==y)return 0;db r=entry(0,x,y)+entry(1,x,y)+entry(2,x,y)-J(x,y)-J(y,x);if(llabs(x-y)<=LW)r+=2*eta/n;return r;};
  // lower bound of ALL entries on partner blocks, times U; margin on the table .00215
  {int ns=N/U+1;vector<db>m1(ns,1e9),m2(ns,1e9);for(ll z=0;z<N;z++)if(freeplace(z)){db f=z<39*U?2:1;m1[z/U]=min(m1[z/U],f*0+nrm[z]*phi[z]);m2[z/U]=min(m2[z/U],nrm[z]*(1-phi[z]));}
   db best[3][2];for(auto&q:best)q[0]=q[1]=9;
   auto low=[&](int k,int p,int q){const Bl&X=B[p],&Y=B[q];db r=9;ll za=N-(max(X.b,Y.b)-min(X.a,Y.a))+1,zb=min(N-1,N-(X.b<=Y.a?Y.a-X.b+1:X.a-Y.b+1));db e1=9,e2=9;for(ll s=za/U;s<=zb/U;s++){e1=min(e1,m1[s]);e2=min(e2,m2[s]);}
     ll i=min(X.a,Y.a)/U,j=(N+1-max(X.b,Y.b))/U;db tm=9;if(X.b-X.a==U&&Y.b-Y.a==U&&X.end!=Y.end)tm=min(tab(k,0,i,j),tab(k,1,i,j));else tm=0;r=e1*tm+e2*share(k)/50;return r;};
   auto change=[&](int p,int q){auto f=del[q].find(p);db d=f==del[q].end()?0:f->second*U;return array<db,2>{d,(amax[p]/SL[p]+dmax[q]/SP[q])*U};};
   for(int p=0;p<nb;p++)for(int q:PL[p]){auto d=change(p,q);int e=min(B[p].cell,B[q].cell)>=115;db pj=low(B[p].a<B[q].a?1:2,p,q)+d[0]-d[1];best[1][e]=min(best[1][e],pj);
      auto d2=change(q,p);db pi=low(0,p,q)-d[0]-d2[0]-d[1]-d2[1];best[0][e]=min(best[0][e],pi);}
   printf("lower bound for all partner entries x U: ends: leaves %.5f inner %.5f; from cell 115 on, middle included: leaves %.5f inner %.5f   (table margin .0012)\n",best[1][0],best[0][0],best[1][1],best[0][1]);}
  // entry-by-entry test of (L1) and (L2)
  {mt19937_64 rg(7);vector<ll>X={N-6,thin[0][0],thin.back()[0],11*U,11*U+3,15*U-1,16*U,29*U,31*U,N-21*U,N-21*U-5,N-60*U,45*U,N/2,N/2+1,N/2-U,N/2+3*U,N/2-40*U,ll(.49*N),ll(.505*N)};while(X.size()<140){ll x=rg()%(N+1);if(X.size()<60)x=rg()%(100*U);else if(X.size()<90)x=N-rg()%(100*U);else if(X.size()<115)x=N/2-60*U+rg()%(120*U);if(fr[x])X.push_back(x);}
   db e1=0,e2=0,e3=0,mn=9;
   #pragma omp parallel for schedule(dynamic,1) reduction(max:e1,e2,e3) reduction(min:mn)
   for(size_t q=0;q<X.size();q++){ll x=X[q];db p=0,l=0,i=0;ll a1=max(0LL,N-x-130*U),b1=min(N,N-x+130*U);for(ll y=a1;y<=b1;y++)if(y!=x&&fr[y]){db u=J(x,y),v=J(y,x),t=JI(x,y),wd=llabs(x-y)<=LW?eta/n:0;p+=u-wd;l+=v-wd;i+=t;mn=min(mn,min(u,min(v,t))*U);}
     e1=max(e1,fabs(p+w[x]-rho*c[x]-12*S_[x]));e2=max(e2,fabs(l+w[x]-1+c[x]+S_[x]));e3=max(e3,fabs(i-2*c[x]));}
   printf("(L1) at %zu numbers, entry by entry: errors %.1e %.1e %.1e; least entry met (0 allowed off the partners) x U %.2e\n",X.size(),e1,e2,e3,mn);
   vector<ll>Lz={36*U,36*U+2,39*U-1,39*U,40*U,50*U,51*U+6,90*U,120*U-1,120*U,N/3,N/2,ll(.6*N),N-1,N-2,N-U,N-51*U};while(Lz.size()<60){ll z=36*U+rg()%(N-36*U);if(freeplace(z))Lz.push_back(z);}db e4=0,jm=9;
   #pragma omp parallel for schedule(dynamic,1) reduction(max:e4) reduction(min:jm)
   for(size_t q=0;q<Lz.size();q++){ll z=Lz[q],l=N-z;db s=H[z],jl=0;ll a1=max(0LL,z/2-100*U),b1=min(z,z/2+100*U);db ww=l<=LW?eta/n:0;ll cn=0;for(ll x=a1;x<=b1;x++){ll y=x+l;if(!fr[x]||!fr[y])continue;cn++;db u=J(x,y)+J(y,x)-2*ww;jl+=u;s+=u+JI(x,y);}s+=W[z];jm=min(jm,jl);e4=max(e4,fabs(s-1));}
   printf("(L2) at %zu free lengths, entry by entry: error %.1e; least J(l) %.4f\n",Lz.size(),e4,jm);}
}
