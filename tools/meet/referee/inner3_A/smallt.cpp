// Small t in a large tree where |X|, |Y'|, R, O are nearly equal (THE case left to U and I by INNER3 section 2, item 4), for all surroundings of v.
// U: B < X < Y, c = t. f on O works if |X| <= R + g1, g1 = g_O - h_R - 1 - dep; f on R if |X| <= O + g2, g2 = g_R - h_O - 1 - dep (|X| = nodes before v's step, g = nodes of B before that step, h = the rest of B, dep = depth of f).
// I: M < B < X < Y, M = the m steps left of B with t - c nodes of R (14 nodes or more; M inside the known letters), alpha <= 1: the same with g + M in place of g, as X lies above both and Y above all: g1 = g_O + M_O - h_R - 1 - dep.
// Mirror: g3, g4. As |X| + |Y'| = R + O - 1 - l (l = 1 if v's step is leafed), some choice works for every R, O as soon as max(g1+g4, g2+g3) >= -2 - l.
// Parity: worst case over the parity wanted at f (Y may be 1^j 0) and, for U, at e (X may be 0 1^i) at the same time: every allowed pair must be there with depth <= dep. For I the worst parity at f only, for each alpha allowed by M: M is asked with its real letters: far end depth d from the lowest two values of both parities allowed.
// smallt T0 T1 G0 G1 SECONDS [sample 0..1]
#include "base.h"
struct C{ string w; int lf; };
static int MAXN=30,MLO=14,LONG=0; // LONG=1: layout I alone, for EVERY t >= the given one; LONG=2: this and U, and I with M inside the known letters, for the given t: letters of M outside the known ones are taken at their worst (O-nodes >= half of the R-nodes)
static bool okA(const string&m,int p,int q){ Two S=sizes(m.data(),m.size()); if(S.n()<=NT) return TB.row(m.data(),m.size())[p]>>q&1; return claimA(m.data(),m.size(),S,p,q); }
static void best(const string&w,int G,int lf,int t,Blocks&B,int out[2]){ // out[0]: f on O, out[1]: f on R ; -99 none
  out[0]=out[1]=-99; for(int g=0;g<=G;g++) for(int h=0;h<=G;h++){ string b=w.substr(G-g,g+h+1); int L=b.size(); Two S=sizes(b.data(),L); if(S.n()>MAXN||L<1) continue; int vs=(g&1)^lf,fs=(L-1)&1; int gs[2]={0,0}; for(int i=0;i<g;i++){ gs[i&1]++; if(b[i]=='1') gs[!(i&1)]++; } int hs[2]={S.s[0]-gs[0],S.s[1]-gs[1]}; int kind=fs==vs; const Trip&T=B.get(b,g,lf); int pw=kind?gs[vs]-hs[!vs]-1:gs[!vs]-hs[vs]-1;
      bool fr=false; for(int i=1;i<L-1;i++) if(b[i]=='0'&&(i!=g||lf)) fr=true; bool vb=!lf&&b[g]=='0'&&g>0&&h>0;
      auto ones=[&](int x,int y){ for(int i=x;i<y;i++) if(w[i]!='1') return false; return true; };
      bool RA=ones(G+h+1,2*G+1),LA=ones(0,G-g);
      // m[px][pf] = least depth of f with these parities; LL, RR: must that parity be met? nf: nothing free inside, so both at once only in a word of Theorem U
      auto need=[&](int m[2][2],bool LL,bool RR,bool nf){ int e[2]={min(m[0][0],m[0][1]),min(m[1][0],m[1][1])},f[2]={min(m[0][0],m[1][0]),min(m[0][1],m[1][1])}; if(LL&&RR) return nf?max(max(e[0],e[1]),max(f[0],f[1])):max(max(m[0][0],m[0][1]),max(m[1][0],m[1][1])); if(LL) return max(e[0],e[1]); if(RR) return max(f[0],f[1]); return min(e[0],e[1]); };
      auto low=[&](u64 z,int pf){ u64 y=z&(pf?0xAAAAAAAAAAAAAAAAull:0x5555555555555555ull); return y?T.G-1-(63-__builtin_clzll(y)):99; };
      if(LONG){ int kr=0,ko=0; for(int e=G-g-1;e>=0;e--){ bool on=((G-e)&1)==0?!lf:lf; kr+=on||w[e]=='1'; ko+=!on||w[e]=='1'; } if(T.F>=3&&T.G>=3) for(int c=0;c<T.V;c++){ int rest=t-c-kr; if(rest<2||kr+ko+rest+rest/2-1<17) continue; int m[2][2]={{99,99},{99,99}}; for(int a=0;a<=1&&a<T.F;a++) if(u64 z=T.at(a,c)) for(int pf=0;pf<2;pf++) m[a][pf]=low(z,pf); int d=need(m,LA||b[0]=='0',RA,!fr); if(d<99) out[kind]=max(out[kind],pw+(kind?t-c:ko+(rest-1+1)/2-1)-d); } if(LONG==1) continue; }
      if(t<T.V){ int m[2][2]={{99,99},{99,99}}; for(int a=0;a<T.F;a++) if(u64 z=T.at(a,t)) for(int pf=0;pf<2;pf++) m[a&1][pf]=min(m[a&1][pf],low(z,pf)); int d=need(m,LA,RA,!fr); if(d<99) out[kind]=max(out[kind],pw-d); }
      for(int e=G-g-1,r=0,o=0;e>=0;e--){ bool on=((G-e)&1)==0?!lf:lf; r+=on||w[e]=='1'; o+=!on||w[e]=='1'; int c=t-r; if(c<0) break; if(r+o<MLO||c>=T.V||r+o>60) continue; string mm=w.substr(e,G-g-e); Two Q=sizes(mm.data(),mm.size()); int GM=Q.s[(mm.size()-1)&1]; bool mf=fr; for(size_t i=1;i+1<mm.size();i++) if(mm[i]=='0') mf=true; if((mm.size()>1&&mm.back()=='0')||(g>0&&b[0]=='0')) mf=true; int m[2][2]={{99,99},{99,99}};
        for(int a=0;a<=1&&a<T.F&&a<GM;a++){ u64 z=T.at(a,c); if(!z) continue; for(int d=0;d<Q.s[0]&&d<(Q.n()<=38?8:mu(Q.n())+3);d++) if(okA(mm,Q.s[0]-1-d,GM-1-a)) for(int pf=0;pf<2;pf++) m[d&1][pf]=min(m[d&1][pf],low(z,pf)); }
        int d=need(m,ones(0,e),RA,!mf); if(d<99) out[kind]=max(out[kind],pw+(kind?r:o)-d); } } }
