// Reader B, Lemma 1: every surrounding of v (G letters on each side, no 000) has a window for each use and each wanted side. lemma1 GMAX SECONDS
#include "blk.h"
#include <omp.h>
struct C{ string w; int lf; int open; }; // open: bits (use,side): A0 A1 B0 B1 D0 D1 E0 E1 F     side = side of f (A, D) or of e (B, E), 0 = v's side
int main(int ac,char**av){ baseTables(); int GM=atoi(av[1]); double lim=atof(av[2]),t0=omp_get_wtime(); vector<C> cur; for(char m:{'0','1'}) for(int lf=0;lf<=(m=='1');lf++) cur.push_back({string(1,m),lf,511}); int mx[5]={};
 for(int G=0;G<=GM;G++){ vector<C> nx; bool stop=false;
  #pragma omp parallel
  { Tables T; int my[5]={};
  #pragma omp for schedule(dynamic,32)
  for(size_t z=0;z<cur.size();z++){ if(stop) continue; if(omp_get_wtime()-t0>lim){ stop=true; continue; } T.trim(); C c=cur[z]; 
   for(int s=2;s<2*G&&c.open;s++) for(int g=max(1,s-G+1);g<=min(G-1,s-1)&&c.open;g++){ int h=s-g; if(g<G-1&&h<G-1&&outsideOK(back(c.w.substr(1,G-g-1)))&&outsideOK(c.w.substr(G+h+1,G-h-1))) continue; /* was tried one letter earlier */ if(!outsideOK(back(c.w.substr(0,G-g)))||!outsideOK(c.w.substr(G+h+1))) continue;
     int e=((g&1)^c.lf),f=((h&1)^c.lf),bits[5]={1<<f,4<<e,16<<f,64<<e,256},want=0; for(int u=0;u<5;u++) if(c.open&bits[u]) want|=1<<u; if(!want) continue; string b=c.w.substr(G-g,s+1); int r=serves(T,b,g,c.lf,want); for(int u=0;u<5;u++) if(r>>u&1){ c.open&=~bits[u]; my[u]=max(my[u],size_(b).n()); } }
   if(c.open){
    #pragma omp critical
    nx.push_back(c); } }
  #pragma omp critical
  for(int u=0;u<5;u++) mx[u]=max(mx[u],my[u]); }
  int o[5]={}; for(auto&c:nx){ o[0]+=!!(c.open&3); o[1]+=!!(c.open&12); o[2]+=!!(c.open&48); o[3]+=!!(c.open&192); o[4]+=!!(c.open&256); } printf("%2d letters: %zu surroundings, open%s A %d B %d D %d E %d F %d  (%.0f s)\n",G,cur.size(),stop?" STOPPED":"",o[0],o[1],o[2],o[3],o[4],omp_get_wtime()-t0); fflush(stdout);
  if(stop||G==GM) for(size_t i=0;i<nx.size()&&i<12;i++) printf("  %s leaf %d open %x\n",nx[i*(nx.size()/12+1)%nx.size()].w.c_str(),nx[i].lf,nx[i].open);
  if(stop) return 1; if(nx.empty()){ printf("CLOSED. largest window: A %d B %d D %d E %d F %d nodes\n",mx[0],mx[1],mx[2],mx[3],mx[4]); return 0; }
  vector<C> up; for(auto&c:nx) for(char a:{'0','1'}) for(char b:{'0','1'}){ string w=a+c.w+b; if(w.find("000")==string::npos) up.push_back({w,c.lf,c.open}); } cur.swap(up); } return 1; }
