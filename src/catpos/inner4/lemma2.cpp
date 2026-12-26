// LEMMA 2 (the start). Left of v's step: a letters and then the word begins (closed), or at least G letters (open). Right of it: the word is as long as we like.
// Layout L0: X B M Y with M < B < X < Y, place of v = m_R + c.   Layout U: X B Y with B < X < Y, place of v = c.
// Asked of X (its last step): a place ᾱ = depth of the first step of B. Asked of Y: L0 one of two consecutive places, U the place (depth of the last step of B) + x_f.
// lemma2 T0 T1 G1 SECONDS : for each t, some window and some c work (L0 or U).    lemma2 big G1 SECONDS : some window works with L0 for at least 3 of c = 7, 8, 9, 10, whatever t >= 28.
#include "pieces.h"
static int WM=40; struct C{ string l,r; bool closed; int lf; }; // l is written outward from v's step
static bool classU(const string&w){ for(int e=0;e<2;e++){ int s=0,m=0; for(size_t i=0;i<w.size();i++){ s=max(0,s+(w[i]=='1'?0:(int)(i&1)==e?1:-1)); m=max(m,s); } if(m<=2) return true; } return false; }
static bool leafed(const string&o){ return o.find('0')==string::npos; }
// M (read away from B), first step at depth be = 0 or 1, far end not extreme. Y1: Y = 1..1 0, which takes even places only.
// 3 = excluded (1^k 0 with be = 1; for given B this is one value of c at most), 1 = fine, 2 = M picks the parity of the depth of its far end and Y insists. In case 2 that depth is = be for M = 1^k and even for 0 1^k and 0 0 1^k (text, section 3).
static int mok(const string&M,bool Y1,int be){ int k=M.size(); for(int i=1;i<k-1;i++) if(M[i]=='0'&&!(i==1&&M[0]=='0'&&be==0)) return 1; // free
  if(M[k-1]=='1') return Y1?2:1; return M[0]=='1'&&be==1?3:1; /* 1^k 0 */ }
static int beyond(const string&m,bool Ra,int be){ if(Ra) return mok(m+"11",true,be); return max({mok(m+"1",false,be),mok(m+"0",true,be)==3?3:1,mok(m+"10",true,be)==3?3:1}); }
// places offered by the last step of X, as a mask over 0..63; xw is X in word order
static u64 offer(const string&xw,bool closed,bool La);
// open X = p (outward from B) followed by at least one more letter. La: the unknown part is 1..1 0 (0 included); otherwise it is anything else.
// every(p,La) = places offered by EVERY such X: complete tables below 18 nodes, Statement N from 18 nodes on (places 0..5 always exist there).
static map<pair<string,bool>,u64> EV;
static u64 every(const string&p,bool La){ Sz S=sizes(p.data(),p.size()); if(S.n()>=17){ int k=max(6,S.s[0]); u64 m=(1ull<<k)-1; return La&&leafed(p)?m&0x5555555555555555ull:m; }
  auto key=make_pair(p,La); u64 r=~0ull; bool hit=false;
  #pragma omp critical(ev)
  { auto it=EV.find(key); if(it!=EV.end()){ r=it->second; hit=true; } }
  if(hit) return r; for(char a:{'0','1'}){ string q=p+a; if(!ok3(q)) continue; string w(q.rbegin(),q.rend()); if(La){ r&=a=='0'?offer(w,true,false):every(q,true); } else { r&=every(q,false); if(a=='0') r&=every(q,true); else r&=offer(w,true,false); } }
  #pragma omp critical(ev)
  EV[key]=r; return r; }
static u64 offer(const string&xw,bool closed,bool La){ int L=xw.size(); if(closed){ if(!L) return ~0ull; Sz S=sizes(xw.data(),L); if(S.n()<=NP) return TB.last(xw.data(),L); u64 m=(1ull<<S.s[(L-1)&1])-1; return xw[0]=='0'&&leafed(xw.substr(1))?m&0x5555555555555555ull:m; }
  string p(xw.rbegin(),xw.rend()); return every(p,La); }
