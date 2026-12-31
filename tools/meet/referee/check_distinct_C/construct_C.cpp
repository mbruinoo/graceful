// Referee C: the construction of Theorem 1 of distinct_B_31dec.md, written from that page alone.
// Every structural sentence of the page is an assertion (CHK); every estimate is measured as (measured)/(bound with C=1).
//   ./construct_C small 16      every rooted tree to 16 nodes (so every tree with every root)
//   ./construct_C big seed      awkward and random trees to a few thousand nodes
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef vector<int> vi;
mt19937_64 rng(1); double U(){return (rng()>>11)*0x1.0p-53;} int R(int n){return rng()%n;}
ll nchk=0; 
#define CHK(c) do{nchk++; if(!(c)){printf("CHECK FAILED line %d: %s\n",__LINE__,#c);exit(1);}}while(0)
bool VAR=false; // ONESTRIP=1: the lead in distinct_C.md, one strip per hub and block, length B*k_s/k
struct Par{int h,m,K,kstar,g;double rho;};
struct Out{int n,S,H,M,B,lostHub=0,lostAside=0,lostE=0,lostM=0,lost0=0,lostH=0,served=0,distinct=0,resFail=0,sumBound=0;
  double cF1=0,cF3=0,cF4=0,cNum=0,cLen=0,cR=0,cMat=-9,cH=0,cLoad=0;bool ran=false;};
