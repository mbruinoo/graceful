// Evidence for the slip in lemma3.cpp ('inf' mode): the WRITER's own function kappas (copied from src/catpos/inner4/lemma3.cpp) at t = 13, 14, 15, 16. Not an independent program.
// LEMMA 3 (small t, both sides long). For every surroundings of v and every t: one of  (f on O and its partner) or (f on R and its partner) leaves no gap (INNER4.md, section 4.3).
// kappa = largest number such that the layout works as soon as  (nodes of the lower side before v's step) - (nodes of the other side after it) <= kappa.
// lemma3 T0 T1 G1 SECONDS     each t in T0..T1 with layouts U and I;    lemma3 13 inf G1 SECONDS   every t >= 13 with layout I alone
#include "../../../../src/catpos/inner4/pieces.h"
static int WM=34; static const int NO=-1000;
struct C{ string w; int lf; };
// the surplus of one side over the other in bare steps is at most 2 in every stretch, for one of the two namings: Theorem U2
static bool classU(const string&w){ for(int e=0;e<2;e++){ int s=0,m=0; for(size_t i=0;i<w.size();i++){ s=max(0,s+(w[i]=='1'?0:(int)(i&1)==e?1:-1)); m=max(m,s); } if(m<=2) return true; } return false; }
static bool leafed(const string&o){ return o.find('0')==string::npos; }
// K[Lall][Rall][kind][q]: Lall = the unknown part on the left is 0 1 1 .. 1 (read from the end of the word); kind 0: f on O, 1: f on R;
// q = parity of the number of nodes on f's side before v's step. If Y = 1 .. 1 0, its first step needs an even place, and this fixes the parity of the place of f in B.
static void kappas(const string&w,int G,int lf,int t,bool useU,Blocks&B,int K[2][2][2][2]){ int J[2][2][2][2]; for(auto&a:J)for(auto&b:a)for(auto&c:b)for(int&d:c) d=NO; map<int,int> third[2][2][2][2]; // [Lall][Rall][p][kind]: position of the far end of M -> kappa
  for(int g=0;g<G;g++) for(int h=0;h<G;h++){ string b=w.substr(G-g,g+h+1); int L=b.size(); Sz S=sizes(b.data(),L); if(S.n()>WM) continue; int vs=(g+lf)&1,fs=(L-1)&1,kind=fs==vs; Sz gs=sizes(b.data(),g); Sz a1=sizes(b.data(),g+1); int hs[2]={S.s[0]-a1.s[0],S.s[1]-a1.s[1]}; // nodes after v's step, by side
    const Blk&T=B.get(b,g,lf); bool nf=true; for(int i=1;i<L-1;i++) if(b[i]=='0'&&i!=g) nf=false; if(g>0&&b[0]=='0') nf=false; if(h>0&&b[L-1]=='0') nf=false; string lo(w.rbegin()+(G+1+g),w.rend()),ro=w.substr(G+h+1); bool ll=leafed(lo),rl=leafed(ro);
    auto dep=[&](u64 z,int pf){ u64 y=z&(pf?0xAAAAAAAAAAAAAAAAull:0x5555555555555555ull); return y?T.G-1-(63-__builtin_clzll(y)):999; };
    int base=kind?gs.s[vs]-hs[1-vs]-1:gs.s[1-vs]-hs[vs]-1;
    if(useU&&t<=CX){ int m[2][2]={{999,999},{999,999}}; for(int a=0;a<T.F;a++) if(u64 z=T.at(a,t)) for(int pf=0;pf<2;pf++){ int da=(T.F-1-a)&1; m[da][pf]=min(m[da][pf],dep(z,pf)); } // by parity of the DEPTH of e: it is the place asked of X
      for(int La=0;La<2;La++) for(int Ra=0;Ra<2;Ra++) for(int q=0;q<2;q++){ bool fe=La&&ll,ff=Ra&&rl; int p=(q+gs.s[fs]+T.G-1)&1; /* depth of f + (nodes of X on f's side) even */ int x=999; for(int da=0;da<2;da++) for(int pf=0;pf<2;pf++) if((!fe||da==0)&&(!ff||pf==p)) x=min(x,m[da][pf]); if(x<999) J[La][Ra][q][kind]=max(J[La][Ra][q][kind],base-x); } }
    if(T.F>=2) for(int c=0;c<=CX&&c<T.V;c++){ int need=t-c; if(need<2) continue; int r=0,o=0; size_t k=0; for(;k<lo.size()&&r<need;k++){ bool on=((g+1+k)&1)==(lf?1u:0u); int dr=on||lo[k]=='1',dO=!on||lo[k]=='1'; r+=dr; o+=dO; } bool exact=r==need; int mO=exact?o:o+(need-r)/2; if(need+mO<17) continue; string M=lo.substr(0,k); // known letters of M, read outward
        if(M[0]=='0'&&leafed(M.substr(1))) continue; bool fr=false; for(size_t i=2;i<M.size();i++) if(M[i]=='0'&&(!exact||i+3<=M.size())) fr=true; bool fe=!fr; int m[2][2]={{999,999},{999,999}}; for(int a=0;a<2;a++) if(u64 z=T.at(a,c)) for(int pf=0;pf<2;pf++) m[a][pf]=dep(z,pf);
        for(int Ra=0;Ra<2;Ra++) for(int p=0;p<2;p++){ bool ff=Ra&&rl; bool kn=kind||exact; int pp=(p+gs.s[fs]+(kind?need:mO)+T.G-1)&1; auto best=[&](int a){ return !ff?min(m[a][0],m[a][1]):kn?m[a][pp]:max(m[a][0],m[a][1]); }; int bs=base+(kind?need:mO); if(fe&&ff&&nf&&leafed(M)){ int x=min(best(0),best(1)); if(x<999) for(int La=0;La<2;La++){ auto&q=third[La][Ra][p][kind]; int key=gs.s[vs]-c; auto it=q.find(key); if(it==q.end()||it->second<bs-x) q[key]=bs-x; } continue; }
          if(fe&&ff&&nf) continue; int x=fe?max(best(0),best(1)):min(best(0),best(1)); if(x<999) for(int La=0;La<2;La++) J[La][Ra][p][kind]=max(J[La][Ra][p][kind],bs-x); } } }

  for(int La=0;La<2;La++) for(int Ra=0;Ra<2;Ra++) for(int kd=0;kd<2;kd++) for(int p=0;p<2;p++){ auto&q=third[La][Ra][p][kd]; if(q.size()>=3){ vector<int> v; for(auto&x:q) v.push_back(x.second); sort(v.rbegin(),v.rend()); J[La][Ra][p][kd]=max(J[La][Ra][p][kd],v[2]); } K[La][Ra][kd][p]=J[La][Ra][p][kd]; } }
