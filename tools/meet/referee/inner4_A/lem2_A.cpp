// Lemma 2 (v near the left end, right side long), every surrounding. lem2_A TLO THI GMAX SECONDS   (t = TLO..THI by U or L0; big case: BIG=1)
// Windows limited to MAXN nodes, MAXS on a side, SL steps left, SR right of v's step; big: also BR nodes on v's side, BO on the other.
#include "lem2_common.h"
struct C{ string l,r; bool mid,lf,end; u64 open; };
// Places offered to the last step of X by EVERY X = p (outward from B) + at least one more letter. ins: the letters after p are 1..1 0; otherwise they are anything else. Tables below 18 nodes, Statement N from 18 on.
struct Offer{ unordered_map<string,u64> m; static u64 closed(const string&q){ string x=rev(q); int L=x.size(); Two S=sizes(x.data(),L); if(S.n()<=NT) return TB.last(x.data(),L); u64 r=(1ull<<S.s[(L-1)&1])-1; return zo(x.data(),L)?r&0x5555555555555555ull:r; }
  u64 every(const string&p,bool ins){ Two S=sizes(p.data(),p.size()); if(S.n()>=18){ u64 r=(1ull<<S.s[0])-1; return ins&&allones(p,0)?r&0x5555555555555555ull:r; } string k=p+(ins?'i':'n'); auto it=m.find(k); if(it!=m.end()) return it->second; u64 r=~0ull; string a=p+'0',b=p+'1'; if(ins){ if(no3(a)) r&=closed(a); r&=every(b,true); } else { if(no3(a)) r&=every(a,true)&every(a,false); r&=closed(b)&every(b,false); } return m[k]=r; } };
struct LC{ bool ins,conc; int p[2]; string ext; };
static int MAXN=34,MAXS=23,SL=99,SR=99,BR=99,BO=99,BIG=0; static long softex=0; static int mxn,mxs,mxl,mxr,mxR,mxO;
static const u64 EV=0x5555555555555555ull;
// ---- big case, one window, right side
struct BigRes{ bool hard; vector<string> soft; }; // soft: failing concrete right ends (letters after the known ones), to be excused by Theorem U2 only
static vector<string> REG; // strings of 9 letters starting with 0
static bool bigOne(const string&e,int p,bool D,bool insEnd,int K,const string&s,bool onR,int t,const int*bs,const int*par){ // e concrete letters outward from B
  bool ok[2]={false,false}; int r=0; (void)K; (void)s; for(int i=0;i<(int)e.size();i++){ bool R=onR^(i&1); r+=R?1:e[i]=='1'; int c=t-r; if(c<7) break; if(c>10) continue; int l=R?0:1; if(ok[l]||!bs[c-7]) continue; u8 al=alMask(e.substr(0,i+1)); bool ins=insEnd&&allones(e,i+1); (void)D;(void)p; for(int b=0;b<2;b++) if(bs[c-7]>>b&1) for(int d=0;d<2;d++) if(al>>(2*b+d)&1) if(!ins||!((d+par[l])&1)) ok[l]=true; } return ok[0]&&ok[1]; }
static BigRes bigEval(const string&s,bool onR,const int*bs,const int*par){ BigRes q; q.hard=false; bool adj=false; for(int i=0;i<3;i++) if(bs[i]&&bs[i+1]) adj=true; if(!adj){ q.hard=true; return q; } // M free for all c
  for(int i=2;i<=16&&i<(int)s.size();i++) if(s[i]=='0') return q; // known bare inner step in every M: any beta, any delta
  int cnt=0; for(size_t i=0;i<s.size();i++) cnt+=(onR^(i&1))?1:s[i]=='1'; int T1=max(28,cnt+11)+1;
  for(int t=28;t<=T1;t++){ string on(t+4,'1'); string e=s+on; if(!bigOne(e,-1,false,false,0,s,onR,t,bs,par)){ q.hard=true; return q; } if(!bigOne(e,-1,false,true,0,s,onR,t,bs,par)) q.soft.push_back(on+(char)'0');
    int r=0,c10=e.size(); for(int i=0;i<(int)e.size();i++){ r+=(onR^(i&1))?1:e[i]=='1'; if(r==t-10){ c10=i; break; } }
    for(int m=max(0,c10-3-(int)s.size());m<=t+1-7-cnt+2;m++) for(auto&g:REG){ string x=string(m,'1')+g; string f=s+x+string(20,'1'); if(!no3(f)) continue; if(!bigOne(f,0,true,false,0,s,onR,t,bs,par)){ q.hard=true; return q; } if(!bigOne(f,0,false,true,0,s,onR,t,bs,par)) q.soft.push_back(x+string(20,'1')+'0'); } }
  return q; }
