// Second reader's own check of paper/cordial/section4_gadget.md: the section carried out on whole trees,
// final node and value counts recounted from the definition.
// usage: gadget4 family sums|diff scale seed control d1 [d2 ...]     scale=1 is the theorem's own size
// families: path, spider, subbin, subrand, comb, giant
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
static int k; static vector<int> D_, ADD, NEG;
static inline int add(int a,int b){return ADD[a*k+b];}
static inline int sub(int a,int b){return ADD[a*k+NEG[b]];}
static mt19937_64 rng;
static int rnd(int n){return (int)(rng()%(uint64_t)n);}
#define FAIL(...) do{printf("FAIL: ");printf(__VA_ARGS__);printf("\n");exit(1);}while(0)

// Hall: y a permutation of A with y - z a permutation (z sums to 0); chain of the draft's appendix
static vector<int> hall(const vector<int>& z){
  vector<int> y(k),w(k),cur(k,0); for(int i=0;i<k;i++){y[i]=i;w[i]=i;}
  int r=k-1;
  for(int p=0;p<k-1;p++){
    int c=z[p]; if(cur[p]==c) continue;
    int target_r=sub(add(cur[p],cur[r]),c);
    vector<int> holdW(k,-1); vector<char> used(k,0);
    for(int i=0;i<k;i++) if(i!=p&&i!=r){holdW[w[i]]=i;used[y[i]]=1;}
    int u0=-1,u1=-1; for(int a=0;a<k;a++) if(!used[a]){ if(u0<0)u0=a; else u1=a; }
    vector<char> usedw(k,0); for(int i=0;i<k;i++) if(i!=p&&i!=r) usedw[w[i]]=1;
    int v=-1,v2=-1; for(int a=0;a<k;a++) if(!usedw[a]){ if(v<0)v=a; else v2=a; }
    int idx=p,t=c,u=u0,nextu=u1,steps=0;
    while(true){
      int b=sub(u,t);
      if(b==v||b==v2){ y[idx]=u; w[idx]=b; int other=(b==v)?v2:v; y[r]=nextu; w[r]=other;
        if(sub(nextu,other)!=target_r) FAIL("hall end"); break; }
      int j=holdW[b]; if(j<0) FAIL("hall holder");
      int u2=y[j]; y[idx]=u; w[idx]=b; holdW[b]=idx;
      int nt=cur[j]; idx=j; t=nt; u=nextu; nextu=u2;
      if(++steps>2*k) FAIL("hall loop");
    }
    cur[p]=c; cur[r]=target_r;
  }
  vector<char> a(k,0),b(k,0);
  for(int i=0;i<k;i++){ if(sub(y[i],w[i])!=z[i]||a[y[i]]||b[w[i]]) FAIL("hall wrong"); a[y[i]]=1;b[w[i]]=1; }
  return y;
}
// cut ids (with patterns pat) of total size sk and sum 0 into blocks of k with sum 0
static vector<vector<int>> egz(const vector<int>& ids,const vector<int>& pat){
  vector<vector<int>> by(k),out; for(size_t i=0;i<ids.size();i++) by[pat[i]].push_back(ids[i]);
  for(int z=0;z<k;z++) while((int)by[z].size()>=k){ out.emplace_back(by[z].end()-k,by[z].end()); by[z].resize(by[z].size()-k); }
  vector<pair<int,int>> rest; for(int z=0;z<k;z++) for(int id:by[z]) rest.push_back({id,z});
  if(rest.size()%k) FAIL("egz size");
  while((int)rest.size()>k){
    int M=min((int)rest.size(),2*k-1);
    // dp[i][c][s]: among first i, choose c with sum s
    vector<char> dp((M+1)*(k+1)*k,0); auto at=[&](int i,int c,int s)->char&{return dp[(i*(k+1)+c)*k+s];};
    at(0,0,0)=1;
    for(int i=0;i<M;i++) for(int c=0;c<=k;c++) for(int s=0;s<k;s++) if(at(i,c,s)){ at(i+1,c,s)=1; if(c<k) at(i+1,c+1,add(s,rest[i].second))=1; }
    if(!at(M,k,0)) FAIL("egz none");
    int c=k,s=0; vector<int> take;
    for(int i=M;i>0;i--){ if(at(i-1,c,s)) continue; take.push_back(i-1); s=sub(s,rest[i-1].second); c--; }
    vector<int> blk; for(int i:take){ blk.push_back(rest[i].first); } for(int i:take) rest.erase(rest.begin()+i); // take is decreasing
    out.push_back(blk);
  }
  if(rest.size()){ int s=0; vector<int> blk; for(auto&pr:rest){s=add(s,pr.second);blk.push_back(pr.first);} if(s) FAIL("egz last sum"); out.push_back(blk); }
  return out;
}

