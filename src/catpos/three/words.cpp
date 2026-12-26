// Real words: does one of the FIXED layouts meet its integer inequalities, parity rules included?
// words LAYOUTS TABLES n0 n1 WORDS SEED FAMILY [PAIRS]. Middle pieces: A' with mu (MM,CA,CB). X,Y: Statement N from 18 nodes, exact table below 26.
#include "rooms.cpp"
#define W WW
#include "slope/tab.h"
#undef W
typedef WW Wd; struct Str{ string s; vector<int> a,b; void init(){ int L=s.size(); a.assign(L+1,0);b.assign(L+1,0); for(int i=0;i<L;i++){ int q[2]={0,0}; q[i&1]++; if(s[i]=='1')q[!(i&1)]++; a[i+1]=a[i]+q[0]; b[i+1]=b[i]+q[1]; } } };
static Tables T; static int RADM=1; static int SMIN=2;
// parity rule on a string piece [i,j): same rule as slope/ap.h, without a 64-letter limit
static bool excl(const string&w,int i,int j,int p,int q){ int L=j-i,S[2]={0,0}; for(int c=0;c<L;c++){S[c&1]++; if(w[i+c]=='1')S[!(c&1)]++;} int F=S[0],G=S[(L-1)&1]; int D=(S[0]-1)*(S[1]-1); if(w[i]=='1')D+=p; if(w[j-1]=='1')D+=q;
 for(int c=1;c<L-1;c++) if(w[i+c]=='0'){ int last=S[c&1]-1; if(c==1&&w[i]=='0'&&(p==0||p==F-1)) D+=p?last:0; else if(c==L-2&&w[j-1]=='0'&&(q==0||q==G-1)) D+=q?last:0; else return false; } return D&1; }
static Wd wd(const string&w,int i,int j){ Wd r{j-i,0}; for(int c=0;c<j-i;c++) if(w[i+c]=='1') r.b|=1ull<<c; return r; }
// end piece: may its end at the cut stand on place e? right=true: the end is the last step
static bool endOK(const string&w,int i,int j,bool right,int e){ int n=0; for(int c=i;c<j;c++) n+=w[c]=='1'?2:1; if(n<=T.N){ Wd x=wd(w,i,j); if(!right) x=x.rev(); int S[2]; x.sides(S); for(int a=0;a<S[0];a++) if(T.has(x,a,e)) return true; return false; }
 // N: every place, except 0 1^k seen from its far end: even places only
 bool z=true; for(int c=i;c<j;c++){ bool far=right?c==i:c==j-1; if((w[c]=='0')!=far){z=false;break;} } return !(z&&e%2); }
