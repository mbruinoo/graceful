// Writer's construction (assemble.cpp), made to print each labelling so that check.py can test it from the definition.
#define main writer_main
#include "../../../src/cubic3/ends11/assemble.cpp"
#undef main
// ./dump COUNT MINLET MAXLET SEED  -> lines "word p q place..." (node order: spine node, then its branch depth first)
int main(int c,char**v){int W=atoi(v[1]),lo=atoi(v[2]),hi=atoi(v[3]);mt19937 r(atoi(v[4]));string al="dgij";int done=0,failed=0;
  while(done<W){int m=lo+r()%(hi-lo+1);string w;for(int i=0;i<m;i++)w+=al[r()%4];Tree t(w,false);if(t.n<22)continue;
    int A=t.N[t.col[t.first]],B=t.N[t.col[t.last]];int p=r()%5,q=(done%3==0)?r()%10:(done%3==1)?r()%B:B-1-r()%5;if(p>=A||q>=B)continue;if(r()&1){if(p<B&&q<A)swap(p,q);}
    if((min(p,q)==0&&max(p,q)<5)||(t.col[t.first]==t.col[t.last]&&p==q))continue;
    Lab L;done++;if(!build(w,p,q,L)){failed++;printf("FAIL %s %d %d\n",w.c_str(),p,q);continue;}
    printf("%s %d %d",w.c_str(),p,q);for(auto&x:L)for(int z:x)printf(" %d",z);puts("");}
  fprintf(stderr,"%d asked, %d not built\n",done,failed);return failed!=0;}
