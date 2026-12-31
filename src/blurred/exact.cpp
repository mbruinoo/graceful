// Builds a graceful labelling of a tree with two big stars u,v, many "cherries" (nodes with two spare leaves) and an
// arbitrary low-degree rest, by the method of TWO_STARS.md.  Usage: exact kind n starFraction cherryFraction slack w seed
// kind: rec (random recursive), path2 (long random walk-like tree), deg5 (random, degree<=5), bin (heap binary)
#include <bits/stdc++.h>
using namespace std; typedef long long ll;
mt19937_64 R; ll rnd(ll a,ll b){return a+(ll)(R()%(unsigned long long)(b-a+1));} double U(){return (R()>>11)*0x1p-53;}
int main(int c,char**v_){ string kind=v_[1]; ll n=atoll(v_[2]); double sf=atof(v_[3]),cf=atof(v_[4]),sl=atof(v_[5]),wf=atof(v_[6]); R.seed(atoll(v_[7]));
 ll al=sf*n, be=sf*n+7, q=cf*n, m=n-al-be-2*q;           // core T'' has m nodes; 0=u, last=v (made adjacent or not)
 vector<vector<int>> g(m); auto add=[&](int a,int b){g[a].push_back(b);g[b].push_back(a);};
 int u=0; ll nS=0,nR=0; vector<int> par_;
 for(int i=1;i<m;i++){int p; if(kind=="rec")p=rnd(0,i-1); else if(kind=="path2")p=max<ll>(0,i-1-rnd(0,2)); else if(kind=="bin")p=(i-1)/2;
   else {do p=rnd(max(0,i-50),i-1); while(g[p].size()>=5);} add(p,i);}
 int v=m-1; bool adj=false; for(int y:g[u]) if(y==v)adj=true;
 // u needs a neighbour x != v having a neighbour x2 not in {u,v}
 int x=-1,x2=-1; for(int y:g[u]) if(y!=v&&x<0) for(int z:g[y]) if(z!=u&&z!=v){x=y;x2=z;break;}
 if(adj||x<0){puts("unsupported shape");return 1;}
 // cherries: q core nodes, random, not special
 vector<char> isq(m,0); {ll k=0; while(k<q){int a=rnd(1,m-2); if(!isq[a]&&a!=x&&a!=x2){isq[a]=1;k++;}}}
 ll N=n-1,s=((N-2)%2==0)?2:3,M=N-s,w=wf*n,r0=sl*n,z0=max<ll>(4,w*0.05);
 auto b=[&](ll l){ll z=M-l; return z<=z0?0.0:min(1.0,(double)z/w);};
 double cs=0; for(ll y=1;y<=w;y++)cs+=1-b(M-y); double xi=(m+r0)/(M-cs); if(xi>=1){puts("too dense");return 1;}
 vector<char> num(N+1,0),len(N+1,0),Z(N+1,0); vector<int> lab(m,-1);   // 1 = free for the core
 vector<int> owner(N+1,-9);          // who sits on a number: core id, or -1 u-leaf, -2 v-leaf, m+core id: cherry leaf
 vector<char> usedL(N+1,0);
 auto put=[&](ll nr,int own,ll l){ if(owner[nr]!=-9||usedL[l]){printf("CLASH %lld %lld\n",nr,l);exit(2);} owner[nr]=own;usedL[l]=1;};
 ll cu=0,cv=0; lab[u]=0;owner[0]=u; lab[v]=M;owner[M]=v;
 lab[x]=M+2;put(M+2,x,M+2); lab[x2]=2;put(2,x2,M); for(ll y=M+1;y<=N;y++) if(y!=M+2){put(y,-1,y);cu++;}
 bool x2v=false,xv=false; for(int y:g[x2])x2v|=y==v; for(int y:g[x])xv|=y==v;
 if(x2v){usedL[M-2]=1;num[M-2]=1;} else {put(M-2,-1,M-2);cu++;} if(xv)usedL[2]=1; else len[2]=1;
 num[M/2]=len[M/2]=1; ll lastu=-1;
 for(ll y=1;y<M/2;y++) if(y!=2){ if(U()>=xi){Z[y]=Z[M-y]=1;continue;} double cc=1-b(M-y);
   num[y]=num[M-y]=len[y]=len[M-y]=1; if(U()<cc){len[M-y]=0; if(U()<.5){num[M-y]=0;put(M-y,-1,M-y);cu++;lastu=y;} else {num[y]=0;put(y,-2,M-y);cv++;}}}
 if((cu-al)%2){ll y=lastu; owner[M-y]=-9;usedL[M-y]=0;num[M-y]=1;num[y]=0;put(y,-2,M-y);cu--;cv++;}
 ll r=-1; {ll f=0;for(ll y=0;y<=N;y++)f+=num[y]; r=f-(m-4);}
 // core: outward from the special nodes; joins (two placed neighbours) are few
 // cut nodes first (closed under branching, so a piece touches at most two), then the pieces in random order, each outward
 // from the node under its upper cut node
 vector<int> ord; vector<char> S(m,0); ll L=max<ll>(20,pow(n,0.55)); { for(int a:{u,v,x,x2})S[a]=1; vector<int> pa(m,-1),o{0}; for(size_t i=0;i<o.size();i++) for(int y:g[o[i]]) if(y!=pa[o[i]]){pa[y]=o[i];o.push_back(y);}
   vector<ll> sz(m,1); vector<int> below(m,0); for(ll i=m-1;i>=0;i--){int a=o[i]; if(sz[a]>L||below[a]>1)S[a]=1; if(pa[a]>=0){ if(S[a])below[pa[a]]++; else {sz[pa[a]]+=sz[a];below[pa[a]]+=below[a]>0;} } }
   for(int a:o) if(S[a]&&a!=u&&a!=v&&a!=x&&a!=x2)ord.push_back(a); nS=ord.size()+4;
   vector<int> roots; for(int a:o) if(!S[a]&&pa[a]>=0&&S[pa[a]])roots.push_back(a); shuffle(roots.begin(),roots.end(),R);
   stable_partition(roots.begin(),roots.end(),[&](int a){return below[a]>0;});   // pieces that join two cut nodes go first
   for(int q0:roots){ size_t i=ord.size(); ord.push_back(q0); for(;i<ord.size();i++) for(int y:g[ord[i]]) if(y!=pa[ord[i]]&&!S[y]) ord.push_back(y); }
   nR=roots.size(); par_=pa; }
 // degree in the whole tree, for the parity rule
 auto degT=[&](int a){return (ll)g[a].size()+(isq[a]?2:0);};
 int lastE=-1; for(int a:ord) if(degT(a)%2==0)lastE=a; ll par=0,tries=0,maxt=0;
 for(int a:ord){ vector<ll> P; for(int y:g[a]) if(lab[y]>=0)P.push_back(lab[y]);
   int pn=par_[a]; ll p=pn>=0&&lab[pn]>=0?lab[pn]:(P.size()?P[0]:M/2); bool ok=false; ll t=0; double top=min(1.0,max(b(M-1-min(p,abs(M-p))),0.05)); 
   bool far=pn<0||S[pn]||S[a];
   for(;t<20000000&&!ok;t++){ ll y=S[a]?rnd(M/4,3*M/4):far?rnd(1,M-1):rnd(max<ll>(1,M-p-w+1),min(M-1,M-p+w-1)); if(!num[y])continue;
     if(a==lastE&&(par+y)%2)continue;
     bool good=true; for(size_t i=0;i<P.size()&&good;i++){ll l=abs(P[i]-y); if(l==0||l>N||!len[l])good=false; for(size_t j=0;j<i;j++) if(abs(P[j]-y)==l)good=false;}
     if(!good)continue; double bb=b(abs(p-y)); if(bb>0&&!far){double lo=max((double)z0/w,min(1.0,(double)max<ll>(0,min(p,abs(M-p))-w)/w*2)); if(U()>lo/bb)continue;}
     ok=true; lab[a]=y;num[y]=0;owner[y]=a; for(ll pp:P){len[abs(pp-y)]=0;usedL[abs(pp-y)]=1;} if(degT(a)%2==0)par+=y; }
   tries+=t;maxt=max(maxt,t); if(!ok){printf("core stuck: node on %lld has no place for a child; %zu placed neighbours; placed %lld of %lld\n",p,P.size(),(ll)count_if(lab.begin(),lab.end(),[](int q){return q>=0;}),m);return 1;} }
 if(par%2){puts("all outside nodes odd: parity should be even");}
 vector<ll> Y0,D0; for(ll y=0;y<=N;y++) if(num[y])Y0.push_back(y); for(ll l=1;l<=N;l++) if(len[l])D0.push_back(l);
 printf("%s n=%lld M=%lld core=%lld cherries=%lld cut=%lld pieces=%lld zone=%.3f leftover numbers=%zu lengths=%zu tries/node=%.0f max %lld\n",kind.c_str(),n,M,m,q,nS,nR,1-xi,Y0.size(),D0.size(),(double)tries/m,maxt);
 if(Y0.size()!=D0.size()){puts("count error");return 2;}
 vector<char> par2(N+1,0); for(int i=0;i<m;i++) if(isq[i])par2[lab[i]]=1;      // free cherry parents
 vector<char> br(N+1,0); // broken pair
 auto freeZ=[&](ll y){return y>0&&y<M&&Z[y]&&!br[y];}; auto brk=[&](ll y){br[y]=br[M-y]=1;};
 ll su=0,sv=0; auto single=[&](ll y,bool tu){ // number y taken together with length y (tu) or M-y; the other two go to u or v
   if(tu){put(M-y,-1,M-y);su++;} else {put(M-y,-2,y);sv++;} };
 shuffle(Y0.begin(),Y0.end(),R); sort(D0.rbegin(),D0.rend()); size_t rr=Y0.size(); for(size_t i=0;i<rr;i++) if(Y0[i]+D0[i]==M) swap(Y0[i],Y0[(i+1)%rr]);
 ll minopt=1e18; double avopt=0; struct Op{ll a,b,y1,t;}; ll held=-1; vector<int> at(N+1,-1); for(int i=0;i<m;i++)at[lab[i]]=i;
 for(size_t i=0;i<rr;i++){ ll y0=Y0[i],d=D0[i]; bool odd=(y0+d)%2; ll opt=0; Op best{-1,0,0,0};
   for(int sg=1;sg>=-1;sg-=2) for(ll t=(d%2?1:2);t<=M-d;t+=2){ ll bb=y0+sg*t; if(bb<1||bb>=M)break; if(!par2[bb]||!freeZ(t))continue; ll a=(M-d+t)/2,y1=(M+d+t)/2;
     if(a==bb||a<1||!par2[a]||!freeZ(y1)||y1==t||y1+t==M)continue; vector<ll> e={t,y1};
     if(!odd)e.push_back(bb/2); else if(held>=0){e.push_back((bb+held)/2);e.push_back(abs(bb-held)/2);} bool ok=true;
     for(size_t j=2;j<e.size();j++){ok&=freeZ(e[j]); for(size_t k=0;k<j;k++)ok&=e[j]!=e[k]&&e[j]+e[k]!=M;} if(!ok)continue; opt++; if(rnd(1,opt)==1)best={a,bb,y1,t}; }
   if(!opt){printf("repair %zu of %zu has no option (length %lld)\n",i,rr,d);return 1;} minopt=min(minopt,opt);avopt+=opt;
   auto [a,bb,y1,t]=best; par2[a]=par2[bb]=0; int A=m+at[a],B=m+at[bb];
   put(y1,A,d);put(t,A,M-y1);brk(y1);single(y1,false); put(y0,B,t);brk(t);single(t,true);
   if(!odd){put(bb/2,B,bb/2);brk(bb/2);single(bb/2,true);} else if(held<0)held=bb;
   else {ll hi=(bb+held)/2,lo=abs(bb-held)/2,big=max(bb,held),sm=min(bb,held); put(hi,m+at[sm],lo);put(lo,m+at[big],hi);brk(hi);brk(lo);single(hi,true);single(lo,true);held=-1;} }
 if(held>=0){puts("parity error");return 2;}
 for(ll a=1;a<M;a++) if(par2[a]){ ll S=a>=M/2?a:M+a; bool ok=false; for(ll t=0;t<5000000&&!ok;t++){ll y=rnd(max<ll>(1,S-M+1),min(S-1,M-1)),y2=S-y; if(y==y2||!freeZ(y)||!freeZ(y2))continue; ok=true;
    put(y,m+at[a],abs(y-a));put(y2,m+at[a],abs(y2-a));brk(y);brk(y2);single(y,S==a);single(y2,S==a);} if(!ok){puts("cherry stuck");return 1;} }
 ll nu=al-cu-su,nv=be-cv-sv; if(nu<0||nv<0||nu%2){printf("star count %lld %lld\n",nu,nv);return 2;}
 for(ll y=1;y<M/2;y++) if(Z[y]&&!br[y]){ if(nu>0){put(y,-1,y);put(M-y,-1,M-y);nu-=2;} else {put(y,-2,M-y);put(M-y,-2,y);nv-=2;} }
 // independent check from the definition
 vector<char> LL(n,0); ll bad=0,edges=0,ku=0,kv=0; vector<int> kc(m,0),seen(m,0); auto ed=[&](ll a,ll b){ll l=abs(a-b);edges++; if(l<1||l>N||LL[l])bad++; else LL[l]=1;};
 for(ll y=0;y<=N;y++){int o=owner[y]; if(o==-9)bad++; else if(o==-1){ku++;ed(0,y);} else if(o==-2){kv++;ed(M,y);} else if(o>=m){kc[o-m]++;ed(lab[o-m],y);} else {seen[o]++; if(lab[o]!=y)bad++;}}
 for(int i=0;i<m;i++){bad+=seen[i]!=1;bad+=kc[i]!=(isq[i]?2:0); for(int y:g[i]) if(y<i)ed(lab[i],lab[y]);}
 bad+=ku!=al;bad+=kv!=be;bad+=edges!=N; printf("  repairs: options least %lld mean %.0f; stars %lld and %lld leaves; %s\n",minopt,avopt/rr,ku,kv,bad?"NOT GRACEFUL":"GRACEFUL"); return bad!=0; }