// class of Theorem U (Proved): one side has, in every stretch of steps 2..L-1, at most one more bare step than the other
static int surplus(const string&w){ int best=99; for(int e=0;e<2;e++){ int cur=0,mx=0; for(size_t i=1;i+1<w.size();i++) if(w[i]=='0'){ cur+=((int)(i&1)==e)?1:-1; cur=max(cur,0); mx=max(mx,cur);} best=min(best,mx); } return best; }
struct Prob{ const Str*w; int R,O,vstep,t,n; int vs; };
// one layout with given cuts (cut c = number of steps to its left): DP over places at the cuts
static bool tryCuts(const Sig&s,const Prob&P,const int*cut){ int k=s.l.k,nb=k+2; const Str&w=*P.w; int L=w.s.size(); int st[7]; st[0]=0; for(int i=0;i<=k;i++) st[i+1]=cut[i]; st[nb]=L; for(int j=0;j<nb;j++) if(st[j+1]<=st[j]) return false;
 int sz[6][2]; for(int j=0;j<nb;j++){ int A=w.a[st[j+1]]-w.a[st[j]],B=w.b[st[j+1]]-w.b[st[j]]; sz[j][0]=P.vs?B:A; sz[j][1]=P.vs?A:B; } // [0]=R side
 for(int j=1;j<=k;j++) if(sz[j][0]+sz[j][1]<24) return false; if(sz[k+1][0]+sz[k+1][1]<18) return false;
 int vbase=0; for(int j=0;j<nb;j++) if(s.l.h[j]<s.l.h[s.vb]) vbase+=sz[j][0]; int vp=P.t-vbase; if(vp<0||vp>=sz[s.vb][0]) return false;
 vector<int> zc[5]; int uoff[5][2]; // z places at each cut; u place = f(z)
 for(int i=0;i<=k;i++){ int zs=((st[i+1]-1)&1)==P.vs?0:1; int a=zs,b=1-a; int offz=0,offu=0; const Lay&l=s.l; for(int q=l.L[i];q<i;q++) if(l.lowL[i]?l.h[q]>l.h[i]:l.h[q]<l.h[i]) offz+=sz[q][a]; for(int q=i+2;q<=l.Rr[i];q++) if(l.lowL[i]?l.h[q]<l.h[i+1]:l.h[q]>l.h[i+1]) offu+=sz[q][b];
  int Pz=sz[i][a],Pu=sz[i+1][b]; // low: Pz-1-z+offz = u+offu ; high: z+offz = Pu-1-u+offu   => u = C - z in both cases
  int C=l.lowL[i]?Pz-1+offz-offu:Pu-1+offu-offz; uoff[i][0]=C; int lo=max(0,C-(Pu-1)),hi=min(Pz-1,C);
  if(i==s.vc){ int z=s.vend?vp:C-vp; if(z>=lo&&z<=hi) zc[i].push_back(z); }
  else { auto rng=[&](int j,bool right,int side,int&x,int&y){ int N=sz[j][side],m=mu(sz[j][0]+sz[j][1]); x=0;y=N-1; if(j==0||j==nb-1) return; int o=s.op[j]; bool ext=(o<2)==!right; if(ext){ if(o&1) x=N-2; else y=1; } else { if(o&1) y=N-1-m; else x=m; } };
   int x,y,x2,y2; rng(i,true,a,x,y); rng(i+1,false,b,x2,y2); lo=max(lo,max(x,C-y2)); hi=min(hi,min(y,C-x2)); if(hi<lo) return false; if(hi-lo<5) for(int z=lo;z<=hi;z++) zc[i].push_back(z); else zc[i]={lo,lo+1,hi-1,hi}; }
  if(zc[i].empty()) return false; }
 vector<char> ok(zc[0].size()); for(size_t x=0;x<ok.size();x++) ok[x]=endOK(w.s,st[0],st[1],true,zc[0][x]);
 for(int j=1;j<=k;j++){ vector<char> nx(zc[j].size(),0); int m=mu(sz[j][0]+sz[j][1]); int pl_side=((st[j])&1)==P.vs?0:1, pr_side=((st[j+1]-1)&1)==P.vs?0:1; int NL=sz[j][pl_side],NR=sz[j][pr_side];
  for(size_t x=0;x<ok.size();x++) if(ok[x]){ int p=uoff[j-1][0]-zc[j-1][x]; if(p<0||p>=NL) continue; for(size_t y=0;y<nx.size();y++) if(!nx[y]){ int q=zc[j][y]; bool A=(p<2&&q>=m)||(q<2&&p>=m)||(NL-1-p<2&&NR-1-q>=m)||(NR-1-q<2&&NL-1-p>=m); if(A&&!(pl_side==pr_side&&p==q)&&!excl(w.s,st[j],st[j+1],p,q)) nx[y]=1; } }
  ok=nx; }
 for(size_t x=0;x<ok.size();x++) if(ok[x]&&endOK(w.s,st[nb-1],st[nb],false,uoff[k][0]-zc[k][x])) return true; return false; }
static bool layoutOK(const Sig&s,const Prob&P,const Inst&I,D&rm){ D c[6]; rm=room(s,I,c); if(rm<-0.03) return false; int k=s.l.k; const Str&w=*P.w; int L=w.s.size(); int base[5]; for(int i=0;i<=k;i++){ int m=(int)round(c[i]*P.n); int st=0; while(st<L&&w.a[st]+w.b[st]<m) st++; base[i]=st; }
 int vcut=s.vend?P.vstep+1:P.vstep; int cut[5]; cut[s.vc]=vcut; vector<int> fr; for(int i=0;i<=k;i++) if(i!=s.vc) fr.push_back(i); int rad=(k==3?4:8)*RADM; int w1=2*rad+1; long tot=1; for(size_t i=0;i<fr.size();i++) tot*=w1; for(long q0=0;q0<tot;q0++){ long q=q0; for(int f:fr){ int d=q%w1; d=(d&1)?(d+1)/2:-d/2; cut[f]=base[f]+d; q/=w1; } bool g=true; for(int i=0;i<=k;i++) g&=cut[i]>0&&cut[i]<L; if(g&&tryCuts(s,P,cut)) return true; } return false; }
