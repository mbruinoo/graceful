// explore.cpp: reachable graceful lines under T2 + N with a restriction, state = line + 8 extra bits.
// usage: ./explore MODE NMAX     (MODE letters, combine where meaningful; "-" for none)
//  S  every N move is a sibling pair (both leaves on one old dot)
//  D  every N move has two different parents
//  C  every N move hangs l2 on l1
//  T  T2 only (no N)
//  0..3  at most that many N moves on the chain
//  P  T2 moves first, then N moves only (once an N is made, no more T2)
//  Q  N moves first, then T2 only
//  R  one run of free labels (README s.11 shape, read in the final line): every insert at a cursor gap, cursor moves
//     to one side of the new dot
//  A  marked vertex stays on an end slot for the whole chain (marked = a vertex of the start edge); reports, per tree,
//     the orbits so anchored (file anchored_N.txt)
//  E  track the start edge; reports per tree the start-edge orbits that admit a chain (file startedges_N.txt)
//  L  every N move: both leaves at distance <= 2 (siblings) -- same as S; kept for clarity
//  env MINDIST=d : every N pair at tree distance >= d (tree after the move); env DIAM=1 : every N pair is a diametral pair
// prints per level: states, trees reached; at NMAX lists the first few missing trees (canonical strings).
#include "core.h"
int MINDIST=0, DIAM=0; string MODE; bool fS,fD,fC,fT,fP,fQ,fR,fA,fE; int budget=99;
static inline K withX(K line,int x){ return line | ((K)(unsigned)x<<120); }
static inline K lineOf(K s){ return s & ((((K)1)<<120)-1); }
static inline int xOf(K s){ return (int)(unsigned)(s>>120); }
// extra layout: R: cursor (5 bits); A: marked slot (4 bits); E: a*16+b; budget/phase: low bits otherwise
// Phase P/Q flag bit 7, N count bits 5-6 (only in modes without A/E/R using them... kept separate below)
struct X { int cur=-1, mk=-1, ea=-1, eb=-1, nN=0, ph=0; };
int encX(const X&x){ if(fE) return x.ea*16+x.eb; int v=0; if(fR) v=x.cur; if(fA) v=x.mk; v |= (min(x.nN,3)<<5); v|= (x.ph<<7); return v; }
X decX(int v){ X x; if(fE){ x.ea=v>>4; x.eb=v&15; return x; } if(fR) x.cur=v&31; if(fA) x.mk=v&31; x.nN=(v>>5)&3; x.ph=(v>>7)&1; return x; }
X mirX(X x,int m){ if(fE){ x.ea=m-1-x.ea; x.eb=m-1-x.eb; } if(fR) x.cur=m-x.cur; if(fA) x.mk=m-1-x.mk; return x; }
K canonS(const Edges&E,int m,X x){ K a=withX(pack(E),encX(x)); K b=withX(pack(mirrorE(E,m)),encX(mirX(x,m))); return min(a,b); }

