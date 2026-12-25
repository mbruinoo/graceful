// Layout I and its mirror image alone, 13 <= t <= 60, words large against t (4000 nodes), v at least 6 t nodes from both ends: is every pair reached? onlyi SECONDS
#include "lay.h"
int main(int ac,char**av){ TB.build(); completeBlocks(14); double lim=atof(av[1]),t0=omp_get_wtime(); long n=0,bad=0,bu=0; setenv("ONLYI","1",1);
 #pragma omp parallel
 { mt19937 g(omp_get_thread_num()+3); Blocks B; while(omp_get_wtime()-t0<lim){ if(B.used>20000000){B.mem.clear();B.used=0;} string w; int m=0,kind=g()%4,pr=g()%10; bool R0=g()%2; int N=3000+g()%1000; while(m<N){ int i=w.size(); bool leaf; if(kind==0) leaf=(int)(g()%10)>=pr; else if(kind==1) leaf=(i&1)==R0; else if(kind==2) leaf=g()%200!=0; else { if(g()%80==0) R0=!R0; leaf=(i&1)==R0||g()%12==0; } if(!leaf&&w.size()>1&&w.back()=='0'&&w[w.size()-2]=='0') leaf=true; w+=leaf?'1':'0'; m+=1+leaf; } if(!no3(w)) continue; Word W(w); bool u=inU(w); for(int k=0;k<20;k++){ int t=13+g()%(k%2?6:48); int v; // near balance of |X| against R or O
      int tr=g()%2; int target=W.c(0,W.L,tr)-20+g()%40; v=0; while(v<W.L-1&&W.n(0,v)<target)v++; int lf=w[v]=='1'&&g()%2; if(W.n(0,v)<6*t||W.n(v,W.L)<6*t) continue; Sol s; bool ok=direct(w,v,lf,t,B,14,s,false,1);
   #pragma omp critical
   { n++; if(!ok){ if(u) bu++; else if(bad++<3) printf("LEFT t %d v %d lf %d |X| %d R %d O %d kind %d\n",t,v,lf,W.n(0,v),W.c(0,W.L,(v&1)^lf),W.c(0,W.L,!((v&1)^lf)),kind); } } } } }
 printf("only I: pairs %ld left %ld (in Theorem U words %ld)\n",n,bad,bu); }
