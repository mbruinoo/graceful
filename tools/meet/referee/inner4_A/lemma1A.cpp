// Referee A on INNER4, Lemma 1. Uses base.h of the earlier referee (no code of src/catpos/inner4). Windows are LIMITED to the box the size certificate assumes (table of section 5), so 'closed' confirms lemma and box together.
// lemma1A USE G0 G1 SECONDS;  USE = A B D E F. Cells: A, D: side of f; B, E: side of e; F: one cell.
#include "../inner3_A/base.h"
typedef array<u64,11> Row; struct TT{ int F,G; vector<Row> m; };
struct Fast{ unordered_map<u64,TT> mem; size_t used=0;
  const TT& get(const string&w,int v,int lf){ u64 k=1; CHECK(w.size()<=55); for(char c:w) k=k<<1|(c=='1'); k=(k<<7)|(v<<1)|lf; auto it=mem.find(k); if(it!=mem.end()) return it->second; int L=w.size(); Two S=sizes(w.data(),L); CHECK(S.s[0]<=64&&S.s[1]<=64); TT T; T.F=S.s[0]; T.G=S.s[(L-1)&1]; T.m.assign(T.F,{}); int vs=(v&1)^lf;
    if(S.n()<=CBN){ const Trip&t=CB.at(w+char(65+v)+char('0'+lf)); for(int a=0;a<t.F;a++) for(int c=0;c<t.V&&c<=10;c++) T.m[a][c]=t.at(a,c); }
    else for(int c=1;c<L;c++){ Two A=sizes(w.data(),c),B{{S.s[0]-A.s[0],S.s[1]-A.s[1]}}; int zs=(c-1)&1,us=c&1,ls=(L-1)&1; bool right=v>=c; if((right?A.n():B.n())>NT) continue;
      if(right){ const TT Y=get(w.substr(c),v-c,lf); const u32*X=TB.row(w.data(),c); for(int p=0;p<A.s[0];p++) for(u32 xm=X[p];xm;xm&=xm-1){ int pz=__builtin_ctz(xm),u=A.s[zs]-1-pz; if(u<Y.F) for(int cc=0;cc+A.s[vs]<=10;cc++) T.m[p][cc+A.s[vs]]|=Y.m[u][cc]<<A.s[ls]; u=B.s[us]-1-pz; if(u>=0) for(int cc=0;cc<=10;cc++) T.m[p+B.s[0]][cc]|=Y.m[u][cc]; } }
      else { const TT X=get(w.substr(0,c),v,lf); const u32*Y=TB.row(w.data()+c,L-c); for(int p=0;p<X.F;p++) for(int cc=0;cc<=10;cc++) for(u64 m=X.m[p][cc];m;m&=m-1){ int pz=__builtin_ctzll(m),u=A.s[zs]-1-pz; if(u<B.s[us]) T.m[p][cc]|=(u64)Y[u]<<A.s[ls]; u=B.s[us]-1-pz; if(u>=0&&cc+B.s[vs]<=10) T.m[p+B.s[0]][cc+B.s[vs]]|=(u64)Y[u]; } } }
    used+=T.m.size()*11; return mem[k]=T; } };
static bool good(char U,const TT&T,const string&b,int v,int lf){ int L=b.size(); Two S=sizes(b.data(),L); int vs=(v&1)^lf; if(S.s[vs]<=10||T.F<4||T.G<4) return false; bool fr=false; for(int i=1;i<L-1;i++) if(b[i]=='0'&&i!=v) fr=true; if(!fr&&(b[0]=='0'||b[L-1]=='0')) return false; bool vb=b[v]=='0'&&v>0&&v<L-1; int miss=0,cap=fr?1:0;
  for(int c=7;c<=10;c++) for(int pa=0;pa<2;pa++) for(int pf=0;pf<2;pf++){ if(!fr&&(((S.s[0]-1)*(S.s[1]-1)+pa+pf+(vb?c:0))&1)) continue; bool f=false;
      for(int a=0;a<T.F&&!f;a++){ if((a&1)!=pa) continue; if(U=='A'&&a>1) continue; if(U=='F'&&a<T.F-2) continue; for(int q=0;q<T.G;q++){ if((q&1)!=pf) continue; if((U=='B'||U=='F')&&q>1) continue; if(U=='E'&&q<T.G-2) continue; if(T.m[a][c]>>q&1){ f=true; break; } } }
      if(!f&&++miss>cap) return false; }
  return true; }
