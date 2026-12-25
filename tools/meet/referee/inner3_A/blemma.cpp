// Block lemma, own program. Context = GL letters on each side of v (no 000), v a spine node (lf=0) or the leaf of its step (lf=1).
// Cell = use x (side of e) x (side of f). Uses: A alpha<=1, parity of beta (I) | B beta<=1, parity of alpha (S, L0) | D parities of alpha, beta (L1, L4, U) | E depth of f <=1, parity of alpha (L2) | F depth of e <=1, beta<=1 (R2).
// A cell is closed by ONE window that has all but at most MISS of the allowed combinations (c in CL..CH) x (parity at e) x (parity at f).
// STRICT=1: a window counts only if (1) next to it, on both sides, the known letters do not read 0 1 1 1.. or 0 0 1 1 1.., (2) if no inner step except v (spine) is bare, both its ends are leafed.
#include "base.h"
static int CL=7,CH=10,MISS=1,WM=62,STRICT=0;
typedef unsigned char uc;
struct TT{ int F,G; vector<array<u64,11>> m; }; // m[a][c] mask of f, c<=10
struct Fast{ unordered_map<u64,TT> mem; size_t used=0; static u64 key(const string&w,int v,int lf){ u64 k=1; for(char c:w) k=k<<1|(c=='1'); return (k<<7)|(v<<1)|lf; }
  const TT& get(const string&w,int v,int lf){ u64 k=key(w,v,lf); auto it=mem.find(k); if(it!=mem.end()) return it->second; int L=w.size(); Two S=sizes(w.data(),L); TT T; T.F=S.s[0]; T.G=S.s[(L-1)&1]; CHECK(T.F<=64&&T.G<=64&&L<=55); T.m.assign(T.F,{}); int vs=(v&1)^lf;
    if(S.n()<=CBN){ const Trip&t=CB.at(w+char(65+v)+char('0'+lf)); for(int a=0;a<t.F;a++) for(int c=0;c<t.V&&c<=10;c++) T.m[a][c]=t.at(a,c); }
    else for(int c=1;c<L;c++){ Two A=sizes(w.data(),c),B{{S.s[0]-A.s[0],S.s[1]-A.s[1]}}; int zs=(c-1)&1,us=c&1,ls=(L-1)&1; bool right=v>=c; if((right?A.n():B.n())>NT) continue;
      if(right){ const TT Y=get(w.substr(c),v-c,lf); const u32*X=TB.row(w.data(),c); for(int p=0;p<A.s[0];p++) for(u32 xm=X[p];xm;xm&=xm-1){ int pz=__builtin_ctz(xm); int u=A.s[zs]-1-pz; if(u<Y.F) for(int cc=0;cc+A.s[vs]<=10;cc++) T.m[p][cc+A.s[vs]]|=Y.m[u][cc]<<A.s[ls]; u=B.s[us]-1-pz; if(u>=0) for(int cc=0;cc<=10;cc++) T.m[p+B.s[0]][cc]|=Y.m[u][cc]; } }
      else { const TT X=get(w.substr(0,c),v,lf); const u32*Y=TB.row(w.data()+c,L-c); for(int p=0;p<X.F;p++) for(int cc=0;cc<=10;cc++) for(u64 m=X.m[p][cc];m;m&=m-1){ int pz=__builtin_ctzll(m); int u=A.s[zs]-1-pz; if(u<B.s[us]) T.m[p][cc]|=(u64)Y[u]<<A.s[ls]; u=B.s[us]-1-pz; if(u>=0&&cc+B.s[vs]<=10) T.m[p+B.s[0]][cc+B.s[vs]]|=(u64)Y[u]; } } }
    used+=T.m.size()*11; return mem[k]=T; } };
static int uses(const TT&T,const string&b,int v,int lf){ int L=b.size(); Two S=sizes(b.data(),L); int vs=(v&1)^lf; if(S.s[vs]<=CH||T.F<4||T.G<4) return 0; bool fr=false; for(int i=1;i<L-1;i++) if(b[i]=='0'&&(i!=v||lf)) fr=true; bool vb=!lf&&b[v]=='0'; int res=0; u64 ev=0x5555555555555555ull; u64 gm=T.G==64?~0ull:(1ull<<T.G)-1; u64 lo=3,hi=(3ull<<(T.G-2))&gm;
  for(int q=0;q<5;q++){ int miss=0; for(int c=CL;c<=CH&&miss<=MISS;c++){ u64 al[2]={0,0}; u64 ex[2]={0,0}; for(int a=0;a<T.F;a++){ if((q==0&&a>1)||(q==4&&a<T.F-2)) continue; al[a&1]|=T.m[a][c]; } (void)ex; u64 fm=q==1||q==4?lo:q==3?hi:gm; for(int pa=0;pa<2;pa++) for(int pf=0;pf<2;pf++){ if(!fr){ int D=(S.s[0]-1)*(S.s[1]-1)+(b[0]=='1'?pa:0)+(b[L-1]=='1'?pf:0)+(vb?c:0); if(D&1) continue; } if(!(al[pa]&fm&(pf?~ev:ev))) miss++; } } if(miss<=MISS) res|=1<<q; } return res; }