// variant: the first cut runs through the first 30 steps, every other cut through all steps
static bool early(const Sig&s,const Prob&P){ if(s.vc==0) return false; int k=s.l.k,L=P.w->s.size(),vcut=s.vend?P.vstep+1:P.vstep,cut[5]; cut[s.vc]=vcut; vector<int> fr; for(int i=1;i<=k;i++) if(i!=s.vc) fr.push_back(i); if(fr.size()>2) return false;
 for(cut[0]=1;cut[0]<=min(30,vcut-1);cut[0]++){ if(fr.empty()){ if(tryCuts(s,P,cut)) return true; continue; } int a=fr[0]; for(cut[a]=1;cut[a]<L;cut[a]++){ if((a<s.vc&&cut[a]>=vcut)||(a>s.vc&&cut[a]<=vcut)) continue; if(fr.size()==1){ if(tryCuts(s,P,cut)) return true; continue; } int b=fr[1]; for(cut[b]=cut[a]+1;cut[b]<L;cut[b]++) if(!((b<s.vc&&cut[b]>=vcut)||(b>s.vc&&cut[b]<=vcut))&&tryCuts(s,P,cut)) return true; } } return false; }
static void setup(const Str&w,int v,int t,Prob&P,Inst&I){ int L=w.s.size(),n=w.a[L]+w.b[L]; int S[2]={w.a[L],w.b[L]}; P.w=&w;P.n=n;P.vstep=v;P.t=t;P.vs=v&1;P.R=S[P.vs];P.O=S[!P.vs]; I.C.m={0};I.C.r={0}; for(int q=1;q<=40;q++){ int s1=(long)q*L/40; D mm=(D)(w.a[s1]+w.b[s1])/n, rr=(D)(P.vs?w.b[s1]:w.a[s1])/n; if(mm<=I.C.m.back()) continue; I.C.m.push_back(mm); I.C.r.push_back(rr);} I.Rt=I.C.r.back(); I.t=(P.t+0.5)/n; I.xv=(D)(w.a[P.vstep]+w.b[P.vstep])/n; }
static int cases(const vector<Sig>&lib){ // stdin: v t word ; which layouts of the pool work
 string ln; long tot=0,none=0; map<string,int> how; while(getline(cin,ln)){ stringstream ss(ln); int v,t; Str w; if(!(ss>>v>>t>>w.s)) continue; w.init(); Prob P; Inst I; setup(w,v,t,P,I); int cnt=0; vector<char> ok(lib.size(),0);
  #pragma omp parallel for schedule(dynamic,1) reduction(+:cnt)
  for(size_t i=0;i<lib.size();i++){ D rm; if(getenv("EARLY")?early(lib[i],P):layoutOK(lib[i],P,I,rm)){ ok[i]=1;cnt++; } } tot++; if(!cnt){ none++; printf("NONE v %d t %d %s\n",v,t,w.s.c_str()); } for(size_t i=0;i<ok.size();i++) if(ok[i]) how[name(lib[i])]++; }
 vector<pair<int,string>> q; for(auto&p:how) q.push_back({p.second,p.first}); sort(q.rbegin(),q.rend()); printf("cases %ld, no layout of the pool %ld\n",tot,none); for(size_t i=0;i<q.size()&&i<12;i++) printf("  %d %s\n",q[i].first,q[i].second.c_str()); return 0; }
