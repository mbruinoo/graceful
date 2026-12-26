// (b): for each tail word with n in [n1,n2], p<=2, 4<=q<=QM, not excluded, find a labelling with a block of 8 sums that can be used 0,1,2,... times.
// Edges are added in the order of their sums. State at time t (sums < t used) while both strands are inside the body:
//   lowest empty place on each side, occupied places above it, t relative to them, letter of the first unfinished step of each strand,
//   and the relative places of ALL placed nodes of the unfinished steps.  m = number of unfinished steps (all in the body).
// A cycle of 8 sums from a state back to itself = a repeatable block. Library: state, m mod 4 -> a full labelling with such a cycle later on.
// Output per pair: C word p q t1 places   (sums t1..t1+7 are the block; the pair asked is this word with the block used r>=0 times)
// usage: loops n1 n2 QM threads out [words-per-size sample]
#include "common.h"
#include <thread>
#include <mutex>
#include <atomic>
struct Sol{ string w; vector<int> pl; int t1; };            // labelling holding the block once at sums t1..t1+7
struct Ent{ shared_ptr<Sol> s; int t,i,j,m; int a[2]; };   // where the state sits in s
struct Eng{ bool mixD=false; int Dset=99,D=99,lo[2]={0,0},I0=0,J0=0; mt19937 rng; unordered_map<string,Ent> good; unordered_set<string> dead;
 const Tree*T; int n,L,bs,be,X; vector<int> pl; u64 occ[2]; int left; vector<char> mark; long cnt,lim;
 vector<vector<int>> st;
 struct Fr{int t,i,j;}; 
 void init(const Tree&t){ T=&t; n=t.n; L=t.w.size(); assert(t.S[0]<=62&&t.S[1]<=62); int bl=0; for(int s=0;s<L;s++) if(t.w[s]!='1'){int e=s; while(e+1<L&&t.w[e+1]!='1'&&t.w[e+1]!=t.w[e]) e++; if(e-s+1>bl){bl=e-s+1;bs=s;be=e;} s=e>s?e-1:e; }
  X=(t.w[bs]=='2'?bs:bs+1)&1; st.assign(L,{}); for(int v=0;v<n;v++) st[t.step[v]].push_back(v); }
 bool done(int s){ for(int v:st[s]){ if(pl[v]<0) return false; for(int u:T->nb[v]) if(pl[u]<0||mark[pl[u]+pl[v]]) return false; } return true; } // mark = pending or not yet passed
 void fr(int&i,int&j){ i=I0; while(i<L&&done(i)) i++; j=J0; while(j>=i&&done(j)) j--; }
 int a0(int s){ return __builtin_ctzll(~occ[s]); }
 string key(int t,int i,int j){ string k; int x=a0(X),y=a0(1-X); u64 u=occ[X]>>x,v=occ[1-X]>>y; k.append((char*)&u,8); k.append((char*)&v,8); k+=char(t-x-y); k+=T->w[i]; k+=T->w[j];
   for(int d=0;d<4;d++) for(int z=0;z<2;z++){ int s=z?j-d:i+d; if(s<i||s>j) {k+=char(-99);continue;} for(int w:st[s]) k+=char(pl[w]<0?-100:pl[w]-(T->side[w]==X?x:y)); }
   return k; }
 bool far(int i,int j){ // no placed node in the steps between the two windows
   if(j-i<9) return false; for(int s=i+4;s<=j-4;s++) for(int v:st[s]) if(pl[v]>=0) return false; return true; }
 bool put(int v,int x,int t,vector<int>&mk){ pl[v]=x; occ[T->side[v]]|=1ull<<x; left--; for(int u:T->nb[v]) if(pl[u]>=0){int s=x+pl[u]; if(s<t||s>n-2||mark[s]) return false; mark[s]=1; mk.push_back(s);} return true; }
 void unput(int v,vector<int>&mk){ occ[T->side[v]]&=~(1ull<<pl[v]); pl[v]=-1; left++; for(int s:mk) mark[s]=0; }
 struct C{int v,x,u,y,key;};
 void cands(int t,int i,int j,vector<C>&c,bool rnd){ int A0=a0(0),B0=a0(1); vector<int> ss; for(int s=i;s<=j;s++) if(s<=i+3||s>=j-3) ss.push_back(s);
  if(!i||true) {}
  for(int s:ss) for(int x:st[s]) if(pl[x]>=0) for(int y:T->nb[x]) if(pl[y]<0){ int z=t-pl[x],S=T->side[y]; if(z<0||z>=T->S[S]||(occ[S]>>z&1)||z>(S?B0:A0)+D) continue; c.push_back({y,z,-1,0,(int)(rng()%100)}); }
  for(int s:ss){ if(s>i+2&&s<j-2) continue; for(int x:st[s]) if(pl[x]<0) for(int y:T->nb[x]) if(pl[y]<0&&y>x&&T->step[y]<=j){ if(T->step[y]>i+2&&T->step[x]<j-2) continue; int A=T->side[x]==0?x:y,B=x^y^A;
    for(int p=A0;p<T->S[0]&&t-p>=B0;p++) if(!(occ[0]>>p&1)&&t-p<T->S[1]&&!(occ[1]>>(t-p)&1)&&p<=A0+D&&t-p<=B0+D) c.push_back({A,p,B,t-p,(int)(40+rng()%100)}); } }
  sort(c.begin(),c.end(),[](const C&a,const C&b){return a.key<b.key;}); if(c.size()>10) c.resize(10); }
 vector<vector<int>> hist; vector<array<int,3>> hs; // path: placements at each body state
 Ent hit; int ht,hi,hj; bool byhit;
 // main search
 bool rec(int t){ if(t==n-1){ byhit=false; return left==0; } if(++cnt>lim) return false;
  int A0=a0(0),B0=a0(1); if(A0<T->S[0]&&A0+T->S[1]-1<t) return false; if(B0<T->S[1]&&B0+T->S[0]-1<t) return false;
  // sum t already made by two placed nodes: pass it
  int sI=I0,sJ=J0,i,j; fr(i,j); I0=i; J0=j; struct R{int&a,&b;int x,y;~R(){a=x;b=y;}} rs{I0,J0,sI,sJ}; string dk; bool body=i>=bs&&j<=be&&far(i,j); int m=j-i+1;
  if(body){ string k=key(t,i,j); string g=k+char('0'+m%4); auto it=good.find(g); if(it!=good.end()&&it->second.m-4<=m){ hit=it->second; ht=t;hi=i;hj=j; byhit=true; hist.push_back(pl); hs.push_back({t,i,j}); return true; }
   dk=k+char(m); if(dead.count(dk)) return false; hist.push_back(pl); hs.push_back({t,i,j}); }
  bool r=step(t,i,j,[&](int t2){return rec(t2);}); 
  if(!r&&body){ hist.pop_back(); hs.pop_back(); if(cnt<=lim&&dead.size()<3000000) dead.insert(dk); }
  return r; }
 template<class F> bool step(int t,int i,int j,F f){
  if(mark[t]){ mark[t]=0; if(f(t+1)) return true; mark[t]=1; return false; }
  vector<C> c; cands(t,i,j,c,true);
  for(auto&k:c){ vector<int> m1,m2; bool ok=put(k.v,k.x,t,m1); if(ok&&k.u>=0) ok=put(k.u,k.y,t,m2); else if(!ok&&k.u>=0) k.u=-1;
   if(ok&&mark[t]){ mark[t]=0; if(f(t+1)) return true; mark[t]=1; }
   if(k.u>=0) unput(k.u,m2); unput(k.v,m1); if(cnt>lim) return false; }
  return false; }
 string goal; int tg;
 bool loop(int t){ if(t==tg){ int i,j; fr(i,j); if(!(i>=bs&&j<=be&&far(i,j))) return false; return key(t,i,j)==goal; } if(++cnt>lim) return false; int sI=I0,sJ=J0,i,j; fr(i,j); I0=i; J0=j; bool r=step(t,i,j,[&](int t2){return loop(t2);}); I0=sI; J0=sJ; return r; }
 void setpl(const vector<int>&P,int t){ I0=0; J0=L-1; pl=P; occ[0]=occ[1]=0; left=0; for(int v=0;v<n;v++) if(pl[v]>=0) occ[T->side[v]]|=1ull<<pl[v]; else left++; fill(mark.begin(),mark.end(),0); for(auto&e:T->ed) if(pl[e[0]]>=0&&pl[e[1]]>=0&&pl[e[0]]+pl[e[1]]>=t) mark[pl[e[0]]+pl[e[1]]]=1; }
 // glue: finished steps of (this word, P at time t, unfinished i..j) + steps i2..j2 of solution s at time t2 (same state)
 static shared_ptr<Sol> glue(const string&w,const vector<int>&P,int i,int j,const int a[2],int X,const string&w2,const vector<int>&P2,int i2,int j2,const int b[2],int X2){
  auto r=make_shared<Sol>(); r->w=w.substr(0,i)+w2.substr(i2,j2-i2+1)+w.substr(j+1); Tree A(w),B(w2),R(r->w); r->pl.assign(R.n,0); vector<vector<int>> sa(w.size()),sb(w2.size()),sr(r->w.size()); for(int v=0;v<A.n;v++) sa[A.step[v]].push_back(v); for(int v=0;v<B.n;v++) sb[B.step[v]].push_back(v); for(int v=0;v<R.n;v++) sr[R.step[v]].push_back(v);
  int m2=j2-i2+1; for(int s=0;s<(int)sr.size();s++) for(size_t z=0;z<sr[s].size();z++){ int v=sr[s][z]; if(s<i) r->pl[v]=P[sa[s][z]]; else if(s<i+m2){ int u=sb[s-i+i2][z]; bool x=B.side[u]==X2; r->pl[v]=P2[u]+(x?a[0]-b[0]:a[1]-b[1]); } else r->pl[v]=P[sa[s-i-m2+j+1][z]]; }
  return r; }
 long own=0,hits=0; int px[2];
 void bases(const vector<int>&P,int a[2]){ u64 o[2]={0,0}; for(int v=0;v<n;v++) if(P[v]>=0) o[T->side[v]]|=1ull<<P[v]; a[0]=__builtin_ctzll(~o[X]); a[1]=__builtin_ctzll(~o[1-X]); }
 void learn(shared_ptr<Sol> s,int upto){ // states hs[0..upto] lie before (or at) the block of s; same finished parts there
  Tree R(s->w); vector<vector<int>> H=hist; for(int k=0;k<=upto;k++){ setpl(hist[k],hs[k][0]); int i=hs[k][1],j=hs[k][2]; string g=key(hs[k][0],i,j)+char('0'+(j-i+1)%4); Ent e; e.s=s; e.t=hs[k][0]; e.i=i; e.j=(int)s->w.size()-(L-j); e.m=e.j-e.i+1; bases(hist[k],e.a); auto it=good.find(g); if(it==good.end()||it->second.m>e.m) good[g]=e; } }
 shared_ptr<Sol> solve(const Tree&t,int p,int q,long lim0,int tries){ init(t); 
  for(int z=0;z<tries;z++){ I0=0; J0=L-1; D=mixD?array<int,4>{6,8,10,14}[rng()%4]:Dset; pl.assign(n,-1); occ[0]=occ[1]=0; mark.assign(n+2,0); left=n; hist.clear(); hs.clear(); cnt=0; lim=lim0; vector<int> mk; put(T->sp[0],p,0,mk); put(T->sp.back(),q,0,mk);
   if(!rec(0)) continue;
   if(byhit){ int a[2]; bases(hist.back(),a); Tree&U=*new Tree(hit.s->w); int bs2=0; // X side of the solution's word: the side of its 2s in the middle
     int X2=(hit.s->w[hit.i]=='2'?hit.i:hit.i+1)&1; auto s=glue(t.w,hist.back(),hi,hj,a,X,hit.s->w,hit.s->pl,hit.i,hit.j,hit.a,X2); s->t1=hit.s->t1+ht-hit.t; delete &U; (void)bs2; hits++; learn(s,(int)hs.size()-1); return s; }
   vector<int> F=pl; int N=hs.size(); vector<int> o; for(int k=0;k<N;k++) o.push_back(k); reverse(o.begin(),o.end()); int tr=0;
   for(int k:o){ int ti=hs[k][0],i=hs[k][1],j=hs[k][2]; if(j-i+1<16) continue; if(++tr>14) break; setpl(hist[k],ti); goal=key(ti,i,j); tg=ti+8; cnt=0; lim=20000; if(!loop(ti)) continue;
     vector<int> Q=pl; int i2,j2; fr(i2,j2); int a[2],b[2]; bases(Q,a); bases(hist[k],b); auto s=glue(t.w,Q,i2,j2,a,X,t.w,F,i,j,b,X); s->t1=ti; own++; 
     learn(s,k); return s; }
  } return nullptr; }
};
// usage: loops n1 n2 QM threads out t1 t2 seconds : first train on a sample of sizes t1..t2, then passes over all pairs until none is left or time is up
int main(int c,char**v){ int n1=atoi(v[1]),n2=atoi(v[2]),QM=atoi(v[3]),th=atoi(v[4]); FILE*f=fopen(v[5],"w"); int t1=atoi(v[6]),t2=atoi(v[7]); double sec=atof(v[8]); auto T0=chrono::steady_clock::now(); auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-T0).count();};
 struct J{string w;int p,q;}; mutex mu; vector<Eng> E(th); for(int t=0;t<th;t++) E[t].rng.seed(77+t),E[t].Dset=getenv("D")?atoi(getenv("D")):99; map<int,array<long,4>> st;
 auto jobs=[&](int n,bool cnt){ vector<J> r; for(auto&w:tailwords(n)){ Tree T(w); int G=T.S[T.side[T.sp.back()]]; for(int p=0;p<=2;p++) for(int q=4;q<=QM&&q<G;q++){ bool x=excluded(T,p,q); if(cnt){ if(x) st[n][1]++; else st[n][0]++; } if(!x) r.push_back({w,p,q}); } } return r; };
 auto merge=[&]{ for(int t=1;t<th;t++) for(auto&k:E[t].good){ auto it=E[0].good.find(k.first); if(it==E[0].good.end()||it->second.m>k.second.m) E[0].good[k.first]=k.second; } for(int t=1;t<th;t++) E[t].good=E[0].good; for(int t=0;t<th;t++) E[t].dead.clear(); };
 auto pass=[&](vector<J> js,long lim,int tries,bool out){ vector<J> rest; atomic<size_t> nx{0}; vector<thread> ts; for(int t=0;t<th;t++) ts.emplace_back([&,t]{ while(true){ size_t k=nx++; if(k>=js.size()) break; if(el()>sec){ if(out){lock_guard<mutex> l(mu); rest.push_back(js[k]);} continue; } auto&j=js[k]; Tree T(j.w); auto s=E[t].solve(T,j.p,j.q,lim,tries); bool ok=false; if(s){ Tree R(s->w); ok=good(R,s->pl,j.p,j.q); }
    lock_guard<mutex> l(mu); if(s&&!ok) st[T.n][3]++; if(!ok) rest.push_back(j); else if(out){ st[T.n][2]++; fprintf(f,"C %s %d %d %d",s->w.c_str(),j.p,j.q,s->t1); for(int x:s->pl) fprintf(f," %d",x); fprintf(f,"\n"); } } }); for(auto&x:ts) x.join(); merge(); return rest; };
 mt19937 g(5); vector<J> tr; for(int n=t1;n<=t2;n++){ auto a=jobs(n,false); tr.insert(tr.end(),a.begin(),a.end()); } shuffle(tr.begin(),tr.end(),g); if(getenv("ONLY")){ string o=getenv("ONLY"); vector<J> k; for(auto&j:tr) if(j.w.substr(0,4)==o.substr(0,4)||j.w.substr(j.w.size()-4)==o.substr(o.size()-4)) k.push_back(j); tr=k; } if(tr.size()>2000) tr.resize(2000); auto r=pass(tr,600,3,false); printf("training left %zu of %zu, library %zu, %.0f s\n",r.size(),tr.size(),E[0].good.size(),el()); fflush(stdout); r=pass(r,2000,4,false); printf("training left %zu, library %zu, %.0f s\n",r.size(),E[0].good.size(),el()); fflush(stdout);
 vector<J> js; for(int n=n1;n<=n2;n++){ auto a=jobs(n,true); for(auto&j:a) if(!getenv("ONLY")||(j.w==getenv("ONLY")&&(!getenv("PQ")||string(getenv("PQ"))==to_string(j.p)+","+to_string(j.q)))) js.push_back(j); } shuffle(js.begin(),js.end(),g); size_t tot=js.size();
 long lim=500; int tries=2; for(int z=0;z<(getenv("ONLY")?40:12)&&js.size()&&el()<sec;z++){ for(auto&e:E) e.mixD=z>=4; js=pass(js,lim,tries,true); long o=0; for(auto&e:E) o+=e.own; fflush(f); printf("pass %d: left %zu of %zu, library %zu, own blocks %ld, %.0f s\n",z,js.size(),tot,E[0].good.size(),o,el()); fflush(stdout); if(lim<200000) lim*=2; tries+=3; }
 for(auto&k:st) printf("n=%d allowed %ld excluded %ld found %ld bad %ld\n",k.first,k.second[0],k.second[1],k.second[2],k.second[3]); int no=0; for(auto&j:js) if(++no<=20) printf("OPEN %s %d %d\n",j.w.c_str(),j.p,j.q); fclose(f); }
