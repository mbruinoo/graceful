// LEMMA 1 (blocks, both sides long). Surroundings = G letters on each side of v's step, no 000. A window B is good for a use if
//  (a) outside B, on both sides, the known letters are not all leafed after one or two bare ones (not 0 1 1 ..1, not 0 0 1 .. 1), and at least one letter is known;
//  (b) B free (has a bare inner step other than v): of the 16 triples (c in 7..10, parity of place of e, parity of place of f) at most one is missing;
//      B not free: both ends leafed, and every one of the 8 triples with D(B)=0 is there.
// Uses: A place e<=1 | B place f<=1 | D none | E depth f<=1 | F depth e<=1 and place f<=1. (use G, depth e<=1, is E read backwards)
// Sides: A, D for each side of f some side of e; B, E for each side of e some side of f; F for some pair of sides. That is what the layouts ask.
#include "pieces.h"
static int WM=46;
static int bit(int q,int g,int h){ return 1<<(2*q+(q==4?0:(q==0||q==2)?(h&1):(g&1))); }
static const char*UN="ABDEF";
static bool outside(const string&o){ if(o.empty()) return false; if(o[0]=='1') return true; size_t i=1; if(i<o.size()&&o[i]=='0') i++; for(;i<o.size();i++) if(o[i]=='0') return true; return false; }
static int uses(const Blk&T,const string&b,int v,int lf){ int L=b.size(); Sz S=sizes(b.data(),L); if(T.V<=10||T.F<4||T.G<4) return 0; bool fr=false; for(int i=1;i<L-1;i++) if(b[i]=='0'&&(i!=v)) fr=true; if(!fr&&(b[0]=='0'||b[L-1]=='0')) return 0; bool vb=b[v]=='0'&&v>0&&v<L-1; const u64 ev=0x5555555555555555ull; u64 lo=3,hi=3ull<<(T.G-2); int res=0;
  for(int q=0;q<5;q++){ int miss=0,cap=fr?1:0; for(int c=7;c<=10&&miss<=cap;c++){ u64 al[2]={0,0}; for(int a=0;a<T.F;a++){ if(q==0&&a>1) break; if(q==4&&a<T.F-2) continue; al[a&1]|=T.at(a,c); } u64 fm=q==1||q==4?lo:q==3?hi:~0ull; for(int pa=0;pa<2;pa++) for(int pf=0;pf<2;pf++){ if(!fr&&(((S.s[0]-1)*(S.s[1]-1)+pa+pf+(vb?c:0))&1)) continue; if(!(al[pa]&fm&(pf?~ev:ev))) miss++; } } if(miss<=cap) res|=1<<q; } return res; }
struct C{ string w; int lf; int open; };
int main(int ac,char**av){ int G0=atoi(av[1]),G1=atoi(av[2]); double lim=atof(av[3]); int Q=ac>4?atoi(av[4]):31; if(getenv("WM")) WM=atoi(getenv("WM")); TB.build(); smallBlocks(); double t0=omp_get_wtime(); fprintf(stderr,"tables ready\n"); int all=0; for(int q=0;q<5;q++) if(Q>>q&1) all|=bit(q,0,0)|bit(q,1,1);
  vector<C> cur; function<void(string&)> gen=[&](string&s){ if((int)s.size()==2*G0+1){ cur.push_back({s,0,all}); if(s[G0]=='1') cur.push_back({s,1,all}); return; } for(char c:{'0','1'}){ s.push_back(c); if(ok3(s.size()>3?s.substr(s.size()-3):s)) gen(s); s.pop_back(); } }; string s0; gen(s0); int mx[5][6]={}; // per use: nodes, side R, side O, steps each side
  for(int G=G0;G<=G1&&cur.size();G++){ vector<C> nx; bool stop=false; 
    #pragma omp parallel
    { Blocks B; int my[5][6]={};
    #pragma omp for schedule(dynamic,16)
    for(size_t i=0;i<cur.size();i++){ C c=cur[i]; if(stop||omp_get_wtime()-t0>lim){ stop=true; } else { B.trim(); for(int s=2;s<2*G&&c.open;s++) for(int g=max(0,s-G+1);g<=min(G-1,s)&&c.open;g++){ int h=s-g,need=0; for(int q=0;q<5;q++) need|=(c.open&bit(q,g,h)?1:0)<<q; if(!need) continue; string l(c.w.rbegin()+(G+1+g),c.w.rend()),r=c.w.substr(G+h+1); if(!outside(l)||!outside(r)) continue; if(G>G0&&g<G-1&&h<G-1&&outside(l.substr(0,l.size()-1))&&outside(r.substr(0,r.size()-1))) continue; /* tried one step earlier */ string b=c.w.substr(G-g,s+1); Sz S=sizes(b.data(),s+1); if(S.n()>WM) continue; int u=uses(B.get(b,g,c.lf),b,g,c.lf)&need; if(!u) continue; int Rs=(g+c.lf)&1; Sz gs=sizes(b.data(),g); int v[6]={S.n(),S.s[Rs],S.s[1-Rs],max(g,h),max(gs.s[0],gs.s[1]),0}; for(int q=0;q<5;q++) if(u>>q&1){ c.open&=~bit(q,g,h); for(int k=0;k<6;k++) my[q][k]=max(my[q][k],v[k]); } } }
      if(c.open){
      #pragma omp critical
      nx.push_back(c); } }
    #pragma omp critical
    for(int q=0;q<5;q++) for(int k=0;k<6;k++) mx[q][k]=max(mx[q][k],my[q][k]); }
    printf("letters each side %d: surroundings %zu open %zu%s %.0fs |",G,cur.size(),nx.size(),stop?" STOPPED":"",omp_get_wtime()-t0); for(int q=0;q<5;q++) if(Q>>q&1) printf(" %c: %d nodes, R %d, O %d, %d steps;",UN[q],mx[q][0],mx[q][1],mx[q][2],mx[q][3]); puts(""); fflush(stdout); if(nx.empty()){ puts("CLOSED"); return 0; } if(stop||G==G1){ for(size_t i=0;i<nx.size()&&i<8;i++) printf("  %s leaf %d open %03x\n",nx[i].w.c_str(),nx[i].lf,nx[i].open); return 1; }
    vector<C> up; for(auto&c:nx) for(char a:{'0','1'}) for(char b:{'0','1'}){ string w=a+c.w+b; if(!w.compare(0,3,"000")||!w.compare(w.size()-3,3,"000")) continue; up.push_back({w,c.lf,c.open}); } cur.swap(up); } }
