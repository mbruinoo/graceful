// Reader B, Lemma 2 (the start): layout L0 or U with X taken exactly.  lemma2 T0 T1 GMAX SECONDS (each t <= 27)   or   lemma2 big C0 GMAX SECONDS
// big: M has at least 18 steps, c = 7..10, B inside the box of section 5 (C0 = 28: every t >= 28);  C0 = 0..7: M has at least 12 steps, c = C0..C0+3, B at most 34 nodes (text, section 5: t = 17 to 27)
// Left of v's step: closed (exactly these letters) or open (at least one more letter; ins = the unknown letters are 1..1 0, gen = anything else). Right: more letters than known; ins = the unknown ones are 1..1 0, gen = anything else.
// D = parity rule from its definition (aprime26 section 2), never from a table of shapes.
#include "blk.h"
#include <omp.h>
static const u64 EV=0x5555555555555555ull; static bool BIG=false,BOX=false; static int C0=7,SMIN=18; static bool T16=false; /* t = 16, C0 = 2: M has at least 11 nodes on R, so 11 steps, and 17 nodes unless M = 01010101010 (c = 5); that value of c is then not used */ static int WMAX=34,LM=getenv("LM")?atoi(getenv("LM")):99; // LM: the left side is not lengthened beyond LM letters (it stays "at least one more letter")
inline int thr(int n){ return n<=38?4:26*n/100-3; }
// is the demand "first on place p, last on place q" allowed? both ends known
static bool allowed(const string&w,int p,int q){ int L=w.size(); Sz S=size_(w); int ls=(L-1)&1; int D=(S.s[0]-1)*(S.s[1]-1); for(int i=0;i<L;i++){ int deg=(i>0)+(i<L-1)+(w[i]=='1'); if(deg!=2) continue; if(i==0) D+=p; else if(i==L-1) D+=q; else if(i==1&&w[0]=='0'&&(p==0||p==S.s[0]-1)) D+=p?S.s[1]-1:0; else if(i==L-2&&w[L-1]=='0'&&(q==0||q==S.s[ls]-1)) D+=q?S.s[!ls]-1:0; else return true; } return !(D&1); }
static bool leafed(const string&s){ return s.find('0')==string::npos; }
static bool inU2(const string&w){ for(int e=0;e<2;e++){ int s=0,m=0; for(size_t i=1;i+1<w.size();i++) if(w[i]=='0'){ s+=(int)(i&1)==e?1:-1; s=max(s,0); m=max(m,s); } if(m<=2) return true; } return false; }
// places offered to the last step of X (x read outward from B)
struct Offer{ map<string,u64> m; Tables&T; Offer(Tables&t):T(t){} 
  u64 closed(const string&x){ if(x.empty()) return ~0ull; Sz S=size_(x); if(S.n()<=NE){ u64 r=0; for(u64 q:T.ends(back(x))) r|=q; return r; } u64 r=(1ull<<min(63,S.s[0]))-1; return x.back()=='0'&&leafed(x.substr(0,x.size()-1))?r&EV:r; } // Statement N
  u64 open(const string&p,bool ins){ Sz S=size_(p); if(S.n()>=17){ u64 r=(1ull<<min(63,S.s[0]))-1; return ins&&leafed(p)?r&EV:r; } string k=p+(ins?'i':'g'); auto it=m.find(k); if(it!=m.end()) return it->second; u64 r=~0ull; bool z=p.size()>=2&&p.substr(p.size()-2)=="00"; if(ins){ if(!z) r&=closed(p+'0'); r&=open(p+'1',true); } else { if(!z) r&=open(p+'0',true)&open(p+'0',false); r&=closed(p+'1')&open(p+'1',false); } return m[k]=r; } };
// t >= 28: which b in {0,1} may the place of f take, for the class of the right side? M starts at rr[0], last step on side l; zf = is l the side of M's first step; rho = parity of (nodes of B and X on side l)
// returns mask of b; star = true if for one value of c only b = 0 may be left (M = 1^k 0)
static int rightBig(const string&rr,bool ins,bool lIsFirst,int rho,bool&star){ star=false; size_t z=0; while(z<rr.size()&&rr[z]=='0') z++; if(z==rr.size()) return -1; size_t p=rr.find('0',z); // p+1 = number of steps up to the next bare step
  bool known=p!=string::npos; if(z==0&&!(known&&p+1<SMIN)) star=true; if(!ins||known) return 3;
  star=false; int k1=lIsFirst?0:1; /* k-1 mod 2, k = steps of M */ int r=0; for(int b=0;b<2;b++){ // depth of M's far end + rho must be even
    if(z==0){ if(((b+k1+rho)&1)==0) r|=1<<b; }        // 1^k: D = b + far + (k-1)
    if(z==1){ if((rho&1)==0) r|=1<<b; }               // 0 1^(k-1): far end even
    if(z==2){ if(b==1||((k1+1+rho)&1)==0) r|=1<<b; }  // 0 0 1^(k-2), b = 0: far = k mod 2 
  } return r; }
