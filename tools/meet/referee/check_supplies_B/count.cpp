// Reader B, Lemma 1: the whole selection of the proof on random trees, then a separate test of its output from the definitions.
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef vector<int> vi;
mt19937_64 rng; ll R(ll k){return rng()%k;} double U(){return (rng()>>11)*0x1p-53;}
int n; vector<vi> A; vector<int> par;
int add(int p){par.push_back(p);return par.size()-1;}
void part(int kind,int to){                       // grow the tree by one of five shapes up to `to` nodes
  int base=par.size(); if(!base) base=add(-1),base=0;
  auto any=[&]{return (int)R(par.size());};
  if(kind==0){ll r[]={1,2,5,50,n};ll w=r[R(5)];while((int)par.size()<to){ll k=par.size();add(k-1-R(min(w,k)));}}
  if(kind==1){int c=any();while((int)par.size()<to){int d=1<<(2+R(12));c=add(U()<.7?c:any());for(int i=0;i<d&&(int)par.size()<to;i++)add(c);}}   // hubs at all scales
  if(kind==2){int c=any();int D=n/(3+R(20)),P=20+R(3000);while((int)par.size()<to){c=add(c);int h=c;for(int i=0;i<D&&(int)par.size()<to;i++)add(h);
      for(int q=0;q<D&&(int)par.size()<to;q+=P)for(int i=0;i<P&&(int)par.size()<to;i++)c=add(c);}}                                                // big stars, long bare paths
  if(kind==3){int D=n/(3+R(300));int k=1+R(4);int c=any();while((int)par.size()<to){c=add(c);for(int i=0;i<D&&(int)par.size()<to;i++){int p=add(c);for(int j=0;j<k&&(int)par.size()<to;j++)add(p);}}} // hubs with small branches
  if(kind==4){int D=2+R(3000);int c=any();while((int)par.size()<to){int h=add(c);for(int i=0;i<D&&(int)par.size()<to;i++)add(h);c=h;for(int i=0;i<D&&(int)par.size()<to;i++)c=add(c);}} // equal hubs, bare paths between
}
#define CK(c) do{if(!(c)){printf("FAIL line %d: %s\n",__LINE__,#c);exit(1);}}while(0)
int main(int ac,char**av){
  int T=atoi(av[1]); rng.seed(atoi(av[2])); int few=0,coinbad=0; map<string,int> seen; double rw=1e9,rc=1e9,rl=1e9,rf=1e9,rg=1e9,spoilmax=0;
  for(int it=0;it<T;it++){
    n=200000+R(500000); par.clear(); int k=1+R(3); for(int i=1;i<=k;i++)part(R(5),i==k?n:(ll)n*i/k); 
    A.assign(n,{}); for(int v=1;v<n;v++)A[v].push_back(par[v]),A[par[v]].push_back(v);
    int lv=0; for(auto&a:A)lv+=a.size()==1; double eta=min({lv/(double)n,1-lv/(double)n,.4999}); if(eta<.02){it--;continue;}
    double budget=eta*n/200; ll Ds[]={300,3000,30000,n}; ll Dst=Ds[R(4)];
    vector<char> S(n),Z(n); vi todo; auto site=[&](int v){if(!S[v]){S[v]=1;todo.push_back(v);}};
    for(int v=0;v<n;v++)if((ll)A[v].size()>Dst)site(v);
    bool heavy=it%4==3; int extra=heavy?R(n/50):R(3)?R(max(1,(int)(budget/6))):1;   // every fourth tree: many losses, to press the inequalities for(int i=0;i<extra;i++)site(R(n));
    {vi hit(n);while(todo.size()){int v=todo.back();todo.pop_back();for(int w:A[v])if(!S[w]&&++hit[w]==2)site(w);}}
    ll s=count(S.begin(),S.end(),1),zeta=0; double room=heavy?n/5:budget-s;
    int mode=R(4);                                   // removed: none, scattered, leaves, connected lumps
    if(mode)for(int tr=0;tr<n/4;tr++){int v=R(n);if(S[v]||Z[v]||(mode==2&&A[v].size()>1))continue;vi q{v};int lim=mode==3?30:1;
      for(size_t i=0;i<q.size();i++){int u=q[i];if(S[u]||Z[u]||zeta+(ll)A[u].size()>room)continue;Z[u]=1;zeta+=A[u].size();for(int w:A[u])if((int)q.size()<lim)q.push_back(w);}}
    ll lam=s+zeta; vector<char> mob(n); for(int v=0;v<n;v++)mob[v]=!S[v]&&!Z[v];
    vi d(n),con(n),zn(n); for(int v=0;v<n;v++)for(int w:A[v])d[v]+=mob[w],con[v]+=S[w],zn[v]+=Z[w];
    ll ML=0,SL=0,W1=0,W3=0,N1=0,W2=0,C2=0,fr=0,lost=0;
    for(int v=0;v<n;v++){ if(!mob[v]||zn[v])lost++; if(!mob[v])continue; CK(con[v]<=1); bool lf=A[v].size()==1; fr+=!con[v];
      if(lf){ML+=d[v];SL+=con[v];continue;}
      if(con[v]){W1+=d[v];N1+=d[v]>=1;} else {if(d[v]>=3)W3+=d[v]; if(!zn[v]){CK(d[v]>=2);W2+=d[v];C2++;}}}
    CK(ML<=3*W1+W3+2*zeta+2); CK(ML>=N1-2*s-zeta); CK(lost<=s+2*zeta); if(lam)spoilmax=max(spoilmax,lost/(double)lam);
    CK(lv<=ML+SL+s+2*zeta); CK(fr>=(n-lv)-2*s-zeta-s-2*zeta);
    if(lam>budget)continue; few++;
    double en=eta*n; CK(fr>=.98*en-1); rf=min(rf,fr/en);
    int ty; if(ML>=en/4){ty=W3>=en/30?1:3; if(ty==1&&W1>=en/30&&R(2))ty=3; CK((ty==1?W3:W1)>=en/30);} else {ty=2;CK(SL>=.74*en&&N1<=.26*en&&W2>=1.46*en);}
    double d0=320/eta; vi col(n); for(int v=1;v<n;v++)col[v]=!col[par[v]];
    // windows
    vector<vi> W; vi isP(n); int P=0; for(int v=0;v<n;v++){for(int w:A[v])isP[v]|=A[w].size()==1;P+=isP[v];} bool leafw=P>=en/40;
    if(leafw){vector<vi> c[2];for(int v=0;v<n;v++)if(isP[v]&&A[v].size()<=d0&&mob[v]&&!zn[v]){for(int w:A[v])if(A[w].size()==1&&mob[w]){c[col[v]].push_back({v,w});break;}}
      W=c[c[1].size()>c[0].size()]; CK(W.size()>=.004375*en);}
    else {vector<char> in(n);ll cnt=0,ends=0,br=0;for(int v=0;v<n;v++)if(A[v].size()>1){int k=0;for(int w:A[v])k+=A[w].size()>1;ends+=k==1;br+=k>=3;if(!isP[v]&&k<3){CK(k==2&&A[v].size()==2);in[v]=1;cnt++;}}
      CK(cnt>=.95*en&&br<=ends); vector<char> dn(n);ll paths=0,blocks=0;
      for(int v=0;v<n;v++)if(in[v]&&!dn[v]){int k=0;for(int w:A[v])k+=in[w];if(k==2)continue;paths++;vi q{v};dn[v]=1;for(;;){int u=q.back(),z=-1;for(int w:A[u])if(in[w]&&!dn[w])z=w;if(z<0)break;dn[z]=1;q.push_back(z);}
        for(size_t i=0;i+6<=q.size();i+=6){blocks++;bool ok=1;for(int j=0;j<6;j++)ok&=mob[q[i+j]];if(ok)W.push_back({q[i+1],q[i+2],q[i+3],q[i+4]});}}
      CK(paths<=P+br&&blocks>=.11*en&&W.size()>=blocks-lam);}
    // candidates, coins
    vi X[2];double wt[2]={0,0};for(int v=0;v<n;v++)if(mob[v]&&A[v].size()>1){bool o=ty==1?!con[v]&&d[v]>=3:ty==3?con[v]&&d[v]>=1:!con[v]&&!zn[v];if(o)X[col[v]].push_back(v),wt[col[v]]+=d[v];}
    int b=wt[1]>wt[0];CK(wt[b]>=en/60-1);double p=1/(2*d0);vector<char> C(n);double w=0;for(int v:X[b])if(U()<p)C[v]=1,w+=d[v];
    vector<vi> V;for(auto&x:W){bool ok=1;for(int v:x){ok&=!C[v];for(int u:A[v])ok&=!C[u];}if(ok)V.push_back(x);}
    size_t use=min<size_t>(V.size(),max(1.,eta*eta*n/6400));shuffle(V.begin(),V.end(),rng);size_t all=V.size();V.resize(use);
    vector<char> nw(n),iw(n);for(auto&x:V)for(int v:x){iw[v]=1;nw[v]=1;for(int u:A[v])nw[u]=1;}
    vi L;for(int v=0;v<n;v++)if(mob[v]&&A[v].size()==1&&!nw[v]&&(ty==2?con[v]:d[v])&&!C[A[v][0]])L.push_back(v);
    // test of the output from the definitions
    vi id(n,-1);for(size_t i=0;i<V.size();i++)for(int v:V[i]){CK(id[v]<0&&mob[v]);id[v]=i;}
    for(size_t i=0;i<V.size();i++){for(size_t j=0;j<V[i].size();j++){int v=V[i][j];for(int u:A[v]){CK(!Z[u]&&!C[u]&&(id[u]==-1||id[u]==(int)i));if(S[u])CK(leafw&&j==0);
        if(!leafw&&id[u]<0)CK(A[u].size()==2&&mob[u]);}CK(!C[v]);CK(leafw?(j?A[v].size()==1:A[v].size()<=d0):A[v].size()==2);}
      for(size_t j=1;j<V[i].size();j++)CK(count(A[V[i][j]].begin(),A[V[i][j]].end(),V[i][j-1])==1);}
    for(int v=0;v<n;v++)if(C[v]){CK(mob[v]&&A[v].size()>1&&(ll)A[v].size()<=Dst);for(int u:A[v])CK(!C[u]);}
    for(int v:L){CK(mob[v]&&A[v].size()==1&&!C[v]&&!iw[v]&&!C[A[v][0]]&&!iw[A[v][0]]);CK(ty==2?S[A[v][0]]:mob[A[v][0]]);}
    CK(L.size()>=.1*en); rl=min(rl,L.size()/(.1*en)); 
    double a1=all/(en/600),a2=w/(eta*eta*n/50000); if(a1<1||a2<1)coinbad++; rw=min(rw,a1);rc=min(rc,a2); rg=min(rg,wt[b]/(en/60));
    seen[string("type ")+(ty==1?"I":ty==2?"II":"III")+(leafw?", leaf windows":", path windows")]++;
  }
  printf("%d trees of 200000 to 700000 nodes; inequalities hold in all; %d with losses at most eta n/200, tested in full\n",T,few);
  for(auto&x:seen)printf("  %-24s %d\n",x.first.c_str(),x.second);
  printf("smallest ratio to the bound: windows %.2f, weight of C %.2f (before the coins %.2f), leaves %.2f; no contact %.3f eta n\n",rw,rc,rg,rl,rf);
  printf("coins gave too little in %d trees (n too small for Chebyshev); lost nodes / losses at most %.3f\n",coinbad,spoilmax);
}