int main(int ac,char**av){ int T0=atoi(av[1]),T1=atoi(av[2]),GM=atoi(av[3]); double lim=atof(av[4]); auto env=[](const char*n,int&v){ if(getenv(n)) v=atoi(getenv(n)); }; env("MAXN",MAXN);env("MAXS",MAXS);env("SL",SL);env("SR",SR);env("BR",BR);env("BO",BO);env("BIG",BIG); TB.build(); completeBlocks(14);
 for(int b=0;b<256;b++){ string g="0"; for(int i=0;i<8;i++) g+=(b>>i&1)?'1':'0'; if(no3(g)) REG.push_back(g); }
 int NT_=BIG?1:T1-T0+1; u64 all=(NT_==64?~0ull:(1ull<<NT_)-1); vector<C> cur; for(int m=0;m<2;m++) for(int lf=0;lf<=m;lf++){ cur.push_back({"","",(bool)m,(bool)lf,false,all}); if(lf) cur.push_back({"","",true,true,true,all}); } double t0=omp_get_wtime();
 for(int G=0;G<=GM;G++){ vector<C> nx; bool stop=false; map<int,int> which; long exc=0;
  #pragma omp parallel
  { Blocks B; HitMemo H; Offer OF; unordered_map<string,BigRes> BM;
  #pragma omp for schedule(dynamic,8)
  for(size_t z=0;z<cur.size();z++){ if(stop) continue; if(omp_get_wtime()-t0>lim){stop=true;continue;} if(B.used>12000000){B.mem.clear();B.used=0;} if(H.m.size()>2000000) H.m.clear(); if(BM.size()>500000) BM.clear(); C c=cur[z]; string w=rev(c.l)+(c.mid?'1':'0')+c.r; int v=c.l.size(),W=w.size(); int Rs=c.lf; // step i is on R iff ((i-v)&1)==Rs
    auto sd=[&](int i){ return (((i-v)&1)!=0)==(Rs!=0)?0:1; };
    vector<LC> ls; if(c.end) ls.push_back({false,true,{0,0},""}); else { for(int a=0;a<2;a++) for(int b=0;b<2;b++) ls.push_back({false,false,{a,b},""}); for(int a=0;a<2;a++){ LC q; q.ins=true; q.conc=true; int len=30+a; q.ext=string(len,'1')+'0'; q.p[0]=q.p[1]=a; int d=v+len+1; int s=((d&1)!=0)==(Rs!=0)?0:1; q.p[s]^=1; ls.push_back(q); } }
    int nl=ls.size(); int NC=min(64,2+2*(T1+2)); u64 cm=BIG?1:NC==64?~0ull:(1ull<<NC)-1; vector<array<u64,8>> op(NT_); for(int t=0;t<NT_;t++) for(int q=0;q<8;q++) op[t][q]=q<nl&&(c.open>>t&1)?cm:0;
    // big: classes are only (left class); window must do all right classes
    vector<pair<int,int>> wins; for(int s=1;s<=W;s++) for(int i=max(0,v+1-s);i<=v&&i+s<=W;i++) if(i+s>v&&i+s<=W-(W>v+1?0:0)) wins.push_back({i,i+s});
    bool any=true; for(auto&wn:wins){ if(!any) break; int i=wn.first,j=wn.second; if(v-i>SL||j-1-v>SR) continue; if(W-j<2) continue; // two letters right of B known
      Two Xs=sizes(w.data(),i); string b=w.substr(i,j-i); Two S=sizes(b.data(),j-i); int nb=S.n(); if(nb>MAXN||max(S.s[0],S.s[1])>MAXS) continue; int L=j-i,vv=v-i; int bR,bO; { int vs=(vv&1)^(int)c.lf; bR=S.s[vs]; bO=S.s[!vs]; } if(bR>BR||bO>BO) continue;
      const Trip&T=B.get(b,vv,c.lf); u64 of[2]={~0ull,~0ull}; string px=rev(w.substr(0,i)); if(!c.end){ of[0]=OF.every(px,false); of[1]=OF.every(px,true); } else if(i>0) of[0]=of[1]=OF.closed(px); if(!(of[0]|of[1])) continue;
      int XN[2]={0,0}; for(int a=0;a<i;a++){ int s=sd(a); XN[s]++; if(w[a]=='1') XN[!s]++; } int BN[2]={bR,bO}; string sfx=w.substr(j); bool rone=allones(sfx,0); int r=sd(j-1); bool onR=sd(j)==0;
      auto aok=[&](int a,bool ins){ return (bool)(of[ins]>>(T.F-1-a)&1); };
      bool used=false; any=false;
      for(int q=0;q<nl;q++){ bool ins=ls[q].ins; int xp[2]={(XN[0]+ls[q].p[0])&1,(XN[1]+ls[q].p[1])&1};
        if(BIG){ if(!op[0][q]) continue; int bs[4]={0,0,0,0}; for(int k=0;k<4;k++) if(7+k<T.V) for(int a=0;a<T.F;a++) if(aok(a,ins)) bs[k]|=T.at(a,7+k)&3; int par[2]={(BN[0]+xp[0])&1,(BN[1]+xp[1])&1}; string key=sfx+char('A'+onR); for(int k=0;k<4;k++) key+=char('a'+bs[k]); key+=char('0'+par[0]+2*par[1]); auto it=BM.find(key); if(it==BM.end()) it=BM.emplace(key,bigEval(sfx,onR,bs,par)).first; const BigRes&g=it->second; bool ok=!g.hard; if(ok&&g.soft.size()){ if(!ls[q].conc) ok=false; else for(auto&x:g.soft) if(!inU2(rev(ls[q].ext)+w+x)){ ok=false; break; } else softex=1; }
          if(ok){ op[0][q]=0; used=true; } else any=true; continue; }
        for(int ti=0;ti<NT_;ti++){ u64&o=op[ti][q]; if(!o) continue; int t=T0+ti;
          if(t<T.V){ bool f0=false,f1=false; for(int a=0;a<T.F;a++) if(aok(a,ins)){ u64 m=T.at(a,t); if(!m) continue; f0=true; u64 pl=((T.G-1+xp[r])&1)?~EV:EV; /* depth G-1-q + x_r even */ if(m&pl) f1=true; } u64 set=f1?cm:f0?(rone?cm&~2ull:cm):0; if(o&set){ o&=~set; used=true; } }
          for(int cc=0;cc<T.V&&cc<=t-6&&o;cc++){ int bs=0; for(int a=0;a<T.F;a++) if(aok(a,ins)) bs|=T.at(a,cc)&3; if(!bs) continue; for(u64 x=o;x;x&=x-1){ int k=__builtin_ctzll(x); bool ok=false; for(auto&h:H.get(sfx,onR,t-cc,k)){ if(h.side==2){ ok=true; break; } for(int be=0;be<2;be++) if(bs>>be&1) for(int d=0;d<2;d++) if(h.al>>(2*be+d)&1) if(!h.ins||!((d+BN[h.side]+xp[h.side])&1)) ok=true; if(ok) break; } if(ok){ o&=~(1ull<<k); used=true; } } }
          if(o) any=true; } }
      if(used){
       #pragma omp critical(mx)
       { mxn=max(mxn,nb); mxs=max(mxs,max(bR,bO)); mxl=max(mxl,v-i); mxr=max(mxr,j-1-v); mxR=max(mxR,bR); mxO=max(mxO,bO); } } }
    u64 left=0; long ex=0; for(int ti=0;ti<NT_;ti++) for(int q=0;q<nl;q++) if(op[ti][q]){ bool open=false; if(BIG||!ls[q].conc) open=true; else for(u64 x=op[ti][q];x;x&=x-1){ int k=__builtin_ctzll(x); if(k==0||(k>1&&(k&1))){ open=true; break; } if(!inU2(rev(ls[q].ext)+w+extOf(k,30))){ open=true; break; } ex++; } if(open) left|=1ull<<ti; }
    if(ex){
     #pragma omp atomic
     exc+=ex; }
    if(left){ c.open=left;
     #pragma omp critical(nx)
     { nx.push_back(c); for(int t=0;t<NT_;t++) if(left>>t&1) which[T0+t]++; } } } }
  printf("G %d surroundings %zu open %zu%s excused(U2) %ld  %.0fs | B max nodes %d side %d steps %d/%d vside %d other %d |",G,cur.size(),nx.size(),stop?" STOPPED":"",exc,omp_get_wtime()-t0,mxn,mxs,mxl,mxr,mxR,mxO); if(nx.size()<3000&&!BIG) for(auto&p:which) printf(" t%d:%d",p.first,p.second); puts(""); fflush(stdout);
  if(nx.empty()&&!stop){ printf("CLOSED%s\n",BIG?(softex?" (some concrete words excused by Theorem U2)":" (no word excused)"):""); return 0; } if(stop||G==GM){ for(size_t i=0;i<nx.size()&&i<10;i++) printf("  %s%s[%c]%s lf %d open %llx\n",nx[i].end?"|":"..",rev(nx[i].l).c_str(),nx[i].mid?'1':'0',nx[i].r.c_str(),nx[i].lf,(unsigned long long)nx[i].open); return 1; }
  vector<C> up; for(auto&c:nx) for(char b:{'0','1'}){ C d=c; d.r+=b; if(!no3(rev(d.l)+(d.mid?'1':'0')+d.r)) continue; if(d.end){ up.push_back(d); continue; } for(char a:{'0','1','E'}){ C e=d; if(a=='E'){ if(e.l.empty()) continue; e.end=true; } else e.l+=a; if(no3(rev(e.l)+(e.mid?'1':'0')+e.r)) up.push_back(e); } } cur.swap(up); } }