int main(int ac,char**av){ int T0=atoi(av[1]),T1=atoi(av[2]),G0=atoi(av[3]),G1=atoi(av[4]); double lim=atof(av[5]),smp=ac>6?atof(av[6]):1; TB.build(); completeBlocks(14); if(getenv("LONG")) LONG=atoi(getenv("LONG")); if(getenv("MLO")) MLO=atoi(getenv("MLO")); if(getenv("MAXN")) MAXN=atoi(getenv("MAXN")); vector<C> base; function<void(string&)> gen=[&](string&s){ if((int)s.size()==2*G0+1){ base.push_back({s,0}); if(s[G0]=='1') base.push_back({s,1}); return; } for(char c:{'0','1'}){ s.push_back(c); if(s.size()<3||s.substr(s.size()-3)!="000") gen(s); s.pop_back(); } }; string s0; gen(s0);
 for(int t=T0;t<=T1;t++){ vector<C> cur=base; mt19937 rg(t+1); if(smp<1){ shuffle(cur.begin(),cur.end(),rg); cur.resize(cur.size()*smp); } double t0=omp_get_wtime(); printf("t %d:",t); for(int G=G0;G<=G1&&cur.size();G++){ vector<C> nx; bool stop=false;
   #pragma omp parallel
   { Blocks B; string r;
   #pragma omp for schedule(dynamic,8)
   for(size_t i=0;i<cur.size();i++){ if(stop) continue; if(omp_get_wtime()-t0>lim){ stop=true; continue; } if(B.used>20000000){B.mem.clear();B.used=0;} auto&c=cur[i]; int a[2],b[2]; best(c.w,G,c.lf,t,B,a); r=c.w; reverse(r.begin(),r.end()); best(r,G,c.lf,t,B,b); int l=c.w[G]=='1'; if(max(a[0]+b[1],a[1]+b[0])<-2-l){
     #pragma omp critical
     nx.push_back(c); } } }
   printf(" %d/%zu->%zu%s",G,cur.size(),nx.size(),stop?"STOP":""); fflush(stdout); if(stop) break; if(nx.empty()) break; if(G==G1){ printf(" e.g. %s lf %d",nx[0].w.c_str(),nx[0].lf); if(const char*o=getenv("SAVE")){ FILE*f=fopen(o,"a"); for(auto&c:nx) fprintf(f,"%d %s %d\n",t,c.w.c_str(),c.lf); fclose(f);} break; }
   vector<C> up; for(auto&c:nx) for(char a:{'0','1'}) for(char b:{'0','1'}){ string w=a+c.w+b; if(w.substr(0,3)=="000"||w.substr(w.size()-3)=="000") continue; up.push_back({w,c.lf}); } cur.swap(up); } printf(" (%.0fs)\n",omp_get_wtime()-t0); fflush(stdout); } }