Out run(const vi&par,Par P,bool facts){            // par[v]<v, par[0]=-1
  int n=par.size(); Out o;o.n=n; vector<vi> ch(n); for(int v=1;v<n;v++)ch[par[v]].push_back(v);
  // hubs
  vi hang(n,1),hub(n,0); for(int v=n-1;v>=0;v--){ if(hang[v]>P.h||v==0)hub[v]=1; else hang[par[v]]+=hang[v]; }
  vi top(n,-1),dep(n,0),psz(n,0); vi hubs; vi npieces(n,0);
  for(int v=0;v<n;v++){ if(hub[v]){hubs.push_back(v);continue;} if(hub[par[v]]){top[v]=v;npieces[par[v]]++;} else{top[v]=top[par[v]];dep[v]=dep[par[v]]+1;} psz[top[v]]++; }
  int S=hubs.size(); o.S=S; CHK(S<=n/(P.h+1)+1); for(int v=0;v<n;v++)CHK(psz[v]<=P.h);
  stable_sort(hubs.begin(),hubs.end(),[&](int a,int b){return (npieces[a]>=P.kstar)>(npieces[b]>=P.kstar);});
  vi num(n,-1); int H=0; for(int i=0;i<S;i++){num[hubs[i]]=i; H+=npieces[hubs[i]]>=P.kstar;} o.H=H; int ZH=H,Z=S;
  int m=P.m,K=P.K,w=2*K+1; int g=H?(VAR?1:P.g):1; int M=(n-S)/(m*g)*(m*g),B=M/m; o.M=M;o.B=B; if(M<=0||!VAR&&H>=g&&H) return o; o.ran=true;
  // windows
  auto inE=[&](int a){return a<K||a>m-1-K||abs(m-1-2*a)<=K;};
  int Ec=0; for(int a=0;a<m;a++){ if(inE(a)){Ec++;continue;} int s=0; for(int x=-K;x<=K;x++){int b=m-1-a+x;CHK(b>=0&&b<m&&b!=a); s+=b>a?1:-1;} CHK(abs(s)==w);} CHK(Ec<=2*w+1);
  // pieces aside
  vector<char> aside(n,0); vi tops; for(int v=0;v<n;v++)if(top[v]==v)tops.push_back(v); shuffle(tops.begin(),tops.end(),rng);
  ll kept=n-S; for(int t:tops){ if(kept<=(1-2*P.rho)*M)break; aside[t]=1;kept-=psz[t]; } CHK(kept<=(1-2*P.rho)*M);
  auto off=[&](int v){return aside[top[v]];};
  int J=P.h; vector<ll> nj(J,0); ll k=0; vi ks(n,0); auto high=[&](int s){return num[s]<ZH;};
  for(int v=0;v<n;v++)if(!hub[v]&&!off(v)){ if(dep[v]==0&&high(par[v])){k++;ks[par[v]]++;} else nj[dep[v]]++; }
  // dealing: 0..J-1 rounds, 90 Res, 91 HubD, 95 H, 99 nowhere / removed
  double qH=(double)k/M; int T=Z+M; vi X(T,99),D(T,99),pi(T,-1),sid(B,-1),shub;
  auto cl=[&](double u,bool lens,double sc){ for(int j=0;j<J;j++){double q=nj[j]/(double)M*sc; if(u<q)return j;u-=q;} if(u<P.rho*sc)return 90;u-=P.rho*sc; if(lens&&u<P.rho*sc)return 91; return 99;};
  for(int x=Z;x<T;x++){double u=U(); X[x]=u<qH?95:cl(u-qH,false,1);}
  if(H){ int p=0; // sid[position in block] = strip, shub[strip] = its hub
    auto strip=[&](int len,int hb){ for(int z=0;z<len;z++)sid[p++]=shub.size(); shub.push_back(hb); };
    if(k)for(int i=0;i<H;i++){ if(VAR){int len=(int)((ll)B*ks[hubs[i]]/k); CHK(p+len<=B); strip(len,i);} else for(int c=(int)((B/g)*(double)ks[hubs[i]]/k+1e-12);c--;){CHK(p+g<=B);strip(g,i);} }
    while(!VAR&&p<B)strip(g,R(H));
    for(int d=Z;d<T;d++){int t=sid[(d-Z)%B]; if(t<0)continue; int y=d+shub[t]; if(y<T&&(y-Z)/B==(d-Z)/B&&sid[(y-Z)%B]==t)pi[d]=y;} }
  {vector<char> seen(T,0); for(int d=ZH;d<T;d++)if(pi[d]>=0){CHK(!seen[pi[d]]);seen[pi[d]]=1;}}
  for(int d=max(ZH,1);d<T;d++){ if(!H){D[d]=cl(U(),true,1);continue;} if(pi[d]>=0){if(X[pi[d]]==95){D[d]=95;continue;}} else if(U()<qH)continue; D[d]=cl(U(),true,1/(1-qH)); }
  if(H&&T<=1500) for(int y=ZH;y<T;y++)for(int e=-1;e<=1;e+=2){int c=0; for(int d=ZH;d<T;d++)c+=pi[d]>=0&&pi[d]==y+e*d; CHK(c<=1);} // (star)
  // all blocks at once
  vi blk(n,-1); for(int v=0;v<n;v++)if(!hub[v]&&!off(v)) blk[v]=dep[v]==0?R(m):((m-1-blk[par[v]]-K+R(w))%m+m)%m;
  vector<char> usedN(T,0),usedD(T,0); vector<vector<int>> rest(m); // Res numbers per block
  vector<char> served(n,0); double L=log(n);
  auto finish=[&](vi&c,int cls){ for(int v:c)if(num[v]<0){ int b=blk[v],x=-1; for(int y=Z+b*B;y<Z+b*B+B;y++)if(X[y]==cls&&!usedN[y]){x=y;break;}
      if(x<0)for(int y=Z+b*B;y<Z+b*B+B;y++)if(X[y]==90&&!usedN[y]){x=y;break;}
      if(x<0){o.resFail++; for(int y=Z+b*B;y<Z+b*B+B;y++)if(!usedN[y]){x=y;break;} if(x<0)for(int y=Z;y<T;y++)if(!usedN[y]){x=y;break;}} CHK(x>=0);
      num[v]=x;usedN[x]=1;} };
  // round H
  { vi c; for(int v=0;v<n;v++)if(!hub[v]&&!off(v)&&dep[v]==0&&high(par[v]))c.push_back(v);
    vector<vi> freeS(m*max(H,1)); for(int x=Z;x<T;x++)if(H&&X[x]==95){int t=sid[(x-Z)%B]; if(t<0)continue; int s=shub[t]; if(x-s>=Z&&(x-s-Z)/B==(x-Z)/B&&sid[(x-s-Z)%B]==t){CHK(pi[x-s]==x&&D[x-s]==95);freeS[(x-Z)/B*H+s].push_back(x);}}
    int left=0; for(int v:c){auto&f=freeS[blk[v]*H+num[par[v]]]; if(f.empty()){left++;continue;} int x=f.back();f.pop_back(); int d=x-num[par[v]]; CHK(!usedD[d]&&!usedN[x]); usedD[d]=1;usedN[x]=1;num[v]=x;served[v]=1;}
    o.lostH=left; if(k)o.cH=left/((VAR?(double)m*H*H:(double)k*ZH/g+(double)m*H*g)+sqrt((double)m*H*n*L)+m*H*L); finish(c,95); }
  // rounds 0..J-1
  for(int j=0;j<J;j++){ vi all,c; for(int v=0;v<n;v++)if(!hub[v]&&!off(v)&&dep[v]==j&&!(j==0&&high(par[v])))all.push_back(v); if(all.empty())continue;
    for(int v:all){ if(j&&(inE(blk[par[v]])||(num[par[v]]-Z)/B!=blk[par[v]])){if(!inE(blk[par[v]]))CHK(o.resFail>0);o.lostE++;continue;} // second case: parent displaced because the reserve was short
      c.push_back(v);} 
    double q=nj[j]/(double)M,DD=q*q*B; vi cb(m,0),pb(m,0); map<pair<int,int>,int> kp; int kap=1; for(int v:c){cb[blk[v]]++; if(j)pb[blk[par[v]]]++; kap=max(kap,++kp[{par[v],blk[v]}]);}
    double Gam=1; for(int b=0;b<m;b++){Gam=max(Gam,cb[b]/(q*B)); if(j)Gam=max(Gam,pb[b]*(1+1.0/w)/(q*B));} 
    { double dev=0; for(int b=0;b<m;b++)dev=max(dev,fabs(cb[b]-0.0)>q*B?cb[b]-q*B:0); o.cLoad=max(o.cLoad,dev/(sqrt(P.h*q*B*L)+P.h*L)); }
    // triples
    int C=c.size(); vector<array<int,3>> tr; vi dc(C,0),dx(T,0),dd(T,0),Rd(T,0);
    for(int i=0;i<C;i++){int v=c[i],y=num[par[v]],b=blk[v]; CHK(y>=ZH); int e=j==0?1:(2*blk[par[v]]<m-1?1:-1); 
      for(int x=Z+b*B;x<Z+b*B+B;x++){int d=e*(x-y); CHK(d>0&&d<T); Rd[d]++; if(X[x]==j&&D[d]==j){tr.push_back({i,x,d});dc[i]++;dx[x]++;dd[d]++;}}}
    { map<ll,int> co; if(tr.size()<200000){ for(auto&t:tr){co[(ll)t[0]*3*T+t[1]]++;co[(ll)t[0]*3*T+T+t[2]]++;co[-1-((ll)t[1]*T+t[2])]++;} for(auto&z:co)CHK(z.second<=2*kap);} }
    int Rm=*max_element(Rd.begin(),Rd.end()); o.cR=max(o.cR,(Rm-Gam*q*B)/(sqrt(q*B*L)+L));
    double V=sqrt(q*q*q*B*L)+L, lam2=sqrt(kap/DD+V/(q*q*q*B)); double ex=0,ed=0; for(int x=0;x<T;x++){ex+=max(0.0,dx[x]-Gam*DD);ed+=max(0.0,dd[x]-Gam*DD);}
    o.cNum=max(o.cNum,ex/(lam2*q*M*DD)); o.cLen=max(o.cLen,ed/(lam2*q*M*DD));
    if(facts&&C>1&&q*B>=10){ 
      auto Dq=[&](int d){return (D[d]==j)-q;}; auto Xq=[&](int x){return (X[x]==j)-q;};
      for(int it=0;it<1500;it++){ int y=it%2?num[par[c[R(C)]]]:ZH+R(T-ZH),y2=it%2?num[par[c[R(C)]]]:ZH+R(T-ZH); int b=R(m); auto in=[&](int z){return z>=Z+b*B&&z<Z+b*B+B;};
        if(!in(y)){int cnt=0; for(int x=Z+b*B;x<Z+b*B+B;x++)cnt+=X[x]==j&&D[abs(x-y)]==j; o.cF1=max(o.cF1,fabs(cnt-DD)/(sqrt(DD*L)+L+q*q*ZH+1));}
        if(y!=y2&&!in(y)&&!in(y2)){double s=0; for(int x=Z+b*B;x<Z+b*B+B;x++)if(X[x]==j&&abs(x-y)>=ZH&&abs(x-y2)>=ZH)s+=Dq(abs(x-y))*Dq(abs(x-y2)); o.cF3=max(o.cF3,fabs(s)/V);}
        int e=R(2)*2-1,e2=R(2)*2-1; if(y!=y2||e!=e2){int d0=R(T); double s=0; for(int d=max(d0,max(ZH,1));d<min(T,d0+B);d++)if(D[d]==j){int p=y+e*d,p2=y2+e2*d; if(p>=Z&&p<T&&p2>=Z&&p2<T)s+=Xq(p)*Xq(p2);} o.cF4=max(o.cF4,fabs(s)/V);} } }
    // matching: random greedy, children with few triples left first within a random order
    vector<vector<int>> by(C); for(int i=0;i<(int)tr.size();i++)by[tr[i][0]].push_back(i);
    vi ord(C); iota(ord.begin(),ord.end(),0); shuffle(ord.begin(),ord.end(),rng); stable_sort(ord.begin(),ord.end(),[&](int a,int b){return by[a].size()<by[b].size();});
    int got=0; for(int i:ord){ int best=-1,bv=1<<30; for(int t:by[i]){auto&z=tr[t]; if(usedN[z[1]]||usedD[z[2]])continue; int val=dx[z[1]]+dd[z[2]]; if(val<bv){bv=val;best=t;}} if(best<0)continue; auto&z=tr[best]; usedN[z[1]]=usedD[z[2]]=1;num[c[i]]=z[1];served[c[i]]=1;got++; }
    (j?o.lostM:o.lost0)+=C-got;
    double De=0; for(int i:dc)De=max(De,(double)i); for(int x=0;x<T;x++)De=max(De,(double)max(dx[x],dd[x])); if(C>=30&&De>=1){double pr=0; for(int i:dc)pr+=1-i/De; double eta=cbrt(2*kap/De)*L; o.cMat=max(o.cMat,(C-got-pr)/(eta*C));}
    finish(all,j);
  }
  // the pieces put aside
  vector<char> un(n,0); for(int v=0;v<n;v++)if(num[v]>=0){CHK(num[v]<n&&!un[num[v]]);un[num[v]]=1;} int p=0; for(int v=0;v<n;v++)if(num[v]<0){while(un[p])p++;num[v]=p;un[p]=1;}
  if(!o.resFail)for(int v=0;v<n;v++)if(blk[v]>=0)CHK((num[v]-Z)/B==blk[v]);
  vector<char> dl(n,0),sl(n,0); int nd=0; for(int v=1;v<n;v++){int d=abs(num[v]-num[par[v]]);CHK(d>0);if(!dl[d]){dl[d]=1;nd++;} if(served[v]){CHK(!sl[d]);sl[d]=1;o.served++;} if(hub[v])o.lostHub++; else if(off(v))o.lostAside++;}
  o.distinct=nd; CHK(nd>=o.served); CHK(o.served==n-1-o.lostHub-o.lostAside-o.lostE-o.lostM-o.lost0-o.lostH); return o; }
