// stdin: per job  k  n  then n lines  parent root_number parent_colour twin ; prints 1 if there is a labelling with
// every number and every length used once, else 0.  Identical sister branches are taken with increasing top numbers.
#include <cstdio>
int k,n,par[64],fx[64],pc[64],tw[64],lab[64]; long long steps;
bool go(int i,unsigned un,unsigned ul){
    if(i==n) return true;
    int pv = par[i]<0 ? fx[i] : lab[par[i]];
    for(int x = tw[i]<0 ? 0 : lab[tw[i]]+1; x<k; x++){
        if(un>>x&1) continue;
        int d = pc[i] ? pv-x : x-pv; if(d<0) d+=k;
        if(ul>>d&1) continue;
        lab[i]=x; if(go(i+1,un|1u<<x,ul|1u<<d)) return true;
    }
    return false;
}
int main(){ setvbuf(stdout,0,_IOLBF,0);   // cover_k.py reads answers one at a time
    while(scanf("%d %d",&k,&n)==2){
        for(int i=0;i<n;i++) if(scanf("%d %d %d %d",par+i,fx+i,pc+i,tw+i)!=4) return 1;
        putchar(go(0,0,0)?'1':'0'); putchar('\n');
    }
}