static bool badOut(const string&o){ if(o.empty()) return true; if(o[0]=='1') return false; size_t i=1; if(i<o.size()&&o[i]=='0') i++; for(;i<o.size();i++) if(o[i]=='0') return false; return true; }
int main(int ac,char**av){ int G0=atoi(av[1]),G1=atoi(av[2]); double lim=atof(av[3]); if(getenv("MISS")) MISS=atoi(getenv("MISS")); if(getenv("STRICT")) STRICT=1; if(getenv("CL")){CL=atoi(getenv("CL"));CH=CL+3;} if(getenv("WM")) WM=atoi(getenv("WM")); TB.build(); completeBlocks(14); struct C{ string w; int lf; int open; }; vector<C> cur; double t0=omp_get_wtime(); function<void(string&)> gen=[&](string&s){ if((int)s.size()==2*G0+1){ cur.push_back({s,0,0xfffff}); if(s[G0]=='1') cur.push_back({s,1,0xfffff}); return; } for(char c:{'0','1'}){ s.push_back(c); if(s.size()<3||s.substr(s.size()-3)!="000") gen(s); s.pop_back(); } }; string s0; gen(s0); map<int,long> wn; int maxn=0;
 for(int GL=G0;GL<=G1&&cur.size();GL++){ vector<C> nx; bool stop=false; int mx=0;
  #pragma omp parallel
  { Fast F;
  #pragma omp for schedule(dynamic,16)
  for(size_t i=0;i<cur.size();i++){ if(stop) continue; if(omp_get_wtime()-t0>lim){ stop=true; continue; } if(F.used>12000000){ F.mem.clear(); F.used=0; } C c=cur[i]; for(int s=2;s<=2*GL&&c.open;s++) for(int g=max(1,s-GL);g<=min(GL,s-1)&&c.open;g++){ int h=s-g; int need=0; for(int q=0;q<5;q++) need|=(c.open>>(q*4+(g&1)*2+(h&1))&1)<<q; if(!need) continue; 
      if(!STRICT&&GL>G0&&g<GL&&h<GL) continue; if(STRICT&&GL>G0&&g<GL-3&&h<GL-3&&false) continue; string b=c.w.substr(GL-g,s+1); Two S=sizes(b.data(),s+1); if(S.n()>WM) continue; if(STRICT){ string l=c.w.substr(0,GL-g); reverse(l.begin(),l.end()); if(badOut(l)||badOut(c.w.substr(GL+h+1))) continue; bool fr=false; for(int k=1;k<s;k++) if(b[k]=='0'&&(k!=g||c.lf)) fr=true; if(!fr&&(b[0]=='0'||b[s]=='0')) continue; }
      int u=uses(F.get(b,g,c.lf),b,g,c.lf)&need; for(int q=0;q<5;q++) if(u>>q&1) c.open&=~(1<<(q*4+(g&1)*2+(h&1))); if(u) mx=max(mx,S.n()); }
    if(c.open){
      #pragma omp critical
      nx.push_back(c); } }
  #pragma omp critical
  maxn=max(maxn,mx); }
  printf("GL %d contexts %zu open %zu largest window used %d nodes%s %.0fs\n",GL,cur.size(),nx.size(),maxn,stop?" STOPPED":"",omp_get_wtime()-t0); fflush(stdout); if(stop||GL==G1||nx.empty()){ if(const char*o=getenv("SAVE")){ FILE*f=fopen(o,"w"); for(auto&c:nx) fprintf(f,"%s %d %x\n",c.w.c_str(),c.lf,c.open); fclose(f);} for(size_t i=0;i<nx.size()&&i<6;i++) printf("  %s lf %d open %05x\n",nx[i].w.c_str(),nx[i].lf,nx[i].open); break; }
  vector<C> up; for(auto&c:nx) for(char a:{'0','1'}) for(char b:{'0','1'}){ string w=a+c.w+b; if(w.substr(0,3)=="000"||w.substr(w.size()-3)=="000") continue; up.push_back({w,c.lf,c.open}); } cur.swap(up); } }