// ---- trees
vi star(int n){vi p(n,0);p[0]=-1;return p;} vi path(int n){vi p(n);for(int i=0;i<n;i++)p[i]=i-1;return p;}
vi stars(int a,int b){vi p{-1};for(int i=0;i<a;i++){int c=p.size();p.push_back(0);for(int j=1;j<b;j++)p.push_back(c);}return p;}
vi brooms(int n){vi p{-1};int q=n/4;for(int i=1;i<q;i++)p.push_back(i-1);int a=q-1;for(int i=0;i<q;i++)p.push_back(a);int s=p.size();p.push_back(0);for(int i=1;i<q;i++)p.push_back(p.size()-1);a=p.size()-1;while((int)p.size()<n)p.push_back(a);(void)s;return p;}
vi spider(int n,int l){vi p{-1};while((int)p.size()+l<=n){p.push_back(0);for(int i=1;i<l;i++)p.push_back(p.size()-1);}return p;}
vi stars2(int n,int l){vi p{-1};while((int)p.size()+l<=n){int c=p.size();p.push_back(0);for(int i=1;i<l;i++)p.push_back(c);}return p;}
vi hubsT(int n,int t){vi p{-1};for(int i=1;i<t;i++)p.push_back(R(i));while((int)p.size()<n)p.push_back(R(t));return p;}
vi rec(int n){vi p{-1};for(int i=1;i<n;i++)p.push_back(R(i));return p;}
vi bin(int n){vi p{-1};for(int i=1;i<n;i++)p.push_back((i-1)/2);return p;}
vi cat(int n){vi p{-1};for(int i=1;i<n;i++)p.push_back(U()<.4?p.size()-1:max(0,(int)p.size()-1-R(5)));return p;}
vi pref(int n){vi p{-1},e{0};for(int i=1;i<n;i++){int a=e[R(e.size())];p.push_back(a);e.push_back(a);e.push_back(i);}return p;}
int main(int c,char**v){ VAR=getenv("ONESTRIP")!=0; string mode=v[1];
  if(mode=="small"){ int N=atoi(v[2]); for(int n=3;n<=N;n++){ vi L(n);iota(L.begin(),L.end(),1); ll cnt=0,ran=0,fail=0; double worst=1,mean=0;
      while(true){ vi p(n,-1),last(n+2,-1); for(int i=0;i<n;i++){ if(i)p[i]=last[L[i]-1]; last[L[i]]=i; } cnt++;
        static const Par ps[4]={{2,5,1,99,1,0.05},{3,3,0,3,2,0.0},{1,3,0,4,3,0.0},{5,3,0,99,1,0.1}}; bool any=false;
        for(auto&P:ps){Out o=run(p,P,false); if(o.ran){any=true;fail+=o.resFail>0;double s=(double)o.distinct/(n-1);worst=min(worst,s);mean+=s/4;}} ran+=any;
        int q=n-1;while(q>0&&L[q]==2)q--; if(q==0)break; int r=q-1;while(L[r]!=L[q]-1)r--; for(int i=q;i<n;i++)L[i]=L[i-(q-r)]; }
      printf("n=%2d rooted trees %7lld ran %7lld reserve short in %7lld runs  least share of different lengths %.3f\n",n,cnt,ran,fail,worst); fflush(stdout);} printf("assertions passed: %lld\n",nchk); return 0; }
  rng.seed(atoi(v[2])); int nmax=c>3?atoi(v[3]):4000;
  printf("%-13s %5s %2s %2s %1s %5s %4s %4s | lost: hub aside    E    M   M0    H | served  diff  resfail | F1   F3   F4   num  len  R    mat   H    load\n","tree","n","h","m","K","g","S","H");
  for(int n:{300,1000,4000,12000})if(n<=nmax)for(int t=0;t<13;t++){ vi p; string nm; int s=sqrt(n);
    switch(t){case 0:p=star(n);nm="star";break;case 1:p=stars(s,s);nm="rootn stars";break;case 2:p=path(n);nm="path";break;case 3:p=brooms(n);nm="two brooms";break;case 4:p=spider(n,3);nm="legs of 3";break;case 5:p=stars2(n,8);nm="stars of 8";break;case 6:p=hubsT(n,5);nm="5 hubs";break;case 7:p=hubsT(n,3*pow(n,.3));nm="n^.3 hubs";break;case 8:p=rec(n);nm="random rec";break;case 9:p=bin(n);nm="binary";break;case 10:p=cat(n);nm="caterp-like";break;case 11:p=pref(n);nm="pref attach";break;default:p=hubsT(n,n/20);nm="n/20 hubs";}
    int N=p.size(); for(Par P:{Par{3,9,1,0,0,.1},Par{8,15,1,0,0,.1}}){ P.kstar=max(6.0,pow(N,.7)); int H=0;{vi dg(N,0);for(int i=1;i<N;i++)dg[p[i]]++;for(int d:dg)H+=d>=P.kstar;} P.g=max(H+1.0,H*pow(N,.1)); if(H)P.g=max(P.g,8);
      Out o=run(p,P,true); if(!o.ran){printf("%-13s %5d does not run\n",nm.c_str(),N);continue;}
      printf("%-13s %5d %2d %2d %1d %5d %4d %4d | %9d %5d %4d %4d %4d %4d | %5d %5d %5d | %.2f %.2f %.2f %.2f %.2f %.2f %5.2f %.2f %.2f\n",nm.c_str(),N,P.h,P.m,P.K,P.g,o.S,o.H,o.lostHub,o.lostAside,o.lostE,o.lostM,o.lost0,o.lostH,o.served,o.distinct,o.resFail,o.cF1,o.cF3,o.cF4,o.cNum,o.cLen,o.cR,o.cMat,o.cH,o.cLoad); fflush(stdout);} }
  printf("assertions passed: %lld\n",nchk); }