int main(int argc,char**argv){
  if(argc<7) return 2;
  string fam=argv[1]; bool sums=string(argv[2])=="sums"; double scale=atof(argv[3]); rng.seed(atoll(argv[4])); string ctl=argv[5];
  k=1; for(int a=6;a<argc;a++){D_.push_back(atoi(argv[a])); k*=D_.back();}
  ADD.assign(k*k,0); NEG.assign(k,0);
  for(int a=0;a<k;a++) for(int b=0;b<k;b++){ int x=a,y=b,m=1,r=0; for(int d:D_){ r+=((x%d+y%d)%d)*m; x/=d;y/=d;m*=d;} ADD[a*k+b]=r; if(r==0) NEG[a]=b; }
  double L=log(32.0*pow(k,4)); ll W=(ll)ceil(4e5*L*scale); ll i_=W*k+rnd(1000);
  // core tree R
  int I=(int)i_; vector<int> par; par.reserve(I+100);
  par.push_back(-1);
  auto chain=[&](int from,int len){ int p=from; for(int t=0;t<len;t++){par.push_back(p); p=par.size()-1;} return p; };
  if(fam=="path"||fam=="giant") chain(0,I-1);
  else if(fam=="spider"){ int legs=I/45; for(int l=0;l<legs;l++) chain(0,(I-1)/legs); chain(0,I-par.size()); }
  else if(fam=="subbin"){ vector<int> q{0}; size_t h=0; while((int)par.size()<I){ int v=q[h++]; for(int c=0;c<2&&(int)par.size()<I;c++) q.push_back(chain(v,min(45,I-(int)par.size()))); } }
  else if(fam=="subrand"){ vector<int> q{0}; while((int)par.size()<I){ int v=q[rnd(q.size())]; q.push_back(chain(v,min(30+rnd(60),I-(int)par.size()))); } }
  else if(fam=="comb"){ int sp=chain(0,I*9/10); (void)sp; while((int)par.size()<I){ chain(rnd(I*9/10), min(40,I-(int)par.size())); } }
  else FAIL("family");
  I=par.size();
  vector<int> deg(I,0); for(int v=1;v<I;v++){deg[v]++;deg[par[v]]++;}
  vector<int> st(I+1,0); for(int v=0;v<I;v++) st[v+1]=st[v]+deg[v];
  vector<int> nb(st[I]),pos(st.begin(),st.end()-1); for(int v=1;v<I;v++){nb[pos[v]++]=par[v];nb[pos[par[v]]++]=v;}
  vector<char> col(I,0); for(int v=1;v<I;v++) col[v]=col[par[v]]^1;
  // bearers
  vector<int> nleaf(I,0); ll b=0;
  for(int v=0;v<I;v++) if(deg[v]<=1){nleaf[v]=1;b++;}
  if(fam=="comb"||fam=="subrand"){ ll want=I/20; while(b<want){int v=rnd(I); if(!nleaf[v]){nleaf[v]=1;b++;}} }
  for(int v=0;v<I;v++) if(nleaf[v]) nleaf[v]=1+rnd(2*k+3);
  if(fam=="giant") nleaf[0]+=I/2+rnd(k);
  if(b*20>I) FAIL("too many bearers %lld of %d",b,I);
  ll nbX=0,degX=0; vector<int> dist(I,99); vector<int> fr;
  for(int v=0;v<I;v++) if(nleaf[v]||deg[v]>=3){dist[v]=0;fr.push_back(v);nbX++;degX+=deg[v];}
  for(int d=1;d<=2;d++){ vector<int> nx; for(int v:fr) for(int e=st[v];e<st[v+1];e++){int u=nb[e]; if(dist[u]>d){dist[u]=d;nx.push_back(u);}} fr=nx; }
  ll notdeep=0; for(int v=0;v<I;v++) if(dist[v]<=2) notdeep++;
  if(nbX>2*b||degX>5*b||notdeep>12*b) FAIL("counting bounds");
  // leaves
  vector<int> lpar; for(int v=0;v<I;v++) for(int t=0;t<nleaf[v];t++) lpar.push_back(v);
  int nl=lpar.size(); int w0=rnd(nl); int top=col[lpar[w0]]^1;
  ll n=(ll)I+nl, m=n-1;
  // centres
  ll nbot=0; for(int v=0;v<I;v++) if(col[v]!=top&&dist[v]>2) nbot++;
  if(nbot<(I-14*b)/2 || 20*nbot<3LL*I) FAIL("bottom deep %lld",nbot);
  ll ns=(I+39)/40, ng=(I+249)/250;
  vector<char> blocked(I,0); vector<int> cen; int maxex=0;
  for(int v=0;v<I;v++) if(col[v]!=top&&dist[v]>2&&!blocked[v]){ cen.push_back(v);
    vector<pair<int,int>> q{{v,-1}}; size_t h=0; vector<int> dd{0}; int ex=0;
    while(h<q.size()){ int x=q[h].first,p=q[h].second,d=dd[h]; h++; if(col[x]!=top&&dist[x]>2) ex++; blocked[x]=1; if(d<4&&dist[x]>0) for(int e=st[x];e<st[x+1];e++) if(nb[e]!=p){q.push_back({nb[e],x});dd.push_back(d+1);} }
    maxex=max(maxex,ex); }
  if(maxex>5) FAIL("excludes %d",maxex);
  if((ll)cen.size()<ns+ng) FAIL("centres %zu < %lld",cen.size(),ns+ng);
  shuffle(cen.begin(),cen.end(),rng);
  vector<int> uf(I); iota(uf.begin(),uf.end(),0);
  function<int(int)> F=[&](int x){ while(uf[x]!=x){uf[x]=uf[uf[x]];x=uf[x];} return x; };
  vector<char> isI(I,0); vector<int> single(ns), g1(ng),g2(ng),gm(ng);
  auto other=[&](int u,int x){ return nb[st[u]]==x?nb[st[u]+1]:nb[st[u]]; };
  auto freeit=[&](int u){ if(deg[u]!=2||nleaf[u]||isI[u]||col[u]!=top) FAIL("bad free node"); isI[u]=1; uf[F(nb[st[u]])]=F(nb[st[u]+1]); };
  for(ll j=0;j<ns;j++){ int c=cen[j]; int u=nb[st[c]+rnd(2)]; single[j]=u; freeit(u); }
  for(ll j=0;j<ng;j++){ int c=cen[ns+j]; gm[j]=c; g1[j]=nb[st[c]]; g2[j]=nb[st[c]+1]; freeit(g1[j]); freeit(g2[j]); }
  for(int u=0;u<I;u++) if(isI[u]) for(int e=st[u];e<st[u+1];e++) if(isI[nb[e]]) FAIL("not independent");
  // H tree check
  { ll hn=0,he=0; for(int v=0;v<I;v++) if(!isI[v]&&F(v)==v) hn++; for(int v=1;v<I;v++) if(!isI[v]&&!isI[par[v]]){ he++; if(F(v)==F(par[v])) FAIL("loop in H"); } if(he!=hn-1) FAIL("H not a tree"); }
  ll q=ns+2*ng; if(40*q<I) FAIL("q");
  // set aside leaves
  vector<int> tl,bl; for(int l=0;l<nl;l++) if(l!=w0) ((col[lpar[l]]^1)==top?tl:bl).push_back(l);
  int ne=(tl.size()+1)%k; if(!ne) ne=k; int ne2=bl.size()%k;
  vector<char> setA(nl,0); setA[w0]=1; for(int t=0;t<ne-1;t++){setA[tl.back()]=1;tl.pop_back();} for(int t=0;t<ne2;t++){setA[bl.back()]=1;bl.pop_back();}
  ll beta=(tl.size()+bl.size())/k;
  vector<ll> Ns(k,n/k),Ms; for(int a=0;a<n%k;a++) Ns[a]++; Ms=Ns; Ms[0]--;
  auto ltop=[&](int l){return (col[lpar[l]]^1)==top;};
  auto pat=[&](int x){ return sums?NEG[x]:x; };
  auto val=[&](int ytop,int xbot){ return sums?add(ytop,xbot):sub(ytop,xbot); };
  vector<int> x(I,0),lx(nl,0); vector<ll> A,B; vector<int> pn(I,0); double Delta=sqrt(7.0*((double)I/k)*L)*1.0; int tries=0;
  while(true){
    if(++tries>3000*k) FAIL("no numbering");
    for(int v=0;v<I;v++) if(!isI[v]&&F(v)==v) x[v]=rnd(k);
    for(int v=0;v<I;v++) if(!isI[v]) x[v]=x[F(v)];
    for(int l=0;l<nl;l++) if(setA[l]) lx[l]=rnd(k);
    // free leaf conditions
    int s1=0,s2=0; for(int l:tl) s1=add(s1,pat(x[lpar[l]])); for(int l:bl) s2=add(s2,pat(x[lpar[l]]));
    if(ctl!="noleafcond" && (s1||s2)) continue;
    if(ctl=="noleafcond" && !(s1||s2)) continue;
    A=Ns;B=Ms; for(int a=0;a<k;a++){A[a]-=beta;B[a]-=beta;}
    for(int v=0;v<I;v++) if(!isI[v]) A[x[v]]--;
    for(int v=1;v<I;v++) if(!isI[v]&&!isI[par[v]]){ int t=col[v]==top?v:par[v], o=t==v?par[v]:v; B[val(x[t],x[o])]--; }
    for(int l=0;l<nl;l++) if(setA[l]){ A[lx[l]]--; int p=lpar[l]; B[ltop(l)?val(lx[l],x[p]):val(x[p],lx[l])]--; }
    for(int u=0;u<I;u++) if(isI[u]) pn[u]=pat(x[F(nb[st[u]])]);
    // the number on w0 is solved for (its coefficient in (Phi) is 1): exactly one of the k values must work
    if(ctl!="nophi"){
      int p=lpar[w0],z0=0; for(int u=0;u<I;u++) if(isI[u]) z0=add(z0,pn[u]);
      int sA=0,sB=0; for(int a=0;a<k;a++){ for(ll t=0;t<((A[a]%k)+k)%k;t++) sA=add(sA,a); for(ll t=0;t<((B[a]%k)+k)%k;t++) sB=add(sB,a); }
      int old=lx[w0],ov=val(old,x[p]),hits=0,pick=0;
      for(int y=0;y<k;y++){ int nv=val(y,x[p]); int a1=sub(add(sA,old),y), b1=sub(add(sB,ov),nv); int h=sub(a1,z0); if(b1==add(h,h)){hits++;pick=y;} }
      if(hits!=1 && ctl!="noleafcond") FAIL("w0 solves Phi %d times",hits);
      if(hits){ A[old]++;A[pick]--;B[ov]++;B[val(pick,x[p])]--; lx[w0]=pick; }
    }
    int lhs=0,sy=0,sz=0; for(int a=0;a<k;a++){ for(ll t=0;t<((B[a]%k)+k)%k*1;t++) lhs=add(lhs,a); for(ll t=0;t<((A[a]%k)+k)%k;t++) sy=add(sy,a); }
    for(int u=0;u<I;u++) if(isI[u]) sz=add(sz,pn[u]);
    int rhs=add(sub(sy,sz),sub(sy,sz));
    if(ctl=="nophi"){ if(lhs==rhs) continue; } else if(lhs!=rhs) continue;
    bool ok=true;
    vector<ll> c1(k,0),c2(k,0); for(int u:single) c1[pn[u]]++; for(int u:g1) c2[pn[u]]++;
    for(int a=0;a<k;a++){ if(c1[a]*50.0<(double)I/k || c2[a]<12) ok=false; if(fabs(A[a]-(double)q/k)>Delta+1 || fabs(B[a]-2.0*q/k)>Delta+1) ok=false; }
    if(ok) break;
  }
  vector<ll> A0=A,B0=B;
  // gadgets
  vector<vector<int>> gl(k); for(ll j=0;j<ng;j++) gl[pn[g1[j]]].push_back(j);
  vector<int> ynum(I,-1); vector<char> usedg(ng,0); vector<int> mlabel(ng,-1);
  int sz=0; for(int u=0;u<I;u++) if(isI[u]) sz=add(sz,pn[u]);
  auto scal=[&](ll c,int a){ int r=0; c%=k; if(c<0)c+=k; for(ll t=0;t<c;t++) r=add(r,a); return r; };
  auto sig=[&](const vector<ll>&C){ int r=0; for(int a=0;a<k;a++) r=add(r,scal(C[a],a)); return r; };
  auto theta=[&](){ int d=sub(sig(A),sz); return sub(sig(B),add(d,d)); };
  auto use=[&](int z,int h,int l,int l2){
    if(gl[z].empty()) FAIL("out of gadgets");
    int j=gl[z].back(); gl[z].pop_back(); usedg[j]=1;
    int oldm=x[gm[j]], newm= sums?NEG[add(z,h)]:add(z,h);
    mlabel[j]=newm; A[oldm]++; A[newm]--;
    ynum[g1[j]]=add(z,l); ynum[g2[j]]=add(z,l2); A[add(z,l)]--; A[add(z,l2)]--;
    B[l]--; B[sub(l,h)]--; B[l2]--; B[sub(l2,h)]--;
    sz=sub(sz,add(z,z));
  };
  vector<int> O; for(int a=0;a<k;a++) if(B[a]&1) O.push_back(a);
  if(ctl!="nophi" && ctl!="noleafcond" && theta()) FAIL("theta start");
  if(O.size()%2) FAIL("O odd");
  shuffle(O.begin(),O.end(),rng);
  vector<char> inD(k,0),inO(k,0); for(size_t t=0;t<O.size();t++){inO[O[t]]=1; if(t<O.size()/2) inD[O[t]]=1;}
  vector<int> f; for(int a=0;a<k;a++){ if(!inO[a]) f.push_back(a); else if(inD[a]){f.push_back(a);f.push_back(a);} }
  if((int)f.size()!=k) FAIL("f size");
  shuffle(f.begin(),f.end(),rng);
  int s0=0; for(int i=0;i<k;i++) s0=add(s0,sub(f[i],i));
  vector<int> es; for(int a=0;a<k;a++) if(add(a,a)==s0) es.push_back(a);
  if(es.empty()){ if(ctl=="nophi"){printf("FAIL: s0 not in 2A (control)\n");return 1;} FAIL("s0 not in 2A"); }
  int e=es[rnd(es.size())];
  vector<int> d(k); for(int i=0;i<k;i++) d[i]=sub(f[i],i); d[0]=sub(d[0],s0);
  vector<int> p;
  if(ctl=="nohall"){ p.resize(k); iota(p.begin(),p.end(),0); shuffle(p.begin(),p.end(),rng); } else p=hall(d);
  vector<array<int,9>> dummy;
  vector<vector<int>> role(4,vector<int>(k,0));
  for(int i=0;i<k;i++){
    int h=NEG[d[i]],l=sub(p[i],d[i]),l2=i;
    vector<int> cand; for(int z=0;z<k;z++) if(role[0][add(z,l)]<9&&role[1][add(z,l2)]<9&&role[2][z]<9&&role[3][add(z,h)]<9) cand.push_back(z);
    if(cand.empty()) FAIL("no pattern");
    int z=cand[rnd(cand.size())]; if(ctl=="skew") z=cand[0];
    role[0][add(z,l)]++;role[1][add(z,l2)]++;role[2][z]++;role[3][add(z,h)]++;
    use(z,h,l,l2);
  }
  int f1=f[0];
  if(ctl!="noparity"){
    use(rnd(k),e,f1,sub(f1,e));
    int anyl=rnd(k);
    if(ctl!="nominus") use(rnd(k),NEG[e],anyl,anyl);
  }
  bool clean=(ctl=="none"||ctl=="skew");
  int odd=0; for(int a=0;a<k;a++) if(B[a]&1) odd++;
  if(clean && odd) FAIL("B odd");
  if(clean && theta()) FAIL("theta after parity");
  int tau=0;
  { int sh=0; for(int a=0;a<k;a++) sh=add(sh,scal(B[a]/2,a)); tau=sub(sub(sig(A),sz),sh); }
  if(clean && add(tau,tau)) FAIL("2tau");
  if(ctl!="nolast") use(rnd(k),tau,0,NEG[tau]);
  { int sh=0; for(int a=0;a<k;a++) sh=add(sh,scal(B[a]/2,a)); int t2=sub(sub(sig(A),sz),sh); if(clean && t2) FAIL("tau left"); }
  ll mvA=0,mvB=0; for(int a=0;a<k;a++){mvA=max(mvA,llabs(A[a]-A0[a]));mvB=max(mvB,llabs(B[a]-B0[a]));}
  if(clean && (mvA>60||mvB>20)) FAIL("moves %lld %lld",mvA,mvB);
  // finish
  ll rest=q; for(ll j=0;j<ng;j++) if(usedg[j]) rest-=2;
  vector<ll> Bh(k); ll sA=0,sB=0; for(int a=0;a<k;a++){Bh[a]=B[a]/2; sA+=A[a]; sB+=Bh[a];}
  if(sA!=rest||sB!=rest) FAIL("totals %lld %lld %lld",sA,sB,rest);
  ll s=LLONG_MAX; for(int a=0;a<k;a++) s=min(s,min(A[a],Bh[a]));
  if(s<=0) FAIL("s");
  vector<int> ys,vs; ll my=0,mv=0; for(int a=0;a<k;a++){ my=max(my,A[a]-s); mv=max(mv,Bh[a]-s); for(ll t=0;t<A[a]-s;t++) ys.push_back(a); for(ll t=0;t<Bh[a]-s;t++) vs.push_back(a); }
  if(clean && (my>2*Delta+122||mv>1.5*Delta+72)) FAIL("excess bounds");
  if(ys.size()!=vs.size()) FAIL("pairs");
  shuffle(ys.begin(),ys.end(),rng);
  // swap lemma
  ll K=my+mv+2; int D=ys.size(); vector<ll> cnt(k,0); for(int i=0;i<D;i++) cnt[sub(ys[i],vs[i])]++;
  if(K>(ll)((double)I/k/50)) FAIL("K %lld > w/50",K);
  for(int z0=0;z0<k;z0++) while(cnt[z0]>K){ int i=rnd(D); if(sub(ys[i],vs[i])!=z0) continue; int tr=0; while(true){ int j=rnd(D); int a=sub(ys[j],vs[i]),c=sub(ys[i],vs[j]); if(cnt[a]<=K-2&&cnt[c]<=K-2){ cnt[z0]--; cnt[sub(ys[j],vs[j])]--; cnt[a]++;cnt[c]++; swap(ys[i],ys[j]); break;} if(++tr>100*D+1000) FAIL("swap stuck"); } }
  vector<vector<int>> sl(k); for(int u:single) sl[pn[u]].push_back(u);
  for(int i=0;i<D;i++){ int z=sub(ys[i],vs[i]); if(sl[z].empty()) FAIL("no single"); ynum[sl[z].back()]=ys[i]; sl[z].pop_back(); }
  vector<int> ids,pats; for(int u=0;u<I;u++) if(isI[u]&&ynum[u]<0){ids.push_back(u);pats.push_back(pn[u]);}
  if((ll)ids.size()!=k*s) FAIL("left %zu %lld",ids.size(),k*s);
  { int t=0; for(int z:pats) t=add(t,z); if(t){ printf("FAIL: left patterns sum not 0\n"); return 1; } }
  for(auto&blk:egz(ids,pats)){ vector<int> z; for(int u:blk) z.push_back(pn[u]); auto y=hall(z); for(int t=0;t<k;t++) ynum[blk[t]]=y[t]; }
  // free leaves
  for(int c=0;c<2;c++){ auto&ls=c?bl:tl; if(ls.empty()) continue; vector<int> z; for(int l:ls) z.push_back(pat(x[lpar[l]]));
    int t=0; for(int a:z) t=add(t,a); if(t){ printf("FAIL: free leaves sum not 0\n"); return 1; }
    for(auto&blk:egz(ls,z)){ vector<int> zz; for(int l:blk) zz.push_back(pat(x[lpar[l]])); auto y=hall(zz);
      for(int t=0;t<k;t++){ int l=blk[t]; int zl=zz[t];
        // top leaf: value y - z ; bottom leaf (differences): value z - y
        lx[l]=y[t]; (void)zl; } } }
  // recount from the definition
  vector<int> lab=x; for(ll j=0;j<ng;j++) if(usedg[j]) lab[gm[j]]=mlabel[j];
  for(int u=0;u<I;u++) if(isI[u]) lab[u]=ynum[u];
  vector<ll> cn(k,0),ce(k,0);
  for(int v=0;v<I;v++) cn[lab[v]]++; for(int l=0;l<nl;l++) cn[lx[l]]++;
  auto edge=[&](int a,int ca,int bb){ ce[ sums?add(a,bb): (ca==top?sub(a,bb):sub(bb,a)) ]++; };
  for(int v=1;v<I;v++) edge(lab[v],col[v],lab[par[v]]);
  for(int l=0;l<nl;l++) edge(lx[l],col[lpar[l]]^1,lab[lpar[l]]);
  int badn=0,bade=0; for(int a=0;a<k;a++){ if(cn[a]!=Ns[a]) badn++; if(ce[a]!=Ms[a]) bade++; }
  if(badn||bade) { printf("FAIL: counts wrong nodes %d values %d\n",badn,bade); return 1; }
  printf("OK i=%d b=%lld n=%lld tries=%d oddO=%zu s0=%d tau=%d moveA=%lld moveB=%lld s=%lld K=%lld\n",I,b,n,tries,O.size(),s0,tau,mvA,mvB,s,K);
}