static const int MING=getenv("MING")?atoi(getenv("MING")):0; // least number of steps of B on each side of v's step
static bool out(const string&o){ if(o.empty()) return false; size_t i=0; while(i<o.size()&&o[i]=='0') i++; if(i==0) return true; return o.find('0',i)!=string::npos; } // (a), and at least one letter known
int main(int ac,char**av){ char U=av[1][0]; int G0=atoi(av[2]),G1=atoi(av[3]); double lim=atof(av[4]); struct Bx{int st,R,O;} X=U=='A'||U=='B'?Bx{14,19,23}:U=='D'?Bx{13,15,23}:U=='E'?Bx{17,19,29}:Bx{16,20,28}; TB.build(); completeBlocks(14); double t0=omp_get_wtime(); struct C{string w;int lf,open;}; vector<C> cur; int all=U=='F'?1:3;
  function<void(string&)> gen=[&](string&s){ if((int)s.size()==2*G0+1){ cur.push_back({s,0,all}); if(s[G0]=='1') cur.push_back({s,1,all}); return; } for(char c:{'0','1'}){ s.push_back(c); if(s.size()<3||s.substr(s.size()-3)!="000") gen(s); s.pop_back(); } }; string s0; gen(s0);
  for(int G=G0;G<=G1;G++){ vector<C> nx; bool stop=false;
   #pragma omp parallel
   { Fast F;
   #pragma omp for schedule(dynamic,16)
   for(size_t i=0;i<cur.size();i++){ C c=cur[i]; if(stop||omp_get_wtime()-t0>lim) stop=true; else { if(F.used>12000000){ F.mem.clear(); F.used=0; } for(int s=2;s<=2*(G-1)&&c.open;s++) for(int g=max(MING,s-(G-1));g<=min(G-1,s-MING)&&c.open;g++){ int h=s-g; if(g>X.st||h>X.st) continue; int cell=U=='F'?1:1<<((U=='A'||U=='D')?h&1:g&1); if(!(c.open&cell)) continue; string l=c.w.substr(0,G-g),r=c.w.substr(G+h+1); reverse(l.begin(),l.end()); if(!out(l)||!out(r)) continue; if(G>G0&&g<G-1&&h<G-1&&out(l.substr(0,l.size()-1))&&out(r.substr(0,r.size()-1))) continue; string b=c.w.substr(G-g,s+1); Two S=sizes(b.data(),s+1); int vs=(g&1)^c.lf; if(S.s[vs]>X.R||S.s[1-vs]>X.O) continue; if(good(U,F.get(b,g,c.lf),b,g,c.lf)) c.open&=~cell; } }
     if(c.open){
     #pragma omp critical
     nx.push_back(c); } } }
   printf("%c letters %d: %zu surroundings, open %zu%s %.0fs\n",U,G,cur.size(),nx.size(),stop?" STOPPED":"",omp_get_wtime()-t0); fflush(stdout); if(nx.empty()){ puts("CLOSED"); return 0; } if(stop||G==G1){ for(size_t i=0;i<nx.size()&&i<5;i++) printf(" %s %d %d\n",nx[i].w.c_str(),nx[i].lf,nx[i].open); return 1; }
   vector<C> up; for(auto&c:nx) for(char a:{'0','1'}) for(char b:{'0','1'}){ string w=a+c.w+b; if(w.substr(0,3)=="000"||w.substr(w.size()-3)=="000") continue; up.push_back({w,c.lf,c.open}); } cur.swap(up); } }