int main(int ac,char**av){ enumerate(); if(getenv("RADM")) RADM=atoi(getenv("RADM")); if(getenv("SMIN")) SMIN=atoi(getenv("SMIN")); vector<Sig> F,lib; for(int k=1;k<=3;k++) for(auto&s:all[k]) F.push_back(s); { ifstream in(av[1]); size_t i; while(in>>i) lib.push_back(F[i]); } if(!T.load(av[2])) return 1; if(ac==3){ MU=(D)envi("CA",7)/envi("CB",24); return cases(lib); } int n0=atoi(av[3]),n1=atoi(av[4]),NW=atoi(av[5]),seed=atoi(av[6]),fam=atoi(av[7]),NP=ac>8?atoi(av[8]):6; long pairs=0,miss=0,nowords=0; map<string,int> how; MU=(D)envi("CA",7)/envi("CB",24);
 D t0=omp_get_wtime(), TL=getenv("TL")?atof(getenv("TL")):50;
 #pragma omp parallel for schedule(dynamic,1) reduction(+:pairs,miss,nowords)
 for(int it=0;it<NW;it++){ if(omp_get_wtime()-t0>TL) continue; mt19937_64 g(seed*1000003ull+it); uniform_real_distribution<D> U(0,1); int n=n0+g()%(n1-n0+1); Str w; int ns=fam==1?2:1+g()%4; vector<D> e; for(int i=1;i<ns;i++) e.push_back(fam==1?0.6+0.2*U(g):U(g)); sort(e.begin(),e.end()); e.push_back(2); vector<array<D,2>> pr; for(int i=0;i<ns;i++){ array<D,2> q; for(int z=0;z<2;z++){ D x=U(g); q[z]=fam==2? (x<.45?0:x<.9?1:U(g)) : fam==3? x*0.06 : x; } pr.push_back(q);} if(fam==1){ D eps=0.05*U(g)*(g()%2); pr[0]={1-eps,eps}; pr[1]={eps,1-eps}; }
  int m=0; size_t sg=0; if(fam==4){ e={0.02+0.13*U(g),0.98-0.06*U(g)*(g()%2),2}; pr={{U(g),U(g)},{0,0},{U(g),U(g)}}; for(int z:{0,2}) for(int y:{0,1}) if(g()%2) pr[z][y]=g()%2; ns=3; } while(m<n){ while(m>e[sg]*n) sg++; int L=w.s.size(); bool bare=U(g)<pr[sg][L&1]; if(n-m==1) bare=true; if(bare&&L>=2&&w.s[L-1]=='0'&&w.s[L-2]=='0'){ if(n-m==1) break; bare=false; } w.s+=bare?'0':'1'; m+=bare?1:2; } if(m!=n||surplus(w.s)<SMIN){nowords++;continue;} if(g()%2) reverse(w.s.begin(),w.s.end()); w.init(); int L=w.s.size();
  // case (b) pairs, v at an end part on the left (words are also reversed at random)
  vector<array<int,2>> cand; int S[2]={w.a[L],w.b[L]}; for(int v=1;v<L-1;v++){ int R=S[v&1],O=S[!(v&1)],K=max(R,O); int X=w.a[v]+w.b[v]; int zc=0; for(int c=1;c<L;c++){ int side=(c-1)&1; int needside=K==R?1-(v&1):(v&1); if(side==needside&&w.a[c]+w.b[c]<=K) zc=c; } int rx=(v&1)?w.b[zc]:w.a[zc]; for(int t=rx;2*t<=R-1;t++) if(X<=max(t,17)) cand.push_back({v,t}); }
  for(int z=0;z<NP&&!cand.empty();z++){ auto c=cand[g()%cand.size()]; if(z&1){ for(int y=0;y<6;y++){ auto d=cand[g()%cand.size()]; if(d[1]>c[1]) c=d; } } Prob P; Inst I; setup(w,c[0],c[1],P,I); pairs++; if(getenv("DUMP")){
    #pragma omp critical
    printf("%d %d %s\n",c[0],c[1],w.s.c_str()); continue; } bool ok=false; string hw; D best=-1; for(auto&s:lib){ D rm; if(layoutOK(s,P,I,rm)){ok=true;hw=name(s);break;} best=max(best,rm);} 
    #pragma omp critical
    { if(ok) how[hw]++; else { miss++; if(miss<=6||getenv("ALLMISS")) printf("MISS n %d v %d t %d R %d X %d bestroom %.4f %s\n",n,P.vstep,P.t,P.R,w.a[P.vstep]+w.b[P.vstep],best,w.s.c_str()); } } } }
 printf("n %d-%d family %d pairs %ld missed %ld (%.1fs)\n",n0,n1,fam,pairs,miss,omp_get_wtime()-t0); if(getenv("HOW")) for(auto&p:how) printf("  %6d %s\n",p.second,p.first.c_str()); }
