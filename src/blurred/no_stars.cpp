// NO_STARS.md: exact graceful labelling with neither big stars nor cherries.  Usage: no_stars kind n levels bunches reserveShare seed
// tip (tripled block, small stars on the longest lengths) -> cut nodes -> pieces, balanced -> reserve leaves matched exactly by exchanges. bunches = nodes that get 12 new leaves
// kind: rec | gw (random labelled tree, uniform) | gw3 (uniform with fewer leaves: every edge at random subdivided w.p. 1/2)
#include <bits/stdc++.h>
using namespace std; typedef long long ll; mt19937_64 R; ll rnd(ll a,ll b){return a+(ll)(R()%(unsigned long long)(b-a+1));} double U(){return (R()>>11)*0x1p-53;}
int main(int c,char**V){ string kind=V[1]; ll n=atoll(V[2]); int D=atoi(V[3]); ll bun=atoll(V[4]); double rs=atof(V[5]); R.seed(atoll(V[6]));
 vector<vector<int>> g; {vector<pair<int,int>> e; ll k=kind=="gw3"?2*n/3:n; if(kind=="rec") for(int i=1;i<k;i++)e.push_back({i,(int)rnd(0,i-1)}); else { // Pruefer
     vector<int> p(k-2),d(k,1); for(auto&x:p){x=rnd(0,k-1);d[x]++;} priority_queue<int,vector<int>,greater<int>> Q; for(int i=0;i<k;i++)if(d[i]==1)Q.push(i); for(int x:p){int l=Q.top();Q.pop();e.push_back({l,x});if(--d[x]==1)Q.push(x);} int a=Q.top();Q.pop();e.push_back({a,Q.top()});}
   if(kind=="gw3"){ll nxt=k; shuffle(e.begin(),e.end(),R); size_t E=e.size(); for(size_t i=0;i<E&&nxt<n;i++){int m=nxt++; e.push_back({m,e[i].second}); e[i].second=m;} }
   {ll old=e.size()+1; vector<int> o(old);iota(o.begin(),o.end(),0);shuffle(o.begin(),o.end(),R); o[1]=e[0].first==o[0]?e[0].second:e[0].first; if(o[1]!=e[0].first&&o[1]!=e[0].second)o[1]=e[0].first; o[0]=o[1]==e[0].first?e[0].second:e[0].first; ll nx=old; sort(o.begin()+2,o.begin()+bun); set<int> ch(o.begin(),o.begin()+bun); for(int a:ch)for(int j=0;j<12;j++)e.push_back({(int)nx++,a}); n=nx;} g.resize(n); for(auto[a,b]:e){g[a].push_back(b);g[b].push_back(a);} }
if(getenv("TRY"))R.seed(1000*atoll(getenv("TRY"))+atoll(V[6])); // same tree, new draw of the placing
 ll N=n-1; auto deg=[&](int a){return (ll)g[a].size();}; auto leaf=[&](int a){return g[a].size()==1;};
 vector<char> num(N+1,1),len(N+1,1); len[0]=0; vector<int> lab(n,-1); vector<char> S(n,0);
 auto place=[&](int a,ll y){ if(!num[y]){printf("tip clash number %lld\n",y);exit(2);} num[y]=0;lab[a]=y;S[a]=1; for(int b:g[a]) if(lab[b]>=0){ll l=abs(lab[b]-y); if(!len[l]){printf("tip clash length %lld\n",l);exit(2);} len[l]=0;} };
 // tip = the tripled block of NO_STARS.md: u at 0, v at N; level k: 3^k stars (low 4 | 8..19), (high 7 | 17..27,30) with 12 leaves, 3^k single edges (high 20 - low 15)
 vector<char> near(n,0); auto lvs=[&](int a){int k=0;for(int b:g[a])k+=leaf(b)&&!near[b];return k;}; auto P=[&](bool lo,ll t){return lo?t:N-t;};
 auto star=[&](int a,bool lo,ll i,vector<ll> T){ near[a]=1; place(a,P(lo,i)); size_t k=0; for(int b:g[a]) if(k<T.size()&&leaf(b)&&!near[b]){near[b]=1;place(b,P(!lo,T[k++]));} if(k<T.size()){puts("too few leaves");exit(2);} };
 int u=-1,v=-1; for(int a=0;a<n&&u<0;a++) if(lvs(a)>=12) for(int b:g[a]) if(lvs(b)>=12){u=a;v=b;break;} if(u<0){puts("no adjacent hubs");return 1;}
 star(u,true,0,{1,2,3,4,5}); star(v,false,0,{6,7,8,9,10,11});
 vector<int> hubs,ones; {vector<int> o(n);iota(o.begin(),o.end(),0);shuffle(o.begin(),o.end(),R); vector<char> no(n,0); auto blk=[&](int a){no[a]=1;for(int b:g[a])no[b]=1;}; blk(u);blk(v); for(int a:o) if(!near[a]&&!no[a]&&lvs(a)>=1){ blk(a); if(lvs(a)>=12)hubs.push_back(a); else if(lvs(a)>=1)ones.push_back(a);} }
 ll tipS=12; {size_t h=0,e=0; ll q=1; for(int k=0;k<D;k++,q*=3){ if(h+2*q>hubs.size()){puts("too few hubs");return 1;} for(ll r=0;r<q;r++){ vector<ll> A,B; for(int t=8;t<20;t++)A.push_back(q*t+r); for(int t=17;t<28;t++)B.push_back(q*t+r); B.push_back(q*30+r);
    star(hubs[h++],true,4*q+r,A); star(hubs[h++],false,7*q+r,B); star(ones[e++],false,20*q+r,{15*q+r}); } tipS=36*q; } }
 for(ll z=0;z<tipS;z++) if(len[N-z]){puts("tip hole");return 2;}
 ll nt=0;for(int i=0;i<n;i++)nt+=S[i];
 // reserve
 vector<char> res(n,0); vector<int> lv; ll nl=0; for(int i=0;i<n;i++) if(leaf(i)){nl++; if(!S[i])lv.push_back(i);} shuffle(lv.begin(),lv.end(),R); ll q=min<ll>(rs*n,lv.size()*0.9); for(ll i=0;i<q;i++)res[lv[i]]=1;
 // cut
 vector<int> ord,pa(n,-1),o{u}; for(size_t i=0;i<o.size();i++) for(int y:g[o[i]]) if(y!=pa[o[i]]){pa[y]=o[i];o.push_back(y);}
 {ll L=max<ll>(20,pow(n,getenv("PC")?atof(getenv("PC")):0.5)); vector<ll> sz(n,1); vector<int> bel(n,0); vector<int> cut; for(ll i=n-1;i>=0;i--){int a=o[i]; if(res[a])continue; bool nw=!S[a]&&(sz[a]>L||bel[a]>1); if(nw){S[a]=1;cut.push_back(a);} if(pa[a]>=0){if(S[a])bel[pa[a]]++; else {sz[pa[a]]+=sz[a];bel[pa[a]]+=bel[a]>0;}}}
   reverse(cut.begin(),cut.end()); ord=cut; vector<int> rt; for(int a:o) if(!S[a]&&!res[a]&&S[pa[a]])rt.push_back(a); shuffle(rt.begin(),rt.end(),R); stable_partition(rt.begin(),rt.end(),[&](int a){return bel[a]>0;});
   for(int r:rt){size_t i=ord.size();ord.push_back(r); for(;i<ord.size();i++) for(int y:g[ord[i]]) if(y!=pa[ord[i]]&&!S[y]&&!res[y])ord.push_back(y);} printf("%s n=%lld leaves %.3f n, degree up to %zu; tip: %lld nodes for the %lld longest lengths (levels %d); cut %zu pieces %zu; reserve %lld\n",kind.c_str(),n,(double)nl/n,(*max_element(g.begin(),g.end(),[](auto&a,auto&b){return a.size()<b.size();})).size(),nt,tipS,D,cut.size(),rt.size(),q); fflush(stdout);}
 // targets for what stays free: numbers flat, lengths leaning to the short ones; block-wise
 ll bs=max<ll>(50,n/2000),nb=N/bs+1; vector<double> aY(nb,0),aD(nb,0),tY(nb),tD(nb),iY(nb),iD(nb); double wy=0,wd=0; for(ll y=0;y<=N;y++){aY[y/bs]+=num[y];aD[y/bs]+=len[y];}
 double lean=getenv("LEAN")?atof(getenv("LEAN")):0.9; for(ll b=0;b<nb;b++){ double mid=min((b+.5)*bs,N-(b+.5)*bs), z=N-(b+.5)*bs; tY[b]=aY[b]*min(1.,mid/(5*tipS));tD[b]=aD[b]*(1+lean-2*lean*(b+.5)/nb)*min(1.,z/(8*tipS));wy+=tY[b];wd+=tD[b];} for(ll b=0;b<nb;b++){tY[b]*=q/wy;tD[b]*=q/wd;iY[b]=max(1.,aY[b]-tY[b]);iD[b]=max(1.,aD[b]-tD[b]);}
 auto ev=[&](const char*s,double d){return getenv(s)?atof(getenv(s)):d;}; double WF=ev("WF",0.9),WT=ev("WT",0.1),LA=ev("LA",2.5),BO=ev("BO",3);int WA=ev("WA",24);
 int lastE=-1; for(int a:ord) if(deg(a)%2==0)lastE=a; ll par=0; for(int i=0;i<n;i++) if(lab[i]>=0&&deg(i)%2==0)par+=lab[i]; ll tr=0;
 for(int a:ord){ ll P[60];int k=0; for(int y:g[a]) if(lab[y]>=0&&k<60)P[k++]=lab[y]; int pn=pa[a]; bool far=S[a]||S[pn]; ll p=k?P[0]:N/2; if(!far)p=lab[pn]; ll t=min(p,N-p); ll w=max<ll>(WF*tipS,WT*t); ll av=S[a]?0:(far||k>1)?ev("AV",0.2)*N+tipS:leaf(a)?LA*tipS:0; // piece starts and leaves keep away from the ends
   ll by=-1;double bv=-1e18; int got=0,want=WA; for(ll j=0;j<4000000&&got<want;j++){ if(j>3000&&got)break; if(j>100000)far=true; ll y=S[a]?rnd(N/4,3*N/4):far?rnd(0,N):rnd(max<ll>(0,N-p-w),min(N,N-p+w)); if(!num[y])continue; if(j<100000&&min(y,N-y)<av)continue; if(a==lastE&&(par+y)%2)continue; bool ok=true; for(int i=0;i<k&&ok;i++){ll l=abs(P[i]-y); if(!len[l])ok=false; for(int h=0;h<i;h++)if(abs(P[h]-y)==l)ok=false;} if(!ok)continue; got++; tr++;
     double sc=(aY[y/bs]-tY[y/bs])/iY[y/bs]; if(aY[y/bs]<=tY[y/bs])sc-=.3; for(int i=0;i<k;i++){ll l=abs(P[i]-y)/bs; {double q=(aD[l]-tD[l])/iD[l]-(aD[l]<=tD[l]?.3:0); sc+=q*(N-l*bs<10*tipS?BO:1);}} if(sc>bv){bv=sc;by=y;} }
   if(by<0){puts("core stuck");return 1;} lab[a]=by;num[by]=0;aY[by/bs]--; for(int i=0;i<k;i++){ll l=abs(P[i]-by);len[l]=0;aD[l/bs]--;} if(deg(a)%2==0)par+=by; }
 // reserve leaves: slots a (several may share a number), numbers Y, lengths L; hill climbing by exchanges
 vector<int> sl; for(int i=0;i<n;i++)if(res[i])sl.push_back(i); vector<vector<int>> at(N+1); vector<int> A(q),mY(q,-1),mL(q,-1),oY(N+1,-1),oL(N+1,-1); for(int i=0;i<q;i++){A[i]=lab[g[sl[i]][0]];at[A[i]].push_back(i);}
 vector<int> fS,fY,fL,pS(q),pY(N+1),pL(N+1); auto ad=[&](vector<int>&f,vector<int>&p,int x){p[x]=f.size();f.push_back(x);}; auto rm=[&](vector<int>&f,vector<int>&p,int x){int i=p[x];f[i]=f.back();p[f[i]]=i;f.pop_back();};
 for(int i=0;i<q;i++)ad(fS,pS,i); ll su=0; for(ll y=0;y<=N;y++){if(num[y]){ad(fY,pY,y);su+=y;} if(len[y]){ad(fL,pL,y);su+=y;}} for(int i=0;i<q;i++)su+=A[i];
 printf("  core placed; free numbers %zu lengths %zu, parity %s;",fY.size(),fL.size(),su%2?"ODD":"even"); fflush(stdout);
 auto un=[&](int i){ad(fS,pS,i);ad(fY,pY,mY[i]);ad(fL,pL,mL[i]);oY[mY[i]]=oL[mL[i]]=-1;mY[i]=mL[i]=-1;}; auto set=[&](int i,ll y,ll l){rm(fS,pS,i);rm(fY,pY,y);rm(fL,pL,l);mY[i]=y;mL[i]=l;oY[y]=oL[l]=i;};
 { // longest lengths first: each takes a waiting leaf and a free number, the free number as near to an end as possible
   int top=ev("TOP",0.5)*q; vector<int> L(fL.begin(),fL.end()); sort(L.rbegin(),L.rend()); int miss=0; vector<int> stp(N+1,0);
   for(int j=0;j<top;j++){ ll l=L[j]; bool ok=false; for(ll x=0;x<=N-l&&!ok;x++) for(int sd=0;sd<2&&!ok;sd++){ ll y=sd?N-x:x, a=sd?y-l:y+l; if(!num[y]||oY[y]>=0)continue; while(stp[a]<(int)at[a].size()&&mY[at[a][stp[a]]]>=0)stp[a]++; if(stp[a]<(int)at[a].size()){set(at[a][stp[a]],y,l);ok=true;} } miss+=!ok; }
   vector<int> bad; for(int j=0;j<top;j++)if(oL[L[j]]<0)bad.push_back(L[j]);
   auto direct=[&](ll l){for(ll x=0;x<=N-l;x++) for(int sd=0;sd<2;sd++){ ll y=sd?N-x:x, a=sd?y-l:y+l; if(!num[y]||oY[y]>=0)continue; for(int i:at[a])if(mY[i]<0){set(i,y,l);return true;}} return false;};
   vector<int> rest; for(int l:bad){ bool ok=direct(l); for(ll x=0;x<=N-l&&!ok;x++) for(int sd=0;sd<2&&!ok;sd++){ ll y=sd?N-x:x,a=sd?y-l:y+l; if(!num[y])continue; int j=oY[y]; if(j<0){ for(int i:at[a]){ // number free, leaf in use: move that leaf's length elsewhere
           ll y2=mY[i],l2=mL[i]; un(i); set(i,y,l); if(direct(l2)){ok=true;break;} un(i); set(i,y2,l2);} }
         else for(int i:at[a])if(mY[i]<0){ ll l2=mL[j]; un(j); set(i,y,l); if(direct(l2)){ok=true;break;} un(i); set(j,y,l2);} } if(!ok)rest.push_back(l); } bad=rest;
   printf(" longest %d first: %d without a place, after two-step swaps %zu;",top,miss,bad.size()); if(bad.size()&&getenv("TRY")){puts(" next draw");return 3;} fflush(stdout);} double PIN=ev("PIN",0); ll pinl=N-ev("PZ",5)*tipS; double BE=ev("BE",10)/N; auto keep=[&](int i,ll l){return mL[i]>pinl?U()>PIN:mL[i]>l&&U()>exp(-BE*(mL[i]-l));}; // rarely give up a longer length for a shorter one
 ll st=0,mx=20000000000LL,KI=ev("KI",50000); clock_t T0=clock(); for(;st<mx&&fS.size();st++){ if((st&0xfffff)==0&&(clock()-T0)/CLOCKS_PER_SEC>ev("SEC",40))break; if((fS.size()==1&&st%4000==0)||(fS.size()<5&&st%KI==0)){int z=rnd(0,q-1); if(mY[z]>=0&&mL[z]<=pinl)un(z);} int k=rnd(0,2); int i;ll y,l;
   if(k==0){i=fS[rnd(0,fS.size()-1)];y=fY[rnd(0,fY.size()-1)];l=abs(A[i]-y); if(!len[l])continue; if(oL[l]>=0){if(l>pinl&&U()>PIN)continue;un(oL[l]);}}
   else if(k==1){i=fS[rnd(0,fS.size()-1)];l=fL[rnd(0,fL.size()-1)];y=rnd(0,1)?A[i]+l:A[i]-l; if(y<0||y>N||!num[y])continue; if(oY[y]>=0){if(keep(oY[y],l))continue;un(oY[y]);}}
   else {y=fY[rnd(0,fY.size()-1)];l=fL[rnd(0,fL.size()-1)];ll a=rnd(0,1)?y+l:y-l; if(a<0||a>N||at[a].empty())continue; i=at[a][rnd(0,at[a].size()-1)]; if(mY[i]>=0){if(keep(i,l))continue;un(i);}}
   set(i,y,l); }
 printf(" exchanges %lld, left over %zu;",st,fS.size()); if(fS.size()){vector<int> hs(10),hy(10),hl(10);for(int i:fS)hs[A[i]*10LL/(N+1)]++;for(int y:fY)hy[y*10LL/(N+1)]++;for(int l:fL)hl[l*10LL/(N+1)]++; auto pr=[&](const char*s,vector<int>&h){printf("\n   left over by tenth, %s:",s);for(int x:h)printf(" %d",x);}; pr("parents",hs);pr("numbers",hy);pr("lengths",hl);} if(fS.size()){puts(" NOT FINISHED");return 1;} for(int i=0;i<q;i++)lab[sl[i]]=mY[i];
 vector<char> a1(n,0),a2(n,0); ll bad=0; for(int i=0;i<n;i++){if(lab[i]<0||lab[i]>N||a1[lab[i]])bad++; else a1[lab[i]]=1; for(int y:g[i])if(y<i){ll l=abs(lab[i]-lab[y]); if(l<1||a2[l])bad++; else a2[l]=1;}} if(getenv("DUMP")){FILE*f=fopen(getenv("DUMP"),"w");for(int i=0;i<n;i++)for(int y:g[i])if(y<i)fprintf(f,"%d %d %d %d\n",i,y,lab[i],lab[y]);fclose(f);} puts(bad?" NOT GRACEFUL":" GRACEFUL"); return bad!=0; }