// P = (O-nodes before v's step) - (R-nodes after it), Q = (R-nodes before) - (O-nodes after). A layout and its partner leave a gap at P if k1 < P < -k2.
static bool gap(int k1,int k2,int par){ int d=k1+1; if((d-par)&1) d++; return d<-k2; }
// parities (R-nodes, O-nodes) possible on one side of v's step: known letters o (outward), then, if all=true, 1 1 .. 1 0; otherwise anything
static vector<array<int,2>> parities(const string&o,int lf,bool all){ vector<array<int,2>> r; if(!all) return {{0,0},{0,1},{1,0},{1,1}}; for(int j=0;j<2;j++){ string z=o+string(j,'1')+"0"; int n[2]={0,0}; for(size_t k=0;k<z.size();k++){ int onO=((k+1+lf)&1); n[onO]++; if(z[k]=='1') n[1-onO]++; } r.push_back({n[0]&1,n[1]&1}); } return r; }
int main_old(int ac,char**av){ int T0=atoi(av[1]); bool inf=!strcmp(av[2],"inf"); int T1=inf?T0:atoi(av[2]),G1=atoi(av[3]); double lim=atof(av[4]); CX=inf?13:max(10,T1); if(getenv("WM")) WM=atoi(getenv("WM")); int G0=4; TB.build(); smallBlocks(); int bad=0;
  for(int t=T0;t<=T1;t++){ double t0=omp_get_wtime(); vector<C> cur; function<void(string&)> gen=[&](string&s){ if((int)s.size()==2*G0+1){ cur.push_back({s,0}); if(s[G0]=='1') cur.push_back({s,1}); return; } for(char c:{'0','1'}){ s.push_back(c); if(ok3(s)) gen(s); s.pop_back(); } }; string s0; gen(s0); printf(inf?"every t >= %d:":"t = %d:",t);
    for(int G=G0;;G++){ vector<C> nx; bool stop=false;
      #pragma omp parallel
      { Blocks B;
      #pragma omp for schedule(dynamic,8)
      for(size_t i=0;i<cur.size();i++){ bool open=true; if(stop||omp_get_wtime()-t0>lim) stop=true; else { B.trim(); const C&c=cur[i]; int a[2][2][2][2],b[2][2][2][2]; kappas(c.w,G,c.lf,t,!inf,B,a); string r(c.w.rbegin(),c.w.rend()); kappas(r,G,c.lf,t,!inf,B,b); bool thm=classU(c.w); open=false;
          for(int La=0;La<2;La++) for(int Ra=0;Ra<2;Ra++){ if(La&&Ra&&thm) continue; /* all bare steps are known: a word of Theorem U2 */ string lo(c.w.rbegin()+G+1,c.w.rend()),ro=c.w.substr(G+1); for(auto&x:parities(lo,c.lf,La)) for(auto&y:parities(ro,c.lf,Ra)) if(gap(a[La][Ra][0][x[1]],b[Ra][La][1][y[0]],x[1]+y[0])&&gap(a[La][Ra][1][x[0]],b[Ra][La][0][y[1]],x[0]+y[1])) open=true; } }
        if(open){
        #pragma omp critical
        nx.push_back(cur[i]); } } }
      printf(" %d:%zu",G,nx.size()); fflush(stdout); if(nx.empty()){ printf(" CLOSED"); break; } if(stop||G==G1){ printf(" OPEN%s e.g. %s leaf %d",stop?" (time)":"",nx[0].w.c_str(),nx[0].lf); bad++; break; }
      vector<C> up; for(auto&c:nx) for(char a:{'0','1'}) for(char b:{'0','1'}){ string w=a+c.w+b; if(!w.compare(0,3,"000")||!w.compare(w.size()-3,3,"000")) continue; up.push_back({w,c.lf}); } cur.swap(up); }
    printf(" (%.0f s)\n",omp_get_wtime()-t0); fflush(stdout); } return bad; }
