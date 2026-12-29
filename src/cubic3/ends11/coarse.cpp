// ./coarse NODES NWORDS SEED : random words over 11 letters; every pair first end p<=4 (bottom), last end anywhere (bottom)
#include "../solve.h"
int main(int c,char**v){int N=atoi(v[1]),W=atoi(v[2]),seed=atoi(v[3]);mt19937 g(seed);long tot=0,ok=0,no=0,un=0;
 for(int k=0;k<W;k++){string w;while(nodes(w)<N)w+=LT[g()%4?4+g()%7:g()%4];
  Tree t(w,false);Search s(t);int A=t.N[t.col[t.first]],B=t.N[t.col[t.last]];
  for(int p=0;p<5&&p<A;p++)for(int q=0;q<B;q++){if(t.col[t.first]==t.col[t.last]&&p==q)continue;if(min(p,q)==0&&max(p,q)<5)continue;
    int z=-1;for(int r=0;r<400&&z<0;r++)z=s.run(p,B-1-q,200+20L*t.n,1,r);tot++;if(z==1)ok++;else if(z==0){no++;printf("NO %s %d %d\n",w.c_str(),p,q);}else{un++;printf("UN %s %d %d\n",w.c_str(),p,q);}fflush(stdout);}
  fprintf(stderr,"word %d %s n=%d: total %ld ok %ld none %ld undecided %ld\n",k,w.c_str(),t.n,tot,ok,no,un);}}
