// labelling search for a detached piece; used by close3.py
#include <cstring>
extern "C" int solve(int k,int m,const int*par,const int*col,const int*fix,const int*twin,int ea,int eb,int*out){
  int n=m-(ea>=0?1:0),p=n/k,N[16],E[16],lab[64];
  for(int i=0;i<k;i++)N[i]=E[i]=p; if(ea>=0){N[ea]++;E[eb]++;}
  // random value order with restarts; a run that ends inside its step limit is a complete answer
  unsigned long long rs=88172645463325252ULL; long steps=0,limit=20000; int off[64];
  struct R{ int k,m;const int*par,*col,*fix,*twin;int*N,*E,*lab,*off;long*steps,*limit;
    int go(int i){ if(i==m)return 1; if(++*steps>*limit)return 0;
      int pl=par[i]<0?fix[i]:lab[par[i]]; int lo=twin[i]<0?0:lab[twin[i]];
      for(int y=0;y<k;y++){int x=(y+off[i])%k; if(x>=lo&&N[x]){ int d=col[i]?(x-pl+k)%k:(pl-x+k)%k;
          if(E[d]){N[x]--;E[d]--;lab[i]=x; if(go(i+1))return 1; N[x]++;E[d]++;}}}
      return 0;}} r{k,m,par,col,fix,twin,N,E,lab,off,&steps,&limit};
  for(int t=0;t<150;t++){ for(int i=0;i<m;i++){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;off[i]=t?(int)(rs%k):0;}
    for(int i=0;i<k;i++)N[i]=E[i]=p; if(ea>=0){N[ea]++;E[eb]++;}
    steps=0; if(r.go(0)){ for(int i=0;i<m;i++)out[i]=lab[i]; return 1;} if(steps<=limit)return 0; if(t%50==49)limit*=2; }
  return 0;}
