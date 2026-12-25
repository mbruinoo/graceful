// Lemma 3 (both sides long): I, U and their mirror images. lem3_A T0 T1 G0 G1 SECONDS   (U only for t <= UMAX, default 12)
// P_r = (nodes of all steps before v's step on side r) - (nodes of all steps after it on the other side). Direct layouts, f on side r: P_r <= K0. Mirror, end step on the other side: P_r >= -K1.
// A surrounding is settled if for every class of unknown letters left and right (lem2_common.h) and every parity of the sizes some r leaves no P_r of the right parity between; Theorem U2 excuses concrete words only.
#include "lem2_common.h"
struct C{ string w; int lf; };
static int MAXN=34,MAXS=23,UMAX=12; static const u64 EV=0x5555555555555555ull; static const int NO=-1000;
struct Tab{ vector<array<array<array<short,2>,2>,2>> k; }; // [cls][r][Yins][parX]
static int mxn,mxs,mxl,mxr;
static void fill(const string&w,int lf,int t,int NC,Blocks&B,HitMemo&H,Tab&K){ K.k.assign(NC,{}); for(auto&a:K.k) for(auto&b:a) for(auto&c:b) for(auto&d:c) d=NO; int W=w.size(),v=W/2; auto sd=[&](int i){ return ((abs(i-v)&1)^lf); };
  for(int i=0;i<=v;i++) for(int j=v+1;j<=W;j++){ string b=w.substr(i,j-i); int L=j-i,vv=v-i; Two S=sizes(b.data(),L); if(S.n()>MAXN||max(S.s[0],S.s[1])>MAXS) continue; const Trip&T=B.get(b,vv,lf); int bn[2]; { int vs=(vv&1)^lf; bn[0]=S.s[vs]; bn[1]=S.s[!vs]; } int g[2]={0,0},h[2]={0,0}; for(int a=i;a<j;a++){ if(a==v) continue; int*x=a<v?g:h; x[sd(a)]++; if(w[a]=='1') x[!sd(a)]++; }
    int r=sd(j-1); string sl=rev(w.substr(0,i)),sr=w.substr(j); bool Lone=allones(sl,0),Rone=allones(sr,0); bool onR=sd(i-1)==0; int base=g[r]-h[!r]-1; 
    auto put=[&](int cls,u64 m,int mr,bool ex){ // m = places of f available; mr = nodes of M on side r
      if(!m) return; int best[2]={999,999}; for(u64 x=m;x;x&=x-1){ int d=T.G-1-__builtin_ctzll(x); best[d&1]=min(best[d&1],d); } int bd=min(best[0],best[1]); auto up=[&](short&s,int d){ if(d<900&&mr+base-d>s) s=mr+base-d; };
      for(int par=0;par<2;par++){ up(K.k[cls][r][0][par],bd); if(!Rone) up(K.k[cls][r][1][par],bd); else if(ex) up(K.k[cls][r][1][par],best[(mr+g[r]+par)&1]); else up(K.k[cls][r][1][par],max(best[0],best[1])); } };
    if(t<=UMAX&&t<T.V){ u64 a0=0,a1=0; for(int a=0;a<T.F;a++){ a0|=T.at(a,t); if(!((T.F-1-a)&1)) a1|=T.at(a,t); } for(int cls=0;cls<NC;cls++) put(cls,cls==1&&Lone?a1:a0,0,true); }
    for(int c=0;c<T.V&&c<=t-6;c++){ u64 A[2]={T.at(0,c),T.F>1?T.at(1,c):0}; if(!(A[0]|A[1])) continue; for(int cls=0;cls<NC;cls++) for(auto&x:H.get(sl,onR,t-c,cls)){ u64 m=0; for(int al=0;al<2;al++) for(int d=0;d<2;d++) if(x.al>>(2*al+d)&1) if(!x.ins||x.side==2||!((d+bn[x.side])&1)) m|=A[al]; put(cls,m,r==0?t-c:x.mO,r==0||x.exact); } } } }