int main(){ CX=13; TB.build(); smallBlocks(); Blocks B; int G=4; long n=0,dec[4]={}; map<int,int> open; vector<string> W; function<void(string&)> gen=[&](string&s){ if((int)s.size()==2*G+1){ W.push_back(s); return; } for(char c:{'0','1'}){ s.push_back(c); if(ok3(s)) gen(s); s.pop_back(); } }; string s0; gen(s0);
 for(auto&w:W) for(int lf=0;lf<=(w[G]=='1');lf++){ int K[4][2][2][2][2]; for(int d=0;d<4;d++) kappas(w,G,lf,13+d,false,B,K[d]); for(int L=0;L<2;L++)for(int R=0;R<2;R++)for(int k=0;k<2;k++)for(int q=0;q<2;q++){ n++; for(int d=1;d<4;d++) if(K[d][L][R][k][q]<K[0][L][R][k][q]){ if(dec[d]++<2) printf("%s lf %d La %d Ra %d kind %d q %d: t=13 %d, t=%d %d\n",w.c_str(),lf,L,R,k,q,K[0][L][R][k][q],13+d,K[d][L][R][k][q]); } }
  string r(w.rbegin(),w.rend()); }
 printf("entries %ld, smaller than at 13: t=14 %ld t=15 %ld t=16 %ld\n",n,dec[1],dec[2],dec[3]); }