struct Best{ int n=0,R=0,O=0,g=0,h=0; };
int main(int ac,char**av){ bool big=!strcmp(av[1],"big"); int T0=big?28:atoi(av[1]),T1=big?28:atoi(av[2]),G1=atoi(av[big?2:3]); double lim=atof(av[big?3:4]); if(getenv("WM")) WM=atoi(getenv("WM")); CX=big?10:max(10,T1); if(getenv("CMAX")) CX=atoi(getenv("CMAX")); TB.build(); smallBlocks(); int bad=0;
  for(int t=T0;t<=T1;t++){ double t0=omp_get_wtime(); vector<C> cur; const int G0=3; words(0,[&](const string&){}); function<void(string,string)> gr=[&](string l,string r){ if((int)r.size()==G0+1){ string all(l.rbegin(),l.rend()); all+=r; if(!ok3(all)) return; for(int cl=0;cl<2;cl++){ if(!cl&&(int)l.size()<G0) continue; for(int lf=0;lf<=(r[0]=='1');lf++) if(!(cl&&l.empty()&&!lf)) cur.push_back({l,r,(bool)cl,lf}); } return; } for(char c:{'0','1'}) gr(l,r+c); };
    for(int a=0;a<=G0;a++) for(int m=0;m<1<<a;m++){ string l; for(int i=0;i<a;i++) l+=char('0'+(m>>i&1)); gr(l,""); } Best mx; if(big) printf("big:"); else printf("t = %d:",t);
    for(int G=G0;;G++){ vector<C> nx; bool stop=false;
      #pragma omp parallel
      { Blocks B; Best my;
      #pragma omp for schedule(dynamic,8)
      for(size_t i=0;i<cur.size();i++){ const C&c=cur[i]; bool open=true; if(stop||omp_get_wtime()-t0>lim) stop=true; else { B.trim(); string left(c.l.rbegin(),c.l.rend()),w=left+c.r; int v=left.size(),N=w.size(); bool thm=classU(w); u64 want=0; /* outcomes: La, Ra, parities of the nodes before v's step on v's side and on the other, parity of t (big only) */
          int XV=0,XO=0; for(int k=0;k<v;k++){ bool on=((v-k)&1)==(c.lf?1:0); XV+=on||w[k]=='1'; XO+=!on||w[k]=='1'; }
          for(int o=0;o<32;o++){ int La=o&1,Ra=o>>1&1,pV=o>>2&1,pO=o>>3&1,tt=o>>4; if(!big&&tt!=(t&1)) continue; if(c.closed&&(La||pV!=(XV&1)||pO!=(XO&1))) continue; if((c.closed||La)&&Ra&&thm) continue;
            if(La){ bool can=false; for(int i=0;i<2;i++){ bool on=((v+i+1)&1)==(c.lf?1:0); if(((XV+i+on)&1)==pV&&((XO+i+!on)&1)==pO) can=true; } if(!can) continue; } want|=1ull<<o; }
          for(int s=0;s<=2*G&&want;s++) for(int g=max(0,s-(N-v-2));g<=min(v,s)&&want;g++){ int h=s-g; string x=w.substr(0,v-g),b=w.substr(v-g,s+1),r=w.substr(v+h+1); if(r.empty()) continue; int L=s+1; Sz S=sizes(b.data(),L); if(S.n()>WM) continue; u64 of[2]={offer(x,c.closed,0),offer(x,c.closed,1)}; if(!of[0]&&!of[1]) continue; const Blk&T=B.get(b,g,c.lf); int vs=(g+c.lf)&1,fs=(L-1)&1; u64 take=0; Sz gs=sizes(b.data(),g); int bn[2]={S.s[vs],S.s[1-vs]},gn[2]={gs.s[vs],gs.s[1-vs]}; /* v's side first */
            auto betas=[&](int cc,int La){ u64 z=0; for(int a=0;a<T.F;a++){ int da=T.F-1-a; if(da<64&&(of[La]>>da&1)) z|=T.at(a,cc); } return z; };
            for(int o=0;o<32;o++) if(want>>o&1){ int La=o&1,Ra=o>>1&1,tt=o>>4,good=0,mst=0; int xp[2]={((o>>2&1)+gn[0])&1,((o>>3&1)+gn[1])&1}; /* parities of the nodes of X */
              if(!big&&t<=CX&&t<T.V){ u64 z=betas(t,La); if(z){ bool ins=Ra&&leafed(r); if(!ins) good=9; else { bool p[2]={}; for(int q=0;q<T.G;q++) if(z>>q&1) p[(T.G-1-q)&1]=true; if(p[xp[fs!=vs]]) good=9; } } }
              for(int cc=big?7:0;cc<=min(CX,big?10:t-1)&&good<9;cc++){ if(cc>=T.V) break; u64 z=betas(cc,La)&3; if(!z) continue; bool ok=false,most=false; int need=big?18:t-cc; for(int be=0;be<2&&!ok;be++) if(z>>be&1){ int R=0,O=0; bool all=true,ended=false,exc=false;
                  auto judge=[&](int q,int K,const string&M){ if(q==3){ exc=true; return big; } if(q<2) return q==1; int l=((h+K)&1)==(c.lf?1:0)?0:1; /* side of M's last step, 0 = v's */ return !((M[0]=='1'?be:0)+bn[l]+xp[l]&1); }; // K letters in M
                  for(size_t k=0;k<r.size()&&all;k++){ bool onR=((h+1+k)&1)==(c.lf?1u:0u); int dR=onR||r[k]=='1',dO=!onR||r[k]=='1'; R+=dR; O+=dO; if(big?R>=need:R==need){ string M=r.substr(0,k+1),y=r.substr(k+1); if(y.empty()){ all=false; break; } bool Y1=Ra&&leafed(y); int q=mok(M,Y1,be); if(big){ if(q==2&&((R^cc^tt)&1)) continue; /* t - c has the other parity: M does not end here */ if(!judge(q,k+1,M)) all=false; } else { ended=true; int n=R+O,ml=onR?R:O; all=n>=17&&ml>=(n<=38?4:26*n/100-3)+3&&judge(q,k+1,M); break; } } else if(!big&&R>need){ all=false; break; } }
                  if(!ended&&all){ int lb=O+max(0,(need-R-1)/2); if(!big&&(min(need,lb)<7||need+lb<17)) all=false; else { int q=beyond(r,Ra,be); int K=r.size()+(big?((R^cc^tt)&1):need-R); all=judge(q,K,r); } } if(all){ most=true; if(!exc) ok=true; } } if(ok) good+=big?1:9; if(most) mst++; }
              if(good>=(big?3:1)||mst==4) take|=1ull<<o; }
            if(take){ want&=~take; my.n=max(my.n,S.n()); my.R=max(my.R,S.s[vs]); my.O=max(my.O,S.s[1-vs]); my.g=max(my.g,g); my.h=max(my.h,h); } }
          open=want; }
        if(open){
        #pragma omp critical
        nx.push_back(c); } }
      #pragma omp critical
      { mx.n=max(mx.n,my.n); mx.R=max(mx.R,my.R); mx.O=max(mx.O,my.O); mx.g=max(mx.g,my.g); mx.h=max(mx.h,my.h); } }
      printf(" %d:%zu",G,nx.size()); fflush(stdout); if(nx.empty()){ printf(" CLOSED"); break; } if(stop||G==G1){ printf(" OPEN%s",stop?" (time)":""); for(size_t i=0;i<nx.size()&&i<12;i++) printf("\n   %s%s [%c] %s leaf %d",nx[i].closed?"":"..",string(nx[i].l.rbegin(),nx[i].l.rend()).c_str(),nx[i].r[0],nx[i].r.substr(1).c_str(),nx[i].lf); bad++; break; }
      vector<C> up; for(auto&c:nx) for(char b:{'0','1'}){ string r=c.r+b; if(!r.compare(r.size()-3,3,"000")) continue; if(c.closed){ up.push_back({c.l,r,true,c.lf}); continue; } for(char a:{'0','1'}){ string l=c.l+a; if(l.size()>=3&&!l.compare(l.size()-3,3,"000")) continue; up.push_back({l,r,false,c.lf}); up.push_back({l,r,true,c.lf}); } } cur.swap(up); }
    printf("  | B: %d nodes, R %d, O %d, left %d, right %d steps (%.0f s)\n",mx.n,mx.R,mx.O,mx.g,mx.h,omp_get_wtime()-t0); fflush(stdout); } return bad; }