int main(int ac,char**av){ int T0=atoi(av[1]),T1=atoi(av[2]),G0=atoi(av[3]),G1=atoi(av[4]); double lim=atof(av[5]); if(getenv("MAXN")) MAXN=atoi(getenv("MAXN")); if(getenv("MAXS")) MAXS=atoi(getenv("MAXS")); if(getenv("UMAX")) UMAX=atoi(getenv("UMAX")); TB.build(); completeBlocks(14); vector<C> base; function<void(string&)> gen=[&](string&s){ if((int)s.size()==2*G0+1){ base.push_back({s,0}); if(s[G0]=='1') base.push_back({s,1}); return; } for(char c:{'0','1'}){ s.push_back(c); if(s.size()<3||s.substr(s.size()-3)!="000") gen(s); s.pop_back(); } }; string s0; gen(s0); bool all=true;
 for(int t=T0;t<=T1;t++){ vector<C> cur=base; double t0=omp_get_wtime(); int NC=2+2*(t+2); printf("t %d:",t); bool closed=false; long exc=0; for(int G=G0;G<=G1;G++){ vector<C> nx; bool stop=false; vector<string> why;
  #pragma omp parallel
  { Blocks B; HitMemo H; Tab K0,K1;
  #pragma omp for schedule(dynamic,8)
  for(size_t z=0;z<cur.size();z++){ if(stop) continue; if(omp_get_wtime()-t0>lim){stop=true;continue;} if(B.used>12000000){B.mem.clear();B.used=0;} if(H.m.size()>1500000) H.m.clear(); C&c=cur[z]; fill(c.w,c.lf,t,NC,B,H,K0); string rw=rev(c.w); fill(rw,c.lf,t,NC,B,H,K1); int v=G; auto sd=[&](int d){ return (d&1)^c.lf; }; int kn[2][2]={{0,0},{0,0}}; for(int d=1;d<=G;d++) for(int q=0;q<2;q++){ char ch=c.w[q?v+d:v-d]; kn[q][sd(d)]++; if(ch=='1') kn[q][!sd(d)]++; }
    auto pars=[&](int q,int cls){ int m=0; if(cls==0||(cls>1&&(cls&1))) return 15; for(int a=30;a<32;a++){ string e=extOf(cls,a); int x[2]={kn[q][0],kn[q][1]}; for(size_t i=0;i<e.size();i++){ int s=sd(G+1+i); x[s]++; if(e[i]=='1') x[!s]++; } m|=1<<((x[0]&1)+2*(x[1]&1)); } return m; }; // set of parity pairs
    vector<int> pl(NC),pr(NC); for(int q=0;q<NC;q++){ pl[q]=pars(0,q); pr[q]=pars(1,q); } bool open=false; int wl=0,wr=0; long ex=0;
    for(int L=0;L<NC&&!open;L++) for(int R=0;R<NC&&!open;R++){ bool fail=false; for(int a=0;a<4&&!fail;a++) if(pl[L]>>a&1) for(int b=0;b<4&&!fail;b++) if(pr[R]>>b&1){ bool ok=false; for(int r=0;r<2&&!ok;r++){ int px=a>>r&1,py=b>>(!r)&1; int k0=K0.k[L][r][R==1][px],k1=K1.k[R][!r][L==1][py]; if(k0==NO||k1==NO) continue; int lo=k0+1,hi=-k1-1; if(((lo+px+py)&1)) lo++; if(lo>hi) ok=true; } if(!ok) fail=true; }
      if(fail){ bool cc=(L==1||(L>1&&!(L&1)))&&(R==1||(R>1&&!(R&1))); if(cc&&inU2(rev(extOf(L,30))+c.w+extOf(R,30))) ex++; else { open=true; wl=L; wr=R; } } }
    if(ex){
     #pragma omp atomic
     exc+=ex; }
    if(open){
     #pragma omp critical
     { nx.push_back(c); if(why.size()<4) why.push_back(c.w+" lf "+char('0'+c.lf)+" classes "+to_string(wl)+","+to_string(wr)); } } } }
  printf(" %d/%zu->%zu%s",G,cur.size(),nx.size(),stop?"STOP":""); fflush(stdout); if(stop) break; if(nx.empty()){ closed=true; break; } if(G==G1){ for(auto&s:why) printf("\n   %s",s.c_str()); break; }
  vector<C> up; for(auto&c:nx) for(char a:{'0','1'}) for(char b:{'0','1'}){ string w=a+c.w+b; if(no3(w)) up.push_back({w,c.lf}); } cur.swap(up); }
  printf(" %s excused(U2) %ld (%.0fs)\n",closed?"CLOSED":"OPEN",exc,omp_get_wtime()-t0); fflush(stdout); all&=closed; } puts(all?"ALL CLOSED":"NOT ALL CLOSED"); }
