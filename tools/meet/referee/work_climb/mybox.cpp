// referee A: box of CLIMB.md section 5, written from the text only
#include <cstdio>
#include <cstdlib>
#include <cmath>
static const int W_[8]={3,3,4,4,4,7,8,8},B_[8]={1,2,1,2,3,4,4,5},L_[8]={1,1,1,1,1,2,2,2},K_[8]={4,4,27,27,27,18,54,54};
static int S[4096],cnt[8],LIM,jz; static long long nmix,nshort,handbad; static int ctl;
static void rec(int cls,int cost,int r,int C,int ptr,int h,int lost){
  if(cls==8){
    nmix++; int W=S[r]; int size=W-lost+h;
    // hand bound of section 4
    int c=cnt[0]+cnt[1],m=cnt[2]+cnt[3]+cnt[4],G=cnt[5]+cnt[6]+cnt[7];
    if(12*h < 4*c+3*m+6*G-30) handbad++;
    if(13*size < 10*(W+1)+1){nshort++; for(int i=0;i<8;i++)printf("%d ",cnt[i]); printf("%d %d\n",W,size);}
    return;}
  int k=0;
  while(cost<LIM){
    cnt[cls]=k; rec(cls+1,cost,r,C,ptr,h,lost);
    // add one branch of this class
    S[r+1]=S[r]+W_[cls]; while(S[ptr]<C||(!jz&&ptr==0))ptr++;
    if(S[ptr]<C+B_[cls] - ctl) h++;
    C+=B_[cls]; r++; lost+=L_[cls]; cost+=K_[cls]; k++;
  }
  cnt[cls]=0;
}
int main(int argc,char**argv){LIM=argc>1?atoi(argv[1]):679; ctl=argc>2?atoi(argv[2]):0; jz=argc>3?atoi(argv[3]):0; S[0]=0; rec(0,0,0,0,0,0,0);
 fprintf(stderr,"lim %d ctl %d mixes %lld short %lld handbad %lld\n",LIM,ctl,nmix,nshort,handbad);}
