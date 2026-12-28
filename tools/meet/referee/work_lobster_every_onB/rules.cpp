// Rules 1-3 of section 2 against the count, all class D pieces of 7..Lmax letters. Joint = first spine node; far end = last, not extreme.
#include <cstdio>
#include <cstdlib>
#include "excl.h"
int main(int argc,char**argv){
  int Lmax=argc>1?atoi(argv[1]):11;
  for(int L=7;L<=Lmax;L++){
    long long words=0,tests=0,exc=0,f1=0,f2=0,f3=0;
    for(long long x=0;x<(1LL<<(2*L));x++){
      unsigned char w[16]; for(int i=0;i<L;i++) w[i]=(x>>(2*i))&3;
      if(!classD(w,L)) continue; words++;
      int sz[2]={0,0}; for(int i=0;i<L;i++){int c=i&1,a=w[i]; sz[c]+= a==0?1:a==1?1:2+(a==3); sz[1-c]+= a?1:0;}
      int cf=(L-1)&1;
      int J[8]={0,1,2,3,4,5,sz[0]-2,sz[0]-1};
      for(int ji=0;ji<8;ji++){
        int p=J[ji]; bool jext=(p==0||p==sz[0]-1); int k0=jext?3:1;
        bool I=true,II=true; for(int i=k0;i<L-1;i++){ if(!(w[i]==1||w[i]==3))I=false; if(!(w[i]==0||w[i]==2))II=false; if(i>k0&&!((w[i]==0&&w[i-1]==2)||(w[i]==2&&w[i-1]==0)))II=false; }
        bool e[64]; int F=sz[cf];
        for(int q=1;q<=F-2;q++){ e[q]=excluded(w,L,p,false,q,false); tests++; exc+=e[q]; if(!I&&!II&&e[q]) f1++; }
        if(I||II){
          int last=w[L-1], prev=w[L-2]; int type; // 0 turns, 1 stiff, 2 free
          if(I) type= (last==1||last==3)?0: last==0?1:2;
          else if(prev==2) type= last==0?0: last==1?1:2;
          else type= last==2?0: last==0?1:2;
          for(int q=1;q<=F-3;q++){
            if(type==0 && e[q]&&e[q+1]) f2++;
            if(type==1 && e[q]!=e[q+1]) f2++;
          }
          if(type==2) for(int q=1;q<=F-2;q++) f2+=e[q];
          if(I && !jext && w[0]==0 && w[L-1]==0) for(int q=1;q<=F-2;q++) f3+=e[q];
        }
      }
    }
    printf("letters %d: words %lld, pairs %lld, excluded %lld; Rule 1 wrong %lld, Rule 2 wrong %lld, Rule 3 wrong %lld\n",L,words,tests,exc,f1,f2,f3); fflush(stdout);
  }
}
