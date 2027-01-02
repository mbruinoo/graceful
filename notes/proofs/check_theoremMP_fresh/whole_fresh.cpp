// One whole tree from section 3 to section 8 of theoremG_B.md, scaled down: start, ends, parity, conversions, heights, reverse
// matching, putting back, schedule with holes, loose piles, F's Lemma 6. Input: seed, variant. Output: a labelling, checked from the edges.
// Written from the page before check_theoremG_B was opened. Scaled, or done another way than on the page:
//  - T = 16S, S = 2048, mu = 34, two groups (d = 37, 40), I = 4W, Z = 10I to 37I; constants K, C etc. play no part.
//  - windows of my own (low suppliers at .3 sigma, second halves always paid by the high one of y, y'; closed nodes of both colours in
//    one high gap). Collisions are searched for, not excluded by the order of places and the remainder mod 48 (5.3, step 3).
//  - each cluster takes its eleven sites from weight classes, so that each group site has as many leaves as it needs here.
//  - heights are dealt by a greedy rule (a random choice errs by about sqrt(h) > mu here); average_fresh.py tests the random choice.
//  - 7: blocks are shifted by the largest coordinate in use, not by 4W; F 7.2: steps k, mu+1-k; intervals of mu+1 and mu in turn.
//  - the number of odd piles is set close to the number of tasks (the program starts itself again), to keep F's cycles few.
// Every number and length is booked when used; a second use, or a parity or a count that is off, stops the program. The last check is
// from the edges alone. CONTROL=1: helpers are forgotten in the parity of 5.3.
// variants: plain; onehub (all sites at one node, start of 3.3 if v is near); long (shortened edges); inner (all other nodes odd).
#include "start.h"
#include <random>
#include <string>
#include <cstdint>
#include <cstring>
#include <map>
#include <set>
#include <queue>
#include <cmath>
#include <unistd.h>
typedef long long ll;
mt19937_64 rg; ll rnd(ll n){ return rg()%n; }
[[noreturn]] void die(const string&m){ printf("FAIL: %s\n",m.c_str()); fflush(stdout); exit(1); }
#define NEED(c,m) do{ if(!(c)) die(m); }while(0)
const int LQ=1, FQ=1<<LQ, S=1024*FQ, MU=34; const int T=16*S, DL=37, DH=40; 
vector<vector<int>> adj; vector<ll> pile0, pl; vector<int> colr; vector<char> big; // big: 1 donor class, 2 +-2d class, 3 +-d class
vector<ll> num; ll N; int r_; ll a_,b_,Q_;
vector<int> who; vector<uint8_t> uN,uL;  // who: node, or -(site)-2 for a leaf of a pile
int newNode(int p){ adj.push_back({}); pile0.push_back(0); big.push_back(0); colr.push_back(0); int x=adj.size()-1; if(p>=0){ adj[p].push_back(x); adj[x].push_back(p); colr[x]=1-colr[p]; } return x; }
ll truedeg(int x){ return adj[x].size()+pile0[x]; }
void setNum(int x,ll v){ NEED(v>=0&&v<=N,"range"); NEED(!uN[v],"number twice"); uN[v]=1; who[v]=x; num[x]=v; }
void setLen(ll l){ NEED(l>=1&&l<=N,"length range"); NEED(!uL[l],"length twice"); uL[l]=1; }
void leaf(int site,ll v){ NEED(pl[site]>0,"pile empty at "+to_string(site)); NEED(v>=0&&v<=N&&!uN[v],"leaf number used"); setLen(llabs(v-num[site])); uN[v]=1; who[v]=-site-2; pl[site]--; }
ll inNum(int side,ll j){ return side? b_-j : a_+j; } ll outLen(int side,ll j){ return side? Q_-j : j; }
int main(int argc,char**argv){
  ll seed=atoll(argv[1]); int nodd=argc>3?atoi(argv[3]):0; string var=argc>2?argv[2]:"plain"; if(!nodd) nodd= var=="inner"?76900:76985; rg.seed(seed*7919+13);
  bool inner= var=="inner", onehub= var=="onehub", longp= var=="long";   // inner: all nodes of even degree lie at the start
  int nsites= 81000; ll W= inner?720000:250000; double zf= longp?37: inner?10:14; 
  // ---------- the tree
  int nH= onehub?1:24; vector<int> hub; hub.push_back(newNode(-1)); colr[hub[0]]=rnd(2);
  int Acol=rnd(2); if(onehub) Acol=1-colr[hub[0]];
  int nlong=0; vector<int> innerNodes;
  for(int i=1;i<nH;i++){ int p=hub[rnd(i)]; static const int ns[]={0,0,1,2,3,5,12}; int n=ns[rnd(7)]; if(longp&&i%4==0){ n=14+rnd(32); nlong++; } for(int q=0;q<n;q++){ p=newNode(p); innerNodes.push_back(p);} hub.push_back(newNode(p)); }
  if(onehub){ int p=hub[0]; for(int q=0;q<5;q++){ p=newNode(p); innerNodes.push_back(p);} }
  vector<int> sites; auto mk=[&](int p,ll w,int bg){ int x=newNode(p); pile0[x]=w; big[x]=bg; sites.push_back(x); return x; };
  ll I=4*W, Z=(ll)(zf*I); Z-=Z%4; ll need=(Z-I)/6; 
  auto bigsite=[&](ll w,int bg){ int h=hub[rnd(nH)]; if(colr[h]==Acol){ int m=newNode(h); if(rnd(2)) newNode(newNode(m)); h=m; } int x=mk(h,w,bg); if(rnd(3)==0) mk(x,1+2*rnd(4),0); return x; };
  for(int i=0;i<8;i++) bigsite(need*104/100+2000+rnd(1000),3); for(int i=0;i<8;i++) bigsite(need*54/100+2000+rnd(1000),2);
  ll dp= (ll)(W*(inner?1.6:1.3))+110000; for(int i=0;i<170;i++) bigsite(i<12? 90000+rnd(5000): dp+rnd(1000),1);
  int np=0; while(inner? np<nodd: (int)sites.size()<nsites){ int h=hub[rnd(nH)]; if(inner){ int x=mk(h,1+2*rnd(3),0); newNode(x); np++; continue; }
    int c=rnd(12)?1+(rnd(4)==0):3+rnd(4); vector<int> v; v.push_back(mk(h,0,0)); for(int i=1;i<c;i++){ int p=v[rnd(i)]; if(rnd(12)==0){ int t=newNode(p); v.push_back(mk(t,0,0)); } else v.push_back(mk(p,0,0)); } for(int x:v) if(!pile0[x]) pile0[x]= rnd(400)<386? 1+2*rnd(4) : 2+2*rnd(3); }
  if(!inner){ vector<int> q; for(int x:sites) if(!big[x]) q.push_back(x); shuffle(q.begin(),q.end(),rg); for(size_t i=0;i<q.size();i++) pile0[q[i]]= i<nodd? 1+2*rnd(4): 2+2*rnd(3); } // about as many odd piles as tasks, or the cycles of F 7.2 get too long for this size
  // branches that will be left out
  int base=adj.size(); auto branch=[&](int p){ int n=1+rnd(7); vector<int> v{newNode(p)}; for(int i=1;i<n;i++) v.push_back(newNode(v[rnd(2)? i-1: rnd(i)])); };
  for(int i=0;i<(inner?300:1500);i++) { int x=rnd(3)?rnd(base): (rnd(2)?hub[rnd(nH)]:sites[rnd(190)]); if(!(longp&&find(innerNodes.begin(),innerNodes.end(),x)!=innerNodes.end())) branch(x); }
  for(int x:innerNodes) if(rnd(2)){ if(longp){ newNode(x); newNode(x); } else branch(x); }
  // v
  int v; do { int k=rnd(5); v= k==0?hub[rnd(nH)]: k==1&&innerNodes.size()?innerNodes[rnd(innerNodes.size())]: k==2?sites[rnd(sites.size())]: k==3? adj[hub[rnd(nH)]][0]: rnd(base); if(onehub) v= k<2?hub[0]: innerNodes[rnd(4)]; } while(truedeg(v)<2);
  if(inner){ // prescribe the even nodes: a subset of {v,w,t1,t2}
    auto nl=[&](int x,int no){ vector<int> q; for(int y:adj[x]) if(y!=no&&truedeg(y)>1) q.push_back(y); return q.empty()?-1:q[rnd(q.size())]; };
    int w=nl(v,-1), t1=nl(v,w), t2=nl(w,v); set<int> ev; int mask=(seed%16); if(mask&1) ev.insert(v); if(mask&2) ev.insert(w); if(mask&4&&t1>=0) ev.insert(t1); if(mask&8&&t2>=0) ev.insert(t2);
    int n0=adj.size(); for(int x=0;x<n0;x++) if((truedeg(x)%2==0)!=(ev.count(x)>0)){ if(pile0[x]) pile0[x]++; else newNode(x); } }
  // a few leaves of piles near v as own nodes (they may become start nodes)
  vector<pair<int,int>> thin; { vector<pair<int,int>> bf{{v,-1}}; vector<int> dp_{0}; for(size_t i=0;i<bf.size();i++) if(dp_[i]<7){ int x=bf[i].first; for(ll c=min<ll>(pile0[x],3);c>0;c--){ newNode(x); pile0[x]--; } auto q=adj[x]; shuffle(q.begin(),q.end(),rg); int c1=0,c2=0; for(int y:q) if(y!=bf[i].second){ if(truedeg(y)>1? c1++>=4: c2++>=3) continue; thin.push_back({x,y}); bf.push_back({y,x}); dp_.push_back(dp_[i]+1); } } }
  { vector<int> s2; for(int x:sites) if(pile0[x]>0) s2.push_back(x); sites=s2; }
  int n=adj.size(); ll tot=n; for(ll q:pile0) tot+=q; N=tot-1; r_=N%4; pl=pile0; num.assign(n,-1);
  a_=2664*FQ; b_=N-r_-a_; Q_=b_-a_; const ll R=3*T/2-1-r_-2*a_;
  uN.assign(N+1,0); uL.assign(N+1,0); who.assign(N+1,-1);
  auto inA=[&](int x){ return colr[x]==Acol; }; vector<char> isS(n,0); for(int x:sites) isS[x]=1;
  vector<int> W2; for(int x=0;x<n;x++) if(truedeg(x)%2==0) W2.push_back(x);
  // ---------- section 3: start on a thinned tree round v (at most 4 non-leaves and 3 leaves as neighbours are offered), true degrees
  Tree TT; TT.N=N; TT.adj.resize(n); TT.deg.resize(n); for(int x=0;x<n;x++) TT.deg[x]=truedeg(x);
  for(auto&e:thin){ TT.adj[e.first].push_back(e.second); TT.adj[e.second].push_back(e.first); }
  vector<Start> got; struct Stop{}; try{ Starts X(TT,v,W2,[&](Start&s){ got.push_back(s); if(got.size()>=3000) throw Stop(); }); X.run(); }catch(Stop&){} NEED(got.size(),"no start");
  auto light=[&](vector<Start>&q){ vector<Start> w; for(auto&s:q){ bool ok=big[s.s]<2; for(auto&t:s.pl) ok&=big[t.node]<2; if(ok) w.push_back(s); } if(w.size()) q=w; }; light(got); // keep the few heaviest piles for the clusters
  Start st=got[rnd(got.size())]; vector<char> inst(n,0); auto setst=[&](){ fill(inst.begin(),inst.end(),0); for(auto&q:st.pl) inst[q.node]=1; }; setst();
  auto pickO=[&]()->int{ vector<int> c; for(int x:W2) if(!inst[x]&&x!=st.s&&!(isS[x]&&big[x]>=2)) c.push_back(x); if(c.empty()){ for(int x:W2) if(!inst[x]&&x!=st.s) return x; return -1; } return c[rnd(c.size())]; };
  int o=pickO(); int y=-1,y2=-1; string how="table";
  auto bigfree=[&](bool far){ vector<int> c; for(int x:sites) if(big[x]==1&&pile0[x]>50000&&inA(x)&&!inst[x]&&x!=st.s&&x!=o){ bool nx=false; for(int z:adj[x]) nx|=inst[z]; if(!(far&&nx)) c.push_back(x);} return c; };
  auto c=bigfree(true);
  if(c.size()<1){ // 3.3
    how="path"; int g=-1,bb=0; for(auto&q:st.pl) if(!inA(q.node)){ int k=0; for(int z:adj[q.node]) k+=big[z]==1; if(k>bb){bb=k;g=q.node;} } NEED(g>=0,"no g");
    vector<int> par(n,-1); vector<int> bf{v}; par[v]=v; for(size_t i=0;i<bf.size()&&par[g]<0;i++) for(int z:TT.adj[bf[i]]) if(par[z]<0){ par[z]=bf[i]; bf.push_back(z);} NEED(par[g]>=0,"g not in thinned tree");
    vector<int> q; for(int x=g;;x=par[x]){ q.push_back(x); if(x==v) break; } reverse(q.begin(),q.end()); NEED(q.size()<=6,"g too far");
    for(int z:adj[g]) if(big[z]==1&&pile0[z]>50000&&find(q.begin(),q.end(),z)==q.end()){ q.push_back(z); break; }
    Tree T3=TT; for(int z:adj[g]) if(find(T3.adj[g].begin(),T3.adj[g].end(),z)==T3.adj[g].end()&&T3.adj[g].size()<12) T3.adj[g].push_back(z);
    bool f; auto Rr=pathStarts(T3,q,W2,true,f); NEED(!f&&Rr.size(),"path start"); light(Rr); st=Rr[rnd(Rr.size())]; TT=T3; { bool h=false; for(int z:TT.adj[q.back()]) h|=z==g; if(!h) TT.adj[q.back()].push_back(g); } setst(); o=pickO(); how=st.name; c=bigfree(false); y=st.yNode; }
  else { y=c[rnd(c.size())]; c=bigfree(false); }
  { int kind; for(auto&q:st.pl) for(auto&q2:st.pl) for(int z:adj[q.node]) if(z==q2.node&&find(TT.adj[q.node].begin(),TT.adj[q.node].end(),z)==TT.adj[q.node].end()) TT.adj[q.node].push_back(z); int rr=checkStart(TT,st,W2,kind); NEED(rr==0,"start check "+to_string(rr)); }
  do y2=c[rnd(c.size())]; while(y2==y);
  bool flip= !inA(v); int yEnd=st.yEnd^(flip?1:0), p=st.p; int sAt=placeOf(st,st.s<0?0:st.sAt); int m=16;
  auto W2in=[&](){ for(int x:W2) if(!inst[x]&&x!=st.s) return false; return true; }();
  NEED((o<0)==W2in,"o");
  auto numAt=[&](int e,ll pc){ return e? N-pc: pc; };
  if(W2in&&truedeg(st.s)%2==0){ for(m=16;m<=17;m++){ ll s=0; for(auto&q:st.pl) if(truedeg(q.node)%2==0) s+=numAt(q.end^flip,q.place); s+=numAt(yEnd,m+p-sAt); if(s%2==0) break; } NEED(m<=17,"m"); }
  // ---------- section 4: the smaller tree
  vector<char> mark(n,0),kept(n,0); for(int x:sites) mark[x]=1; for(auto&q:st.pl) mark[q.node]=1; mark[st.s]=1; if(o>=0) mark[o]=1;
  vector<int> par(n,-1),ord{v}; par[v]=v; for(size_t i=0;i<ord.size();i++) for(int z:adj[ord[i]]) if(par[z]<0){ par[z]=ord[i]; ord.push_back(z);} 
  vector<int> ht(n,0); for(int i=n-1;i>=0;i--){ int x=ord[i]; if(mark[x]) kept[x]=1; if(x!=v){ if(kept[x]) kept[par[x]]=1; ht[par[x]]=max(ht[par[x]],ht[x]+1);} }
  vector<int> kd(n,0); for(int x:ord) if(kept[x]&&x!=v){ kd[x]++; kd[par[x]]++; }
  struct Sh{ int u1,u2; vector<int> mid; }; vector<Sh> sh; vector<char> drop(n,0);
  auto isIn=[&](int x){ return kept[x]&&!mark[x]&&kd[x]==2; };
  for(int x:ord) if(isIn(x)){ bool low=true; for(int z:adj[x]) if(z!=par[x]&&isIn(z)) low=false; if(!low) continue; vector<int> q; for(int w=x;isIn(w);w=par[w]) q.push_back(w); int L=q.size(); if(L<14) continue; int k=(L-13+11)/12; int f=1+rnd(L-12*k-1); Sh e; e.u1=q[f-1]; e.u2=q[f+12*k]; for(int i=0;i<12*k;i++){ e.mid.push_back(q[f+i]); drop[q[f+i]]=1; } sh.push_back(e); }
  vector<char> inT(n,0); for(int x=0;x<n;x++) inT[x]=kept[x]&&!drop[x];
  auto lo=[&](int x){ vector<int> q; for(int z:adj[x]) if(z!=par[x]&&!inT[z]&&!drop[z]) q.push_back(z); return q; };
  for(int x:ord) if(kept[x]&&!drop[x]){ auto even1=[&](int u){ auto q=lo(u); if(q.size()%2) for(int z:q) if(ht[z]<=1){ inT[z]=1; auto l=lo(z); if(l.size()%2) inT[l[0]]=1; break; } };
    if(mark[x]){ auto q=lo(x); if(q.size()%2){ int z=q[rnd(q.size())]; inT[z]=1; even1(z);} } else even1(x); }
  vector<vector<int>> st_(n); int h=0; vector<int> nodes; for(int x:ord) if(inT[x]){ h++; nodes.push_back(x); if(x!=v&&!drop[par[x]]){ st_[x].push_back(par[x]); st_[par[x]].push_back(x);} } for(auto&e:sh){ st_[e.u1].push_back(e.u2); st_[e.u2].push_back(e.u1);} 
  { ll E=0; for(int x:nodes) E+=st_[x].size(); NEED(E==2*(h-1),"smaller tree"); }
  // ---------- 5.3 parity first, with a dry run of closing (tree only)
  vector<char> cl(n,0); vector<int> cn(n,0);
  auto closeAdd=[&](vector<int> q){ vector<int> added; for(int x:q) NEED(!cl[x]||true,""); size_t k=q.size(); vector<int> all=q; for(int x:q) cl[x]=1; for(size_t i=0;i<all.size();i++) for(int z:st_[all[i]]) { cn[z]++; if(!cl[z]&&cn[z]>=2){ cl[z]=1; all.push_back(z); added.push_back(z);} } (void)k; return added; };
  vector<int> init; for(auto&q:st.pl) init.push_back(q.node); init.push_back(st.s); if(!inst[y]) init.push_back(y); init.push_back(y2); if(o>=0) init.push_back(o);
  vector<vector<int>> clus(2); auto pickc=[&](){ vector<int> u; int want[4]={0,3,4,4}; for(int bg=3;bg>=1;bg--){ vector<int> q; for(int x:sites) if(big[x]==bg&&!cl[x]&&inA(x)) q.push_back(x); sort(q.begin(),q.end(),[&](int s,int t){ return pile0[s]!=pile0[t]? (bg==1? pile0[s]<pile0[t]: pile0[s]>pile0[t]) : s<t; }); NEED((int)q.size()>=want[bg],"cluster sites"); for(int i=0;i<want[bg];i++) u.push_back(q[i]); } return u; };
  closeAdd(init); for(int j=0;j<2;j++){ clus[j]=pickc(); closeAdd(clus[j]); } auto clDry=cl;
  ll ps=0; for(auto&q:st.pl) if(truedeg(q.node)%2==0) ps+=numAt(q.end^flip,q.place); if(truedeg(st.s)%2==0) ps+=numAt(yEnd,m+p-sAt); if(!inst[y]&&truedeg(y)%2==0) ps+=numAt(yEnd,p); if(truedeg(y2)%2==0) ps+=numAt(1-yEnd,m);
  int helpEven=0; for(int j=0;j<2;j++) for(int i=8;i<11;i++) if(truedeg(clus[j][i])%2==0){ helpEven++; if(!getenv("CONTROL")) ps+=i-7; } // CONTROL: forget the helpers (B1)
  if(o<0) NEED(ps%2==0&&helpEven==0,"parity without o"); int oodd= ps&1;
  // ---------- placing
  auto tryPut=[&](int x,ll val){ if(val<0||val>N||uN[val]) return false; vector<ll> l; for(int z:st_[x]) if(num[z]>=0) l.push_back(llabs(num[z]-val)); sort(l.begin(),l.end()); for(size_t i=0;i<l.size();i++) if(uL[l[i]]||(i&&l[i]==l[i-1])) return false; setNum(x,val); for(ll q:l) setLen(q); return true; };
  auto put=[&](int x,ll val,const char*w){ if(!tryPut(x,val)) die(string("cannot place ")+w); };
  auto extra=[&](int x,int odd){ for(int t=0;t<20000;t++){ ll z= (4964+rnd(720))*FQ+rnd(FQ); z-=((z-r_)%4+4)%4; if(tryPut(x,N-z-odd)) return; } die("no place for a closed node"); };
  for(auto&q:st.pl) put(q.node,numAt(q.end^flip,q.place),"start"); put(st.s,numAt(yEnd,m+p-sAt),"s"); if(!inst[y]) put(y,numAt(yEnd,p),"y"); put(y2,numAt(1-yEnd,m),"y'"); if(o>=0) extra(o,oodd);
  fill(cl.begin(),cl.end(),0); fill(cn.begin(),cn.end(),0); for(int x:closeAdd(init)) extra(x,0);
  int ds[2]={DH,DL}; if(rnd(2)) swap(ds[0],ds[1]); map<pair<int,int>,int> gs[2]; // (high?, offset) -> site
  vector<vector<int>> help(4);
  for(int j=0;j<2;j++){ auto u=pickc(); NEED(u==clus[j],"clusters depend on numbers"); int d=0; static const int of[8][2]={{0,1},{0,-1},{1,1},{1,-1},{0,2},{0,-2},{1,2},{1,-2}};
    for(int tr=0;tr<2&&!d;tr++){ int dd=ds[tr]; if(!dd) continue; vector<int> done; bool ok=true; for(int i=0;i<8&&ok;i++){ ll val=(of[i][0]?b_:a_)+4*of[i][1]*dd; if(tryPut(u[i],val)) done.push_back(u[i]); else ok=false; } if(ok){ d=dd; ds[tr]=0; } else for(int x:done){ for(int z:st_[x]) if(num[z]>=0) uL[llabs(num[z]-num[x])]=0; uN[num[x]]=0; who[num[x]]=-1; num[x]=-1; } }
    if(!d){ printf("SKIP seed: no d free (two values only at this size)\n"); return 3; }
    for(int i=0;i<8;i++) gs[d==DH][{of[i][0],of[i][1]*d}]=u[i];
    for(int i=8;i<11;i++){ int k=i-7; bool ok=false; for(int t=0;t<5000&&!ok;t++){ ll P=(2060+rnd(300))*FQ; while(((P-a_)%4+4)%4!=k) P++; ok=tryPut(u[i],P); } NEED(ok,"helper"); help[k].push_back(u[i]); }
    for(int x:closeAdd(u)) extra(x,0); }
  NEED(cl==clDry,"closing depends on numbers");
  // step 2
  const int Lc=12; { vector<int> sz(n,0); vector<int> cut; for(int i=n-1;i>=0;i--){ int x=ord[i]; if(!inT[x]) continue; if(cl[x]) continue; int s=1; for(int z:st_[x]) if(z!=par[x]&&!(drop[par[x]]&&false)) { bool child=true; if(!cl[z]){ // child if deeper in ord
              child = sz[z]>0; if(child) s+=sz[z]; } } if(s>Lc){ cut.push_back(x); sz[x]=-1; } else sz[x]=s; }
    for(int x:cut) if(!cl[x]){ extra(x,0); for(int z:closeAdd({x})) extra(z,0); } }
  // components
  vector<int> comp(n,-1); vector<vector<int>> comps; auto mkc=[&](){ comps.clear(); fill(comp.begin(),comp.end(),-1); for(int x:nodes) if(!cl[x]&&comp[x]<0){ vector<int> q{x}; comp[x]=comps.size(); for(size_t i=0;i<q.size();i++) for(int z:st_[q[i]]) if(!cl[z]&&comp[z]<0){ comp[z]=comp[x]; q.push_back(z);} comps.push_back(q);} }; mkc();
  for(auto&q:comps) NEED((int)q.size()<=Lc,"component size");
  for(int x:nodes) if(!cl[x]){ int k=0; for(int z:st_[x]) k+=cl[z]; NEED(k<=1,"closed set"); }
  // step 3
  vector<pair<int,ll>> spots; // end, place
  vector<vector<ll>> sup(20); auto sc=[&](int lg,ll lo1,ll hi1,int k){ for(int i=0;i<k;i++){ ll P=lo1+(hi1-lo1)*(2*i+1)/(2*k)+rnd(8); P-=((P-a_)%4+4)%4; sup[lg].push_back(P); spots.push_back({0,P}); } };
  sc(10+LQ,138*FQ,166*FQ,2); sc(11+LQ,598*FQ,632*FQ,3); sc(12+LQ,1196*FQ,1262*FQ,3); sc(13+LQ,2384*FQ,2480*FQ,4); sc(14+LQ,4760*FQ,5060*FQ,4);
  vector<int> dl(2*MU+1,-1),dh(2*MU+1,-1); for(int i=-MU;i<=MU;i++){ spots.push_back({0,a_+4*i}); spots.push_back({1,a_+r_-4*i}); }
  map<ll,int> supAt; vector<int> newc; { vector<int> q; for(auto&C:comps){ int bx=-1; for(int x:C) if(big[x]==1&&inA(x)&&pile0[x]>100000) bx=x; if(bx>=0) q.push_back(bx);} NEED(q.size()>=spots.size(),"components with a large pile"); shuffle(q.begin(),q.end(),rg); shuffle(spots.begin(),spots.end(),rg);
    for(auto&s:spots){ bool ok=false; for(size_t i=0;i<q.size()&&!ok;i++) if(q[i]>=0&&tryPut(q[i],numAt(s.first,s.second))){ ok=true; int x=q[i]; q[i]=-1; newc.push_back(x); ll c=s.first? numAt(1,s.second)-b_: s.second-a_; if(llabs(c)<=4*MU&&c%4==0){ (s.first?dh:dl)[c/4+MU]=x; } else supAt[s.second]=x; } if(!ok){ printf("SKIP seed: a fixed place collides with every component left\n"); return 3; } }
    for(int x:newc) for(int z:closeAdd({x})) extra(z,0); }
  // 5.1 leaves of the longest lengths
  int ylow= yEnd==0? y:y2, yhigh= yEnd==1? y:y2; ll payF=0;
  for(ll j=st.D;j<3*T/2;j++){ if(uL[N-j]) continue; int par_; if(j<64) par_=y; else { int lg=63-__builtin_clzll(j); ll sg=1ll<<lg; if(2*j>=3*sg) par_=yhigh; else if(lg<10+LQ) par_=ylow; else { auto&v_=sup[lg]; int k=v_.size(); int i=(j-sg)*k/(sg/2); par_=supAt[v_[k-1-i]]; } }
    ll P=num[par_]; if(P<N/2) leaf(par_,N-(j-P)); else leaf(par_,j-(N-P)); payF++; }
  for(ll j=0;j<3*T/2;j++) NEED(j==0? uL[N]: uL[N-j],"end output missing"); 
  for(int x:nodes) if(cl[x]){ ll P=min(num[x],N-num[x]); NEED(P<= a_+R,"closed node beyond the ends"); }
  for(ll l=R+1;l<=Q_-R-1;l++) if(uL[l]) die("length beyond the ends");
  // ---------- 5.4 tasks
  mkc(); struct Task{int type; ll j;}; vector<Task> tk; for(ll j=-a_;j<=R;j++) if(!uN[a_+j]) tk.push_back({0,j}); for(ll j=-a_-r_;j<=R;j++) if(!uN[b_-j]) tk.push_back({1,j}); for(ll j=1;j<=R;j++) if(!uL[j]) tk.push_back({2,j});
  shuffle(tk.begin(),tk.end(),rg); vector<int> task(n,-1); { vector<int> q; for(int x:sites) if(!cl[x]&&pl[x]>0) q.push_back(x); stable_sort(q.begin(),q.end(),[&](int s,int t){ return pl[s]%2>pl[t]%2; }); printf("tasks %zu, sites outside %zu, h %d, N %lld\n",tk.size(),q.size(),h,N); NEED(q.size()>=tk.size(),"too few sites for the tasks"); for(size_t i=0;i<tk.size();i++) task[q[i]]=i;
    int df=0; for(size_t i=0;i<q.size();i++) df+= i<tk.size()? pl[q[i]]%2==0: -(pl[q[i]]%2); int tries=argc>4?atoi(argv[4]):0; if(abs(df)>20&&tries<4){ printf("again with %d odd piles\n",nodd+df); fflush(stdout); string a=to_string(nodd+df),b=to_string(tries+1); execl("/proc/self/exe",argv[0],argv[1],var.c_str(),a.c_str(),b.c_str(),(char*)0); } }
  auto coord=[&](int x){ return num[x]<N/2? num[x]-a_: num[x]-b_; }; auto isHigh=[&](int x){ return num[x]>=N/2; }; auto md=[](ll q){ return (int)((q%4+4)%4); };
  vector<int> loose; for(int x:nodes) if(cl[x]&&md(coord(x))) loose.push_back(x);
  { set<int> ok(init.begin(),init.end()); for(int k=1;k<4;k++) for(int x:help[k]) ok.insert(x); for(int x:loose) NEED(ok.count(x),"unexpected loose node"); }
  set<int> k1(help[1].begin(),help[1].end()); vector<ll> left(n,0); for(int x:loose) left[x]=pl[x];
  struct One{ int site,e,side; }; vector<One> ones; ll De[4]={0,0,0,0},nin=0,nout=0;
  auto one=[&](int x,int e,int side){ ones.push_back({x,e,side}); left[x]--; ll c=coord(x); De[e]++; De[md(side? e+c: e-c)]--; nin++; nout++; };
  for(int x:loose) if(!k1.count(x)&&isS[x]&&left[x]%2) one(x,0,rnd(2));
  for(int x:nodes) if(!cl[x]){ De[0]++; nin++; for(int z:st_[x]) if(cl[z]){ De[md(coord(z))]--; nout++; } else if(z<x){ De[0]--; nout++; } if(task[x]>=0){ auto t=tk[task[x]]; if(t.type==2){ De[md(t.j)]++; nin++; } else { De[md(t.type==0? t.j:-t.j)]--; nout++; } } }
  NEED(nin==nout,"inputs and outputs beyond the ends differ: "+to_string(nin)+" "+to_string(nout)); NEED(De[0]+De[1]+De[2]+De[3]==0,"sum D");
  // 5.5 conversions
  ll nconv=0; size_t rr=0; auto conv=[&](int e,int side){ one(help[1][rr++%help[1].size()],e,side); nconv++; }; ll D0[4]; memcpy(D0,De,sizeof D0);
  while(De[0]||De[1]||De[2]||De[3]){ int k=0; while(De[k]<=0) k++; int i=-1; for(int s:{1,3,2}) if(De[(k+s)%4]<0){ i=s; break; } if(i==3) conv((k+3)%4,1); else conv((k+1)%4,0); }
  ll sumk=0; for(int x:help[1]) sumk+=left[x]; NEED(sumk%2==0,"PARITY of 5.5 fails"); { vector<int> od; for(int x:help[1]) if(left[x]%2) od.push_back(x); NEED(od.size()%2==0,"odd"); for(size_t i=0;i+1<od.size();i+=2){ one(od[i],0,0); one(od[i+1],3,1); } }
  for(int k=0;k<4;k++) NEED(De[k]==0,"D not 0"); for(int x:loose) NEED(left[x]%2==0,"loose pile odd");
  // ---------- 5.6 heights (greedy instead of random), placing
  const int CE=16384, CC=2048; vector<vector<int>> pot(4,vector<int>(CE,0));
  struct Dm{ int e,s,kind; ll off; }; // kind 0: z, 1: 1-z, 2: |1-2z|
  vector<double> dn(4*256,0); const double cp=.6*W/256; // no height may be overfull (the page has room 1:60 for that)
  auto cellOf=[&](const Dm&d,double z){ double f= d.kind==0?z: d.kind==1?1-z: fabs(1-2*z); return max(0,min(CE-1,(int)((f+d.off/(4.0*W))*CE))); };
  vector<vector<ll>> pre(4,vector<ll>(CC,0)),suf=pre; // outputs and inputs up to a height (prefix sums on a grid), and their suffix sums; the sum of squares is made small
  double f0=2.1*R/(4.0*W); auto choose=[&](const vector<Dm>&ds){ double bz=-1; double bc=1e300; for(int t=0;t<120;t++){ double z; do z=f0+(1-2*f0)*(rnd(1<<30)+.5)/(1<<30); while(fabs(1-2*z)<1.9*R/(4.0*W)+.001); double cst=0; static vector<int> cc; cc.clear(); for(auto&d:ds) { int q=cellOf(d,z); cc.push_back(q/(CE/CC)); double w=dn[(d.s>0?0:1)*256+q/(CE/256)]; if(w>cp) cst+=1e5*(w-cp); } for(size_t i=0;i<ds.size();i++){ cst+=2.0*ds[i].s*suf[ds[i].e][cc[i]]; for(size_t k=0;k<ds.size();k++) if(ds[k].e==ds[i].e) cst+=ds[i].s*ds[k].s*(CC-max(cc[i],cc[k])); } if(cst<bc){bc=cst;bz=z;} } return bz; };
  auto book=[&](const vector<Dm>&ds,double z,int sg){ for(auto&d:ds){ int c=cellOf(d,z); pot[d.e][c]+=sg*d.s; if(d.e==0) dn[(d.s>0?0:1)*256+c/(CE/256)]+=sg; for(int q=c/(CE/CC);q<CC;q++) pre[d.e][q]+=sg*d.s; ll t=0; for(int q=CC-1;q>=0;q--) suf[d.e][q]=t+=pre[d.e][q]; } }; // all heights are chosen, and improved in sweeps, before anything is placed
  auto dchk=[&](ll j){ NEED(j>R&&j<I,"demand outside (R, I)"); };
  auto placeT=[&](int x,double f){ ll t0=(ll)(f*W); for(ll k=0;k<20000;k++){ ll t=t0+((k&1)?-(k+1)/2:k/2); if(t<=R/2||4*t+R>=I) continue; ll v_=b_-4*t; if(uN[v_]) continue; ll ln=-1,ll_=-1; if(task[x]>=0){ auto q=tk[task[x]]; if(q.type==0) ln=a_+q.j; else if(q.type==1) ln=b_-q.j; else ln=v_-q.j; ll_=llabs(v_-ln); if(uN[ln]||uL[ll_]) continue; } bool bad=false; vector<ll> L; for(int z:st_[x]) if(num[z]>=0){ ll l=llabs(v_-num[z]); if(uL[l]||l==ll_) bad=true; for(ll q:L) bad|=q==l; L.push_back(l);} if(bad) continue;
      setNum(x,v_); dchk(4*t); for(ll l:L){ setLen(l); dchk(min(l,Q_-l)); } if(ln>=0){ leaf(x,ln); bool in2=tk[task[x]].type==2; ll jj=in2? b_-ln: min(ll_,Q_-ll_); dchk(jj); } return; } die("no height free"); };
  vector<int> itm; for(size_t i=0;i<comps.size()+ones.size();i++) itm.push_back(i); shuffle(itm.begin(),itm.end(),rg);
  auto dms=[&](int it){ vector<Dm> dd; if(it<(int)comps.size()){ auto&C=comps[it]; int c0=colr[C[0]]; for(int x:C){ int k=colr[x]!=c0; dd.push_back({0,1,k,0}); for(int z:st_[x]) if(cl[z]) dd.push_back({md(coord(z)),-1,k,coord(z)}); else if(z<x) dd.push_back({0,-1,2,0}); if(task[x]>=0){ auto t=tk[task[x]]; if(t.type==2) dd.push_back({md(t.j),1,k,t.j}); else dd.push_back({md(t.type==0?t.j:-t.j),-1,k,t.type==0?t.j:-t.j}); } } }
    else { auto&O=ones[it-comps.size()]; ll c=coord(O.site); dd.push_back({O.e,1,0,0}); dd.push_back({md(O.side?O.e+c:O.e-c),-1,0,O.side?c:-c}); } return dd; };
  vector<double> zs(itm.size()); for(int sw=0;sw<16;sw++) for(int it:itm){ auto dd=dms(it); if(sw) book(dd,zs[it],-1); zs[it]=choose(dd); book(dd,zs[it],1); }
  for(int it:itm){ double z=zs[it]; if(it<(int)comps.size()){ auto&C=comps[it]; int c0=colr[C[0]]; for(int x:C) placeT(x,colr[x]!=c0?1-z:z); }
    else { auto&O=ones[it-comps.size()]; ll j0=(ll)(4*z*W); j0=j0/4*4+O.e; bool ok=false; for(ll k=0;k<20000&&!ok;k++){ ll j=j0+4*((k&1)?-(k+1)/2:k/2); if(j<=2*R||j+R>=I) continue; ll v_=inNum(O.side,j); ll l=llabs(v_-num[O.site]); if(uN[v_]||uL[l]) continue; leaf(O.site,v_); dchk(min(l,Q_-l)); ok=true; } NEED(ok,"single leaf"); } }
  for(int x:nodes) NEED(num[x]>=0,"node without number");
  // ---------- 5.7 reverse matching
  map<int,ll> donU; int maxd=0; auto byParent=[&](map<pair<int,int>,int>*grp,int sI,ll j,int sO,ll l){ ll d= sI==0? j-l: l-j; NEED(d%4==0,"remainder changes"); d/=4; int hi= sI!=sO; int x; if(grp){ auto it=grp->find({hi,(int)d}); NEED(it!=grp->end(),"no group site for this offset"); x=it->second; } else { NEED(llabs(d)<=MU,"donor offset "+to_string(d)); x=(hi?dh:dl)[d+MU]; donU[x]++; maxd=max(maxd,(int)llabs(d)); } leaf(x,inNum(sI,j)); NEED(uL[outLen(sO,l)],"rule (4)"); };
  typedef pair<ll,int> E_; 
  auto revBlock=[&](const vector<E_>&A,const vector<E_>&B){ NEED(A.size()==B.size(),"block sizes"); size_t k=A.size(); for(size_t i=0;i<k;i++) byParent(nullptr,A[i].second,A[i].first,B[k-1-i].second,B[k-1-i].first); };
  for(int e=0;e<4;e++){ vector<E_> A,B; for(ll j=R+1;j<I;j++) if(md(j)==e) for(int s=0;s<2;s++){ if(!uN[inNum(s,j)]) A.push_back({j,s}); if(!uL[outLen(s,j)]) B.push_back({j,s}); } NEED(A.size()==B.size(),"5.7 counts"); const size_t bl=2; for(size_t i=0;i<A.size();i+=bl){ size_t k=min(A.size(),i+bl); revBlock(vector<E_>(A.begin()+i,A.begin()+k),vector<E_>(B.begin()+i,B.begin()+k)); } }
  for(ll j=-a_-r_;j<I;j++) NEED((j<-a_||uN[a_+j])&&uN[b_-j],"input left below I"); for(ll j=1;j<I;j++) NEED(uL[j]&&uL[Q_-j],"output left below I"); for(ll l=Q_;l<=N;l++) NEED(uL[l],"long output left");
  for(ll j=I;j<=Q_-I;j++) NEED(!uN[a_+j]&&!uL[j],"something used inside"); int md1=maxd; printf("Lemma 3W done: D = %lld %lld %lld %lld, conversions %lld, single leaves %zu, largest donor offset %d\n",D0[0],D0[1],D0[2],D0[3],nconv,ones.size(),maxd);
  for(int x:loose) NEED(pl[x]%2==0,"loose odd after 3W");
  // ---------- section 6
  ll M1=Z+S; NEED(3*M1<Q_,"tree too small for Z"); vector<uint8_t> bad_(M1+2,0); // used or forbidden depth
  struct Tr{ ll v; int e,g; int hole; }; vector<Tr> tr; vector<uint8_t> cov(M1+2,0); ll vth=(I+Z)/8; vth-=vth%3; int dd_[2]={DL,DH};
  for(int e=0;e<4;e++) for(ll v3=I/4;4*v3+e<=Z;v3++) if(v3%3==0&&4*v3+e>=I){ int g=v3>=vth; tr.push_back({v3,e,g,-1}); for(int k=0;k<3;k++){ ll j=4*(v3+k*dd_[g])+e; NEED(j<=M1&&!cov[j],"triples overlap"); cov[j]=1; } }
  map<ll,int> first; for(size_t i=0;i<tr.size();i++) first[4*tr[i].v+tr[i].e]=i; int nh=0,nf=0; const ll mar=S/2; vector<vector<int>> diffs(4);
  for(ll j=I+mar;j<=M1-S-mar;j++) if(!cov[j]){ nh++; int e=md(j); bool ok=false; for(int k=1;k<=MU&&!ok;k++){ auto it=first.find(j+4*k); if(it==first.end()||tr[it->second].hole>=0||find(diffs[e].begin(),diffs[e].end(),k)!=diffs[e].end()) continue; ok=true; auto&t=tr[it->second]; t.hole=k; diffs[e].push_back(k); bad_[j]=1; cov[j]=1; for(int q=0;q<3;q++) bad_[4*(t.v+q*dd_[t.g])+e]=1; nf+=4; } NEED(ok,"no triple for a hole"); }
  NEED(nh>0,"no holes?");
  // putting back
  ll back=0, hl=0; auto free_=[&](vector<ll> c,ll lo_=0){ for(size_t i=0;i<c.size();i++){ ll q=llabs(c[i]); if(q<max(I,lo_)||q>Z||bad_[q]) return false; for(size_t k=0;k<i;k++) if(llabs(c[k])==q) return false; } return true; };
  auto real=[&](ll c){ return c>0? a_+c: b_+c; };
  vector<char> pathKid(n,0); // next node of a path of three is already placed
  auto kids=[&](int x){ vector<int> q; for(int z:adj[x]) if(z!=par[x]&&num[z]<0&&!drop[z]) q.push_back(z); return q; };
  // has a downward path of three edges from x through an unplaced child?
  auto deep=[&](const vector<int>&q){ for(int z:q) if(ht[z]>=2) return z; return -1; };
  vector<vector<ll>> resv(n); // reserved p/2, p/4
  auto needs=[&](const vector<int>&rem,ll q,vector<ll>&extra_){ // rem: children still to come at the new node with coordinate q
    extra_.clear(); if(rem.size()%2==0||deep(rem)>=0) return true; if(q%4) return false; extra_.push_back(q/2); bool any4=false; for(int z:rem) any4|= (adj[z].size()-1)%2==1; if(any4) extra_.push_back(q/4); return true; };
  // choose x with all forms (coordinates as functions of x) good; nodes get coordinates; leaves[] get extra coordinates
  auto commit=[&](int x,int parent,ll c,bool edge){ setNum(x,real(c)); bad_[llabs(c)]=1; if(edge) setLen(llabs(num[x]-num[parent])); back++; };
  auto remOf=[&](int x,int except){ vector<int> q; for(int z:adj[x]) if(z!=par[x]&&z!=except&&num[z]<0&&!drop[z]) q.push_back(z); return q; };
  auto attempt=[&](function<void(ll,vector<pair<int,ll>>&,vector<ll>&)> form,int sgn,ll hi,map<int,int> except,vector<pair<int,ll>>&res,vector<ll>&resx){ for(int t=0;t<40000;t++){ ll x=I+rnd(hi-I); x-=x%4; if(sgn==0) x*= rnd(2)?1:-1; else x*=sgn; res.clear(); resx.clear(); form(x,res,resx); vector<ll> all=resx; for(auto&q:res) all.push_back(q.second); vector<ll> ex; bool ok=true; vector<pair<int,vector<ll>>> rs; for(auto&q:res){ int ecp= except.count(q.first)?except[q.first]:-1; if(!needs(remOf(q.first,ecp),q.second,ex)) { ok=false; break; } rs.push_back({q.first,ex}); for(ll w:ex) all.push_back(w);} if(ok&&free_(all)){ for(auto&q:rs) { resv[q.first]=q.second; for(ll w:q.second) bad_[llabs(w)]=1; } return; } } die("no parameter x"); };
  queue<pair<int,ll>> qu; vector<char> lset(n,0); for(int x:loose) lset[x]=1;
  // shortened edges
  for(auto&e:sh){ ll l0=llabs(num[e.u1]-num[e.u2]); int k=e.mid.size()/12; ll A=coord(e.u1),B=coord(e.u2); NEED(isHigh(e.u1)&&isHigh(e.u2)&&A%4==0&&B%4==0&&A&&B,"shortened edge"); NEED(A<0&&B<0,"signs"); int pa=e.u1,pb=e.u2; uL[l0]=0;
    for(int q=0;q<k;q++){ vector<int> u(e.mid.begin()+6*q,e.mid.begin()+6*q+6), w(e.mid.end()-6*q-6,e.mid.end()-6*q); reverse(w.begin(),w.end()); vector<pair<int,ll>> rs; vector<ll> rx; attempt([&](ll s,vector<pair<int,ll>>&R_,vector<ll>&){ ll c1[6]={s,A-s,A-2*s,7*s,A-9*s,A-16*s}, c2[6]={3*s,B-3*s,B-6*s,5*s,B-11*s,B-16*s}; for(int i=0;i<6;i++){ R_.push_back({u[i],c1[i]}); R_.push_back({w[i],c2[i]}); } },A<0?-1:1,Z/17,{},rs,rx);
      for(auto&t:rs) commit(t.first,-1,t.second,false); for(int i=0;i<6;i++){ setLen(llabs(num[u[i]]-num[i?u[i-1]:pa])); setLen(llabs(num[w[i]]-num[i?w[i-1]:pb])); } for(auto&t:rs) qu.push(t); pa=u[5]; pb=w[5]; for(auto&t:rs){ if(t.first==u[5]) A=t.second; if(t.first==w[5]) B=t.second; } }
    NEED(llabs(num[pa]-num[pb])==l0,"shortened length"); setLen(l0); }
  for(int x:nodes) if(kids(x).size()) qu.push({x,coord(x)});
  auto giveH=[&](int x,ll q){ leaf(x,real(q)); bad_[llabs(q)]=1; hl++; };
  while(!qu.empty()){ auto [x,q]=qu.front(); qu.pop(); auto K=kids(x); if(K.empty()) continue; bool old=llabs(q)<I; vector<pair<int,ll>> rs; vector<ll> rx; 
    auto fin=[&](){ for(auto&t:rs) if(adj[t.first].size()>1) qu.push(t); };
    if(q==0){ for(int z:K){ attempt([&](ll s,vector<pair<int,ll>>&R_,vector<ll>&){ R_.push_back({z,s}); },0,Z,{},rs,rx); commit(z,x,rs[0].second,true); fin(); } continue; }
    if(old&&lset[x]){ NEED(K.size()%2==0,"odd number of children at a loose node"); stable_sort(K.begin(),K.end(),[&](int s,int t){ return (adj[s].size()>1)>(adj[t].size()>1); });
      for(size_t i=0;i<K.size();i+=2){ int u=K[i],w=K[i+1]; if(adj[w].size()>1){ int hp=-1; for(int t:help[md(q)]) if(t!=x&&pl[t]>=2) hp=t; NEED(hp>=0,"no helper"); ll eta=coord(hp); NEED(!isHigh(hp)&&eta!=q&&eta!=-q,"helper coordinate"); attempt([&](ll s,vector<pair<int,ll>>&R_,vector<ll>&X){ R_.push_back({u,s}); R_.push_back({w,q-eta-s}); X.push_back(q-s); X.push_back(eta+s); },0,Z,{},rs,rx); for(auto&t:rs){ NEED(t.second%4==0,"branch not 0 mod 4"); commit(t.first,x,t.second,true);} giveH(hp,rx[0]); giveH(hp,rx[1]); fin(); }
        else { attempt([&](ll s,vector<pair<int,ll>>&R_,vector<ll>&){ R_.push_back({u,s}); R_.push_back({w,q-s}); },0,Z,{},rs,rx); for(auto&t:rs) commit(t.first,x,t.second,true); fin(); } } continue; }
    NEED(q%4==0||(!old),"remainder");
    if(K.size()%2){ int z=deep(K); if(z>=0){ int z2=-1; for(int t:kids(z)) if(ht[t]>=1) z2=t; int z3=kids(z2)[0]; attempt([&](ll s,vector<pair<int,ll>>&R_,vector<ll>&){ R_.push_back({z,s}); R_.push_back({z2,q-s}); R_.push_back({z3,q-2*s}); },0,Z*49/100,{{z,z2},{z2,z3}},rs,rx); commit(z,x,rs[0].second,true); commit(z2,z,rs[1].second,true); commit(z3,z2,rs[2].second,true); fin(); K=kids(x); }
      else { NEED(!old,"half at an old node"); NEED(resv[x].size()>0&&resv[x][0]==q/2,"half not reserved"); int z=-1; for(int t:K) if(remOf(t,-1).size()%2==1) z=t; if(z<0) z=K[rnd(K.size())]; vector<int> Kz=kids(z); for(int t:Kz) NEED(adj[t].size()==1,"height"); commit(z,x,q/2,true); if(Kz.size()%2){ NEED(resv[x].size()>1,"quarter"); commit(Kz.back(),z,q/4,true); Kz.pop_back(); } for(size_t i=0;i<Kz.size();i+=2){ attempt([&](ll s,vector<pair<int,ll>>&R_,vector<ll>&){ R_.push_back({Kz[i],s}); R_.push_back({Kz[i+1],q/2-s}); },0,Z/2,{},rs,rx); for(auto&t:rs) commit(t.first,z,t.second,true); } K=kids(x); } }
    for(size_t i=0;i<K.size();i+=2){ attempt([&](ll s,vector<pair<int,ll>>&R_,vector<ll>&){ R_.push_back({K[i],s}); R_.push_back({K[i+1],q-s}); },0,Z,{},rs,rx); for(auto&t:rs) commit(t.first,x,t.second,true); fin(); } }
  for(int x=0;x<n;x++) NEED(num[x]>=0,"a node was not put back"); for(int x=0;x<n;x++) if(truedeg(x)>1&&num[x]%2) NEED(lset[x],"a non-leaf on an odd number that is not loose");
  for(ll j=I;j<=M1;j++) NEED((uN[a_+j]+uN[b_-j])==(uL[j]+uL[Q_-j]),"depth not balanced");
  for(int x:loose) NEED(pl[x]%2==0,"loose odd after 4W");
  // schedule
  for(auto&t:tr){ auto*g=&gs[t.g]; int d=dd_[t.g]; if(t.hole>=0){ ll x=4*t.v+t.e, yy=x-4*t.hole; for(int s=0;s<2;s++){ byParent(nullptr,s,yy,s,x); byParent(nullptr,s,x,s,yy); byParent(g,s,x+4*d,s,x+8*d); byParent(g,s,x+8*d,s,x+4*d);} continue; }
    vector<E_> A,B; int M=0; for(int k=0;k<3;k++){ ll j=4*(t.v+k*d)+t.e; int c0=0; int f=rnd(2); for(int s=0;s<2;s++) if(!uN[inNum(s^f,j)]){ A.push_back({j,s^f}); c0++; } f=rnd(2); for(int s=0;s<2;s++) if(!uL[outLen(s^f,j)]) B.push_back({j,s^f}); M=max(M,c0);} int k=A.size(); NEED(k==(int)B.size(),"triple"); for(int i=0;i<k;i++) byParent(g,A[i].second,A[i].first,B[(i+M)%k].second,B[(i+M)%k].first); }
  auto interval=[&](ll lo_,ll hi_,int only,int outflip){ // within [lo,hi], each remainder, intervals of mu+1; only = -1 both sides together, else one side; outflip: outputs of the other name
    for(int e=0;e<4;e++){ ll j0=lo_+((e-lo_)%4+4)%4; for(ll s=j0;s<=hi_;s+=4*(MU+1)) for(int sd=0;sd<(only<0?1:2);sd++){ vector<E_> A,B; for(ll j=s;j<s+4*(MU+1)&&j<=hi_;j+=4) for(int q=0;q<2;q++) if(only<0||q==sd){ if(!uN[inNum(q,j)]) A.push_back({j,q}); if(!uL[outLen(q^outflip,j)]) B.push_back({j,q^outflip}); } if(A.size()||B.size()) revBlock(A,B); } } };
  interval(I,I+2*S,-1,0); interval(M1-2*S,M1,-1,0);
  for(ll j=I;j<=M1;j++) NEED(uN[a_+j]&&uN[b_-j]&&uL[j]&&uL[Q_-j],"left in [I, M1] at "+to_string(j-I)+" of "+to_string(M1-I));
  printf("section 6 done: %lld nodes put back, %lld helper leaves, %d holes, %zu shortened edges\n",back,hl,nh,sh.size());
  // ---------- section 7: loose piles. Hall's method
  auto hall=[&](const vector<ll>&c){ ll P=c.size(),Md=P+1; vector<ll> head(Md,-1),arr(Md,-1),ownH(Md,0),res(P); auto mo=[&](ll q){ return (q%Md+Md)%Md; }; set<ll> dummy; vector<char> hd(Md,0); ll fu=0,fv=1; // two free heads kept throughout
    if(P==0) return res; vector<ll> tail(Md,-1); 
    // arrow m: tail i, head i - c_m. free heads: fu, fv at the start (no arrows yet); after each insertion find a new free head
    ll scan=0; for(ll m=0;m<P;m++){ ll u=fu,v_=fv,cur=m; for(ll st2=0;;st2++){ NEED(st2<=Md,"Hall does not end"); ll x=mo(u+c[cur]); ll old_=arr[x]; if(old_<0){ arr[x]=cur; hd[u]=1; // head u now used; v_ remains free
            fv=v_; break; } ll w=mo(x-c[old_]); arr[x]=cur; hd[u]=1; hd[w]=0; cur=old_; u=v_; v_=w; }
        if(m+1<P){ while(scan<Md&&(hd[scan]||scan==fv)) scan++; if(scan==Md){ scan=0; while(hd[scan]||scan==fv) scan++; } fu=scan; } }
    for(ll x=0;x<Md;x++) if(arr[x]>=0) res[arr[x]]=x; set<ll> hh; vector<char> sh_(Md,0); for(ll m=0;m<P;m++){ ll w=mo(res[m]-c[m]); NEED(!sh_[w],"heads"); sh_[w]=1; } return res; };
  ll pos=M1+1; for(int hi=1;hi>=0;hi--){ vector<ll> c; vector<int> own; ll cm=0; for(int x:loose) if(isS[x]&&isHigh(x)==(hi==1)){ NEED(pl[x]%2==0,"odd"); for(ll k=0;k<pl[x]/2;k++){ c.push_back(coord(x)); own.push_back(x);} if(pl[x]) cm=max(cm,llabs(coord(x))); } auto tl=hall(c); ll P=c.size(); ll be=pos+P+2*cm; NEED(2*be<Q_,"block does not fit"); for(ll k=0;k<P;k++){ ll i=tl[k]+pos+cm,j=i-c[k]; leaf(own[k],inNum(0,i)); leaf(own[k],inNum(1,j)); } interval(pos,be,1,hi?0:1); for(ll j=pos;j<=be;j++) NEED(uN[a_+j]&&uN[b_-j]&&uL[j]&&uL[Q_-j],"loose block"); printf("  %s loose sites: %lld pairs\n",hi?"high":"low",P); pos=be+1; }
  for(int x:loose) NEED(pl[x]==0,"loose left");
  // ---------- F's Lemma 6
  ll Mp=pos; ll lf=0,so=0,nhigh=0; for(int x:sites) if(pl[x]){ ll c=coord(x); NEED(c%4==0,"parent"); lf+=pl[x]; so+=(c/4)*pl[x]; if(isHigh(x)) nhigh+=pl[x]; } NEED(lf==Q_-2*Mp+1,"leaf count"); ll mainD=Q_/2-Mp;
  leaf(so&1? dh[MU+1]: dl[MU],a_+Q_/2+2); if(so&1) nhigh--; if(nhigh&1) { leaf(dh[MU],a_+Q_/2); } else leaf(dl[MU],a_+Q_/2); leaf(dl[MU],a_+Q_/2-2); NEED(uL[Q_/2]&&uL[Q_/2+2]&&uL[Q_/2-2],"three leaves");
  vector<vector<ll>> cd(4); for(ll j=Mp;j<Q_/2;j++) if(j!=Q_/2-2) cd[md(j)].push_back(j); for(auto&q:cd) for(size_t i=1;i<q.size();i++) NEED(q[i]==q[i-1]+4,"class run");
  struct Pa{ int x,hi; ll d; }; vector<Pa> pa; for(int x:sites) if(pl[x]) pa.push_back({x,isHigh(x),coord(x)/4}); vector<vector<ll>> al(4,vector<ll>(pa.size(),0)); vector<ll> rem(pa.size()); ll cap[4]; for(int k=0;k<4;k++) cap[k]=2*cd[k].size();
  vector<ll> dmin(4,0); for(size_t i=0;i<pa.size();i++){ rem[i]=pl[pa[i].x]; if(rem[i]&1){ al[0][i]++; rem[i]--; cap[0]--; } }
  ll Wm=0,outl=0,sing=0; for(size_t i=0;i<pa.size();i++) if(llabs(pa[i].d)>MU){ Wm=max(Wm,llabs(pa[i].d)); outl+=rem[i]; sing+=al[0][i]; }
  int k_=0; for(size_t i=0;i<pa.size();i++) if(llabs(pa[i].d)>MU) while(rem[i]){ al[k_][i]+=2; rem[i]-=2; cap[k_]-=2; k_=(k_+1)%4; }
  ll F_=1e18; for(size_t i=0;i<pa.size();i++) if(llabs(pa[i].d)<=MU) F_=min(F_,rem[i]/4); F_-=F_%2; printf("  Lemma 6: %zu parents, offsets to %lld, %lld leaves at far parents, %lld single; class size %zu; F = %lld\n",pa.size(),Wm,outl,sing,cd[0].size(),F_);
  const ll F1=F_*7/10/2*2, F0=min(4*F_-3*F1,(cap[0]/(2*(2*MU+1))-4)/2*2); for(int k=0;k<4;k++){ ll Fk=k?F1:F0; for(size_t i=0;i<pa.size();i++) if(llabs(pa[i].d)<=MU){ al[k][i]+=Fk; rem[i]-=Fk; cap[k]-=Fk; } NEED(cap[k]>=0&&cap[k]%2==0,"class too small"); } for(int k=0;k<4;k++) for(size_t i=0;i<pa.size()&&cap[k];i++){ ll q=min(rem[i],cap[k]); al[k][i]+=q; rem[i]-=q; cap[k]-=q; } for(int k=0;k<4;k++) NEED(cap[k]==0,"allotment");
  for(int k=0;k<4;k++){ auto&J=cd[k]; ll len=J.size(); map<int,ll> al_; for(size_t i=0;i<pa.size();i++) al_[pa[i].x]=al[k][i]; auto dep=[&](ll i){ NEED(i>=0&&i<len,"index out of class"); return J[i]; };
    auto lf_=[&](int x,int s,ll i){ NEED(al_[x]>0,"allotment of a donor used up"); al_[x]--; leaf(x,inNum(s,dep(i))); };
    ll ps_=0; for(int hi=1;hi>=0;hi--){ vector<ll> c; vector<int> own; ll wm=0; vector<pair<int,ll>> sg; for(size_t i=0;i<pa.size();i++) if(llabs(pa[i].d)>MU){ if(pa[i].hi==hi){ for(ll q=0;q<al_[pa[i].x]/2;q++){ c.push_back(pa[i].d); own.push_back(pa[i].x);} } else if(al_[pa[i].x]%2) sg.push_back({pa[i].x,pa[i].d}); wm=max(wm,llabs(pa[i].d)); }
      auto tl=hall(c); ll P=c.size(); for(ll q=0;q<P;q++){ ll i=tl[q]+ps_+wm; lf_(own[q],0,i); lf_(own[q],1,i-c[q]); } ll pe=ps_+P+2*wm+1; 
      // now donors: low in the first block, high in the second; outputs renamed in the second
      auto&don= hi? dl: dh; int of= hi?0:1; auto dstep=[&](int s,ll i,ll l){ ll d= s==0? i-l: l-i; NEED(llabs(d)<=MU,"step"); lf_(don[d+MU],s,i); NEED(uL[outLen(s^of,dep(l))],"step rule"); };
      if(sg.size()){ int tn=0; ll reg=wm*(1+(sg.size()+9)/10)+200; for(auto&t:sg){ ll d=t.second; vector<ll> seq{0,-d}; ll k1_=1+(tn++%(MU/2)), lf1=llabs(d), cur=-d; for(int q=0;lf1>0;q++){ ll g=min(lf1,lf1<=MU?lf1:(q&1)?MU+1-k1_:k1_); lf1-=g; cur+= d>0? g: -g; if(cur!=0) seq.push_back(cur); } /* steps k, mu+1-k in turn: cycles of different k and remainder do not meet */ bool ok=false; for(int tt=0;tt<200000&&!ok;tt++){ ll sf=pe+(d>0?d:0)+rnd(reg-llabs(d)); ok=true; for(ll q:seq) if(uN[inNum(0,dep(sf+q))]){ ok=false; break; } if(!ok) continue; lf_(t.first,0,sf); NEED(uL[outLen(of,dep(sf-d))],"single"); for(size_t q=1;q<seq.size();q++) dstep(0,sf+seq[q],sf+(q+1<seq.size()?seq[q+1]:0)); } NEED(ok,"no room for a cycle"); } pe+=reg; }
      for(int s=0;s<2;s++) for(ll b=ps_,il=MU+1;b<pe;b+=il,il=2*MU+1-il){ vector<ll> A,B; for(ll i=b;i<min(pe,b+il);i++){ if(!uN[inNum(s,dep(i))]) A.push_back(i); if(!uL[outLen(s^of,dep(i))]) B.push_back(i);} NEED(A==B,"side lists differ"); for(size_t q=0;q<A.size();q++) dstep(s,A[q],B[A.size()-1-q]); }
      ps_=pe; }
    // walk
    const int D=2*MU+1; vector<ll> A(D),B(D); ll sA=0,sB=0,sm=0; for(int i=0;i<D;i++){ A[i]=al_[dl[i]]; B[i]=al_[dh[i]]; NEED(A[i]>=10&&B[i]>=10,"donor left with less than 10"); sA+=A[i]; sB+=B[i]; sm+=(i-MU)*(A[i]+B[i]); } for(size_t i=0;i<pa.size();i++) if(llabs(pa[i].d)>MU) NEED(al_[pa[i].x]==0,"far parent left"); NEED(sA%2==0&&sB%2==0&&sm%2==0,"three parities"); NEED(sA+sB==2*(len-ps_),"walk length");
    vector<vector<ll>> V(D,vector<ll>(D,0)),H(D,vector<ll>(D,0)); // V[u][v]: (u,v)-(u,v+1); H[u][v]: (u,v)-(u+1,v)
    { vector<int> ca(D,0),cb(D,0); int q=0; for(int i=0;i<D-1;i++){ q^=A[i]&1; ca[i]=q; } q=0; for(int i=0;i<D-1;i++){ q^=B[i]&1; cb[i]=q; } auto sq=[&](int i,int j){ V[i][j]++; V[i+1][j]++; H[i][j]++; H[i][j+1]++; }; int carry=0; for(int i=0;i<D-1;i++){ if(ca[i]^carry){ sq(i,i); carry=1; } else carry=0; if(cb[i]^carry){ if(i+1<D-1){ sq(i+1,i); carry=1; } else die("parity path"); } else carry=0; } NEED(!carry,"parity end"); }
    vector<int> eu(D,-1); H[0][0]+=2; for(int i=0;i+1<D;i++){ if(i) H[i][i]+=2; V[i+1][i]+=2; } V[0][0]+=2; H[D-2][D-1]+=2;
    for(int i=0;i<D;i++){ ll s=0,t=0; for(int j=0;j<D-1;j++){ s+=V[i][j]; t+=H[j][i]; } NEED(s<=A[i]&&(A[i]-s)%2==0&&t<=B[i]&&(B[i]-t)%2==0,"degrees"); V[i][i?i-1:0]+=A[i]-s; if(i<D-1) H[i][i]+=B[i]-t; else H[D-2][D-1]+=B[i]-t; }
    vector<int> stk{MU*D+MU},tour; while(!stk.empty()){ int q=stk.back(),u=q/D,w=q%D; if(w+1<D&&V[u][w]){ V[u][w]--; stk.push_back(q+1);} else if(w&&V[u][w-1]){ V[u][w-1]--; stk.push_back(q-1);} else if(u+1<D&&H[u][w]){ H[u][w]--; stk.push_back(q+D);} else if(u&&H[u-1][w]){ H[u-1][w]--; stk.push_back(q-D);} else { tour.push_back(q); stk.pop_back(); } }
    NEED((ll)tour.size()==sA+sB+1,"tour"); ll i=ps_,j=ps_,kk=ps_,l=ps_; for(size_t q=0;q+1<tour.size();q++){ int u=tour[q]/D,w=tour[q]%D,dd=tour[q+1]-tour[q]; NEED(i-kk==u-MU&&i-l==w-MU,"walk place"); if(dd==1){ lf_(dl[u],0,i); NEED(uL[outLen(0,dep(kk))],"w"); i++; kk++; } else if(dd==-1){ lf_(dl[u],1,j); NEED(uL[outLen(1,dep(l))],"w"); j++; l++; } else if(dd==D){ lf_(dh[w],0,i); NEED(uL[outLen(1,dep(l))],"w"); i++; l++; } else { lf_(dh[w],1,j); NEED(uL[outLen(0,dep(kk))],"w"); j++; kk++; } } NEED(i==len&&j==len&&kk==len&&l==len,"walk end"); }
  // ---------- final check, from the edges only
  { vector<uint8_t> a1(N+1,0),l1(N+1,0); vector<ll> cnt(n,0); ll E=0; for(int x=0;x<n;x++){ NEED(num[x]>=0&&num[x]<=N&&!a1[num[x]],"final number"); a1[num[x]]=1; } for(ll q=0;q<=N;q++) if(who[q]<=-2){ int s=-who[q]-2; NEED(!a1[q],"final leaf"); a1[q]=1; cnt[s]++; ll d=llabs(q-num[s]); NEED(d>0&&!l1[d],"final length"); l1[d]=1; E++; } for(int x=0;x<n;x++) for(int z:adj[x]) if(z<x){ ll d=llabs(num[x]-num[z]); NEED(d>0&&!l1[d],"final edge length"); l1[d]=1; E++; } for(int x=0;x<n;x++) NEED(cnt[x]==pile0[x],"final pile"); NEED(E==N,"final count"); for(ll q=0;q<=N;q++) NEED(a1[q],"final missing"); NEED(num[v]==0||num[v]==N,"v is not on an end"); }
  int lw=0; for(int x:loose) lw+=truedeg(x)%2==0; printf("GRACEFUL seed %lld %s: %lld edges, %d explicit nodes, v on %s, v %s A, start %s, N mod 4 = %d, o %s, helpers of even degree %d, donor offset in 5.7 at most %d\n",seed,var.c_str(),N,n,num[v]?"N":"0",inA(v)?"in":"not in",how=="table"?st.name:how.c_str(),r_,o<0?"none":(oodd?"odd":"even"),helpEven,md1);
  return 0; }
