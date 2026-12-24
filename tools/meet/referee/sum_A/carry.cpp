// Random words, random (p,q): the prescribed cut, both pieces labelled by plain search, joined, tested from the definition.
#include "word.h"
int main(int c,char**v){int n0=atoi(v[1]),n1=atoi(v[2]),N=atoi(v[3]);ll ok=0,no=0,bad=0,skip=0,c2n=0;
  #pragma omp parallel for schedule(dynamic,1) reduction(+:ok,no,bad,skip,c2n)
  for(int t=0;t<N;t++){mt19937 g(t+5);int n=n0+t%(n1-n0+1);string w;for(;;){w.clear();int r=n;while(r>0){int i=w.size();bool z=g()%100<(unsigned)(20+t%50);if(z&&i>1&&w[i-1]=='0'&&w[i-2]=='0')z=0;w+=z?'0':'1';r-=z?1:2;}if(!r)break;}
    int L=w.size(),S[2];sides(w,S[0],S[1]);int gs=(L-1)&1,G=S[gs],p=g()%2,q=t%4==0?lam(n):t%4==1?G-1-(int)(g()%8):lam(n)+(int)(g()%(G-lam(n)));if(!allowed(w,p,q)){skip++;continue;}
    bool done=false,used2=false;
    auto trial=[&](int k,int d){string a=w.substr(0,k+1),b=w.substr(k+1);int A[2],B[2];sides(a,A[0],A[1]);sides(b,B[0],B[1]);int e=q-A[gs],z=A[k&1]-1-d;if(!allowed(a,p,z)||!allowed(b,d,e))return;
      Search x,y;x.init(a);y.init(b);if(x.solve(k+1,p,z,20000)!=1||y.solve(L-k-1,d,e,20000)!=1)return;
      Search full;full.init(w);full.pl.assign(n,-1);int ia=k+1,ib=L-k-1,id=L;for(int i=0;i<L;i++){bool in=i>k;int s=i&1;full.pl[i]=in?y.pl[i-k-1]+A[s]:x.pl[i];if(w[i]=='1')full.pl[id++]=in?y.pl[ib++]+A[1-s]:x.pl[ia++];}
      if(!full.check()||full.pl[0]!=p||full.pl[L-1]!=q){bad++;}done=true;};
    for(int k=gs;k<L-1&&!done;k+=2){int A[2],B[2];string a=w.substr(0,k+1);sides(a,A[0],A[1]);if(A[gs]!=q&&A[gs]!=q-1)continue;int m=nodes(w.substr(k+1));
      if(m>=24){int lo=lam(m),hi=A[gs]-1-lam(n-m);for(int d=lo;d<=hi&&!done;d++)trial(k,d);}
      else{used2=true;for(int j=0;j<L-1&&!done;j++){int h=nodes(w.substr(j+1));if(h==58||h==59)for(int d=0;d<2&&!done;d++)trial(j,d);}}}
    if(done){ok++;c2n+=used2;}else no++;}
  printf("n=%d..%d built %lld (case 2: %lld), wrong %lld, not built %lld, excluded %lld\n",n0,n1,ok,c2n,bad,no,skip);}