int main(int argc,char**argv){
  MODE=argv[1]; if(MODE=="-") MODE=""; int NMAX=atoi(argv[2]);
  auto has=[&](char c){return MODE.find(c)!=string::npos;};
  fS=has('S')||has('L'); fD=has('D'); fC=has('C'); fT=has('T'); fP=has('P'); fQ=has('Q'); fR=has('R'); fA=has('A'); fE=has('E');
  if(getenv("MINDIST")) MINDIST=atoi(getenv("MINDIST")); if(getenv("DIAM")) DIAM=atoi(getenv("DIAM"));
  for(char c: MODE) if(c>='0'&&c<='3') budget=c-'0';
  const long NT[]={0,1,1,1,2,3,6,11,23,47,106,235,551,1301,3159,7741,19320,48629};
  vector<vector<K>> lev(NMAX+3);
  { Edges E={{0,1}}; vector<X> starts;
    if(fR){ for(int c=0;c<=2;c++){ X x; x.cur=c; starts.push_back(x);} }
    else if(fA){ X x; x.mk=0; starts.push_back(x); }
    else if(fE){ X x; x.ea=0; x.eb=1; starts.push_back(x); }
    else starts.push_back(X());
    for(auto&x:starts) lev[2].push_back(canonS(E,2,x)); sort(lev[2].begin(),lev[2].end()); lev[2].erase(unique(lev[2].begin(),lev[2].end()),lev[2].end()); }
  for(int m=2;m<=NMAX;m++){
    auto&cur=lev[m]; sort(cur.begin(),cur.end()); cur.erase(unique(cur.begin(),cur.end()),cur.end());
    // report
    unordered_map<string,int> trees; Edges E;
    map<string,set<string>> per; // tree -> orbit strings (A/E)
    for(K s:cur){ unpack(lineOf(s),m,E); auto A=adj(E,m); string c=treeCanon(A); trees[c]++;
      if(m==NMAX && (fA||fE)){ X x=decX(xOf(s));
        if(fA) per[c].insert(encR(x.mk,-1,A));
        else { string a=encR(x.ea,x.eb,A), b=encR(x.eb,x.ea,A); if(b<a) swap(a,b); per[c].insert(a+"|"+b); } } }
    printf("mode %s m=%d states %zu trees %zu of %ld%s\n",MODE.empty()?"-":MODE.c_str(),m,cur.size(),trees.size(),NT[m],(long)trees.size()==NT[m]?"":"  <-- missing"); fflush(stdout);
    if(m==NMAX){
      if(fA||fE){ char fn[64]; sprintf(fn,"%s_%d.txt",fA?"anchored":"startedges",m); FILE*f=fopen(fn,"w"); for(auto&pr:per){ fprintf(f,"%s %zu",pr.first.c_str(),pr.second.size()); for(auto&o:pr.second) fprintf(f," %s",o.c_str()); fprintf(f,"\n"); } fclose(f); }
      if(getenv("TREEDUMP")){ FILE*f=fopen(getenv("TREEDUMP"),"w"); for(auto&pr:trees) fprintf(f,"%s\n",pr.first.c_str()); fclose(f); }
      break; }
    for(K s:cur){ unpack(lineOf(s),m,E); X x=decX(xOf(s));
      bool allowT2 = !fP || x.ph==0; if(fQ && x.ph==1) allowT2=true;
      bool allowN = !fT && x.nN<budget && m+2<=NMAX; if(fP && x.ph==1) allowN = allowN; if(fQ && x.ph==1) allowN=false;
      genMoves(E,m,allowT2,allowN,[&](const Move&mv,const Edges&F,int n){
        if(mv.type==1){ int par1E1 = mv.p1+(mv.p1>=mv.g1); bool sib = (mv.p2==par1E1); bool onl1 = (mv.p2==mv.g1);
          if(fS && !sib) return; if(fD && sib) return; if(fC && !onl1) return;
          if(MINDIST>0 || DIAM){ auto A=adj(F,n); auto bfs=[&](int s0){ vector<int> d(n,-1); d[s0]=0; vector<int> q={s0}; for(size_t i=0;i<q.size();i++) for(int y:A[q[i]]) if(d[y]<0){d[y]=d[q[i]]+1;q.push_back(y);} return d; };
            int a=newL1(mv), b=newL2(mv); auto da=bfs(a); if(da[b]<MINDIST) return;
            if(DIAM){ int far=max_element(da.begin(),da.end())-da.begin(); auto df=bfs(far); int diam=*max_element(df.begin(),df.end()); if(da[b]!=diam) return;
              if(DIAM==2){ // the old tree's diameter is two less: the move extends a longest path at both ends
                auto A0=adj(E,m); auto b0=[&](int s0){ vector<int> d(m,-1); d[s0]=0; vector<int> q={s0}; for(size_t i=0;i<q.size();i++) for(int y:A0[q[i]]) if(d[y]<0){d[y]=d[q[i]]+1;q.push_back(y);} return d; };
                auto d0=b0(0); int f0=max_element(d0.begin(),d0.end())-d0.begin(); auto d1=b0(f0); if(*max_element(d1.begin(),d1.end())!=diam-2) return; } } } }
        if(fQ && x.ph==1 && mv.type==1) return;
        X y=x; if(mv.type==1) y.nN=min(3,x.nN+1);
        if(fP && mv.type==1) y.ph=1; if(fQ && mv.type==0) y.ph=1;
        if(fA){ y.mk=shiftT(mv,x.mk); if(!(y.mk==0||y.mk==n-1)) return; }
        if(fE){ y.ea=shiftT(mv,x.ea); y.eb=shiftT(mv,x.eb); }
        if(fR){ // inserts must be at the cursor; enumerate cursor choices
          if(mv.g1!=x.cur) return;
          if(mv.type==0){ for(int c: {mv.g1, mv.g1+1}){ X z=y; z.cur=c; lev[n].push_back(canonS(F,n,z)); } }
          else { // after l1 the cursor is g1 or g1+1 (in m+1 coords); l2 must go there; then cursor g2 or g2+1
            for(int c1: {mv.g1, mv.g1+1}) if(mv.g2==c1) for(int c: {mv.g2, mv.g2+1}){ X z=y; z.cur=c; lev[n].push_back(canonS(F,n,z)); } }
          return; }
        lev[n].push_back(canonS(F,n,y)); });
    }
    vector<K>().swap(cur);
  }
}