struct C{ string l,r; bool closed; int lf; };
int main(int ac,char**av){ baseTables(); BIG=!strcmp(av[1],"big"); int T0=BIG?28:atoi(av[1]),T1=BIG?28:atoi(av[2]),GM=atoi(av[3]); double lim=atof(av[4]); if(BIG){ int k=atoi(av[2]); BOX=k==28; C0=BOX?7:k; SMIN=BOX?18:12; T16=getenv("T16")!=0; if(T16){ NEED(C0==2); SMIN=11; } } int bad=0;
 { // the closed forms above against the definition
  for(int k=11;k<=23;k++) for(string h:{"","0","00"}){ string M=h+string(k-h.size(),'1'); Sz S=size_(M); int G=S.s[(k-1)&1]; for(int b=0;b<2;b++) for(int d=4;d<6;d++){ bool a=allowed(M,S.s[0]-1-b,G-1-d); bool f=h==""?!((b+d+k-1)&1):h=="0"?!(d&1):(b==1||!((d+k)&1)); NEED(a==f); } } 
  for(int k=11;k<=23;k++) for(string h:{"0","00"}) for(int b=0;b<2;b++) for(int d=4;d<6;d++){ string M=h+string(k,'1')+"0"; Sz S=size_(M); NEED(allowed(M,S.s[0]-1-b,S.s[(M.size()-1)&1]-1-d)); }
  for(int k=11;k<=23;k++) for(int b=0;b<2;b++) for(int d=4;d<6;d++){ string M=string(k,'1')+"0"; Sz S=size_(M); NEED(allowed(M,S.s[0]-1-b,S.s[k&1]-1-d)==(b==0)); } }
 #pragma omp parallel for schedule(dynamic,1) if(!BIG)
 for(int t=T0;t<=T1;t++){ double t0=omp_get_wtime(); vector<C> cur; for(char m:{'0','1'}) for(int lf=0;lf<=(m=='1');lf++) for(int cl=0;cl<2;cl++) if(!(cl&&!lf)) cur.push_back({"",string(1,m),(bool)cl,lf}); int mx[5]={}; string log; bool done=false; // v = the node of the first step: Statement N
  for(int G=0;G<=GM&&!done;G++){ vector<C> nx; bool stop=false;
   #pragma omp parallel if(BIG)
   { Tables T; Offer O(T); int my[5]={};
   #pragma omp for schedule(dynamic,16)
   for(size_t zz=0;zz<cur.size();zz++){ if(stop) continue; if(omp_get_wtime()-t0>lim){ stop=true; continue; } T.trim(); const C&c=cur[zz]; string w=back(c.l)+c.r; int v=c.l.size(); bool u2=inU2("1"+w+"1"); // side 0 = v's side
     auto sd=[&](int i){ return ((i-v)&1)^c.lf; }; int xh[2]={0,0}; for(int i=0;i<v;i++){ xh[sd(i)]++; if(w[i]=='1') xh[!sd(i)]++; }
     // classes: left ins/gen, right ins/gen, parity of X^ on both sides, and for t >= 28 the wanted side l
     vector<array<int,5>> cl; for(int Li=0;Li<2;Li++) for(int Ri=0;Ri<2;Ri++) for(int a=0;a<2;a++) for(int b=0;b<2;b++) for(int l=0;l<(BIG?2:1);l++){ if(c.closed&&(Li||a!=(xh[0]&1)||b!=(xh[1]&1))) continue; if((c.closed||Li)&&Ri&&u2) continue; 
        if(Li){ bool can=false; for(int e=0;e<2;e++){ int q[2]={xh[0],xh[1]}; for(int i=1;i<=e+1;i++){ int s=sd(-i); q[s]++; if(i<=e) q[!s]++; } if((q[0]&1)==a&&(q[1]&1)==b) can=true; } if(!can) continue; } cl.push_back({Li,Ri,a,b,l}); }
     int N=w.size(); for(int s=1;s<=N&&cl.size();s++) for(int i=max(0,v+1-s);i<=v&&i+s<N&&cl.size();i++){ int j=i+s,g=v-i,h=j-1-v; if(BOX&&(g>11||h>18)) continue; string b=w.substr(i,s),rr=w.substr(j); Sz S=size_(b); int vs=(g+c.lf)&1; int bn[2]={S.s[vs],S.s[!vs]}; if(BOX?(bn[0]>15||bn[1]>21):S.n()>WMAX) continue; if(BIG&&bn[0]<C0+3) continue;
        string px=back(w.substr(0,i)); u64 of[2]; if(c.closed) of[0]=of[1]=O.closed(px); else { of[0]=O.open(px,false); of[1]=O.open(px,true); } if(!(of[0]|of[1])) continue; const auto&B=T.block(b,g,c.lf); int gn[2]={0,0}; for(int q=i;q<v;q++){ gn[sd(q)]++; if(w[q]=='1') gn[!sd(q)]++; }
        auto lastOf=[&](int cc,int Li){ u64 m=0; for(int a=0;a<B.F;a++) if(of[Li]>>min(63,B.F-1-a)&1) m|=B.at(a,cc); return m; }; bool any=false; int fs=sd(j-1);
        u64 L[2][64]; if(!BIG) for(int q=0;q<2;q++) for(int cc=0;cc<B.V;cc++) L[q][cc]=lastOf(cc,q);
        for(size_t q=0;q<cl.size();){ auto [Li,Ri,a,bb,l]=cl[q]; int xp[2]={(a+gn[0])&1,(bb+gn[1])&1}; bool ok=false;
          if(BIG){ bool star; int R=rightBig(rr,Ri,sd(j)==l,(bn[l]+xp[l])&1,star); if(R>0){ int n=0,n0=0; for(int cc=C0;cc<=C0+3&&cc<B.V;cc++){ u64 m=lastOf(cc,Li)&3&R; n+=m!=0; n0+=m&1; } ok=star?(n==4||n0>=3):n>=3; if(T16&&ok){ const string e="01010101010"; size_t k=min(rr.size(),e.size()); if(rr.compare(0,k,e,0,k)==0){ int m3=0; for(int cc=2;cc<=4&&cc<B.V;cc++) m3+=(lastOf(cc,Li)&3&R)!=0; ok=m3==3; } } } /* M = 1^k 0 still allows b = 0 */ }
          else { bool insY=Ri&&leafed(rr); if(t<B.V){ u64 m=L[Li][t]; if(insY){ int need=(B.G-1+xp[fs])&1; m&=need?~EV:EV; } if(m) ok=true; } // U: Y takes the place (depth of f) + x_f
            int rn=0,on=0; for(int e=j;e<N-1&&!ok;e++){ int se=sd(e); (se?on:rn)++; if(w[e]=='1') (se?rn:on)++; int cc=t-rn; if(cc<0) break; if(cc>=B.V||rn+on<17) continue; u64 m=L[Li][cc]&3; if(!m) continue; string M=w.substr(j,e-j+1); Sz Z=size_(M); int ml=se?on:rn,mu=thr(rn+on); if(ml<mu+3) continue; bool iY=Ri&&leafed(w.substr(e+1)); for(int be=0;be<2;be++) if(m>>be&1) for(int d=mu;d<=mu+1;d++) if((!iY||!((d+bn[se]+xp[se])&1))&&allowed(M,Z.s[0]-1-be,ml-1-d)) ok=true; } }
          if(ok){ any=true; cl[q]=cl.back(); cl.pop_back(); } else q++; }
        if(any){ my[0]=max(my[0],S.n()); my[1]=max(my[1],bn[0]); my[2]=max(my[2],bn[1]); my[3]=max(my[3],g); my[4]=max(my[4],h); } }
     if(cl.size()){
      #pragma omp critical(nx)
      nx.push_back(c); } }
   #pragma omp critical(mx)
   for(int q=0;q<5;q++) mx[q]=max(mx[q],my[q]); }
   log+=" "+to_string(G)+":"+to_string(nx.size()); if(nx.empty()&&!stop){ log+=" CLOSED"; done=true; break; } if(stop||G==GM){ log+=stop?" OPEN (time)":" OPEN"; for(size_t i=0;i<nx.size()&&i<6;i++) log+="\n    "+string(nx[i].closed?"|":"..")+back(nx[i].l)+"["+nx[i].r[0]+"]"+nx[i].r.substr(1)+" leaf "+to_string(nx[i].lf); break; }
   vector<C> up; for(auto&c:nx) for(char b:{'0','1'}){ string r=c.r+b; if((back(c.l)+r).find("000")!=string::npos) continue; if(c.closed||(int)c.l.size()>=LM){ up.push_back({c.l,r,c.closed,c.lf}); continue; } for(char a:{'0','1'}) if((a+back(c.l)+r).find("000")==string::npos) for(int cl=0;cl<2;cl++) up.push_back({c.l+a,r,(bool)cl,c.lf}); } cur.swap(up); }
  #pragma omp critical(out)
  { if(!done) bad++; printf("%s%d:%s | largest window: %d nodes, %d on v's side, %d on the other, %d steps left, %d right (%.0f s)\n",BIG?(BOX?"t >= ":"C0 = "):"t = ",BIG&&!BOX?C0:t,log.c_str(),mx[0],mx[1],mx[2],mx[3],mx[4],omp_get_wtime()-t0); fflush(stdout); } }
 return bad; }
