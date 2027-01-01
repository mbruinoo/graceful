// L_I(T) by placing the labels 0,n-1,1,n-2,... on nodes, testing length n-i once 2i labels are down.
// input lines: n J mask  then n-1 edges ; output: L_I / (n-2J)!
#include <bits/stdc++.h>
using namespace std;
int n,J,mask; bool A[64][64]; int pos[64]; bool used[64]; long long cnt;
void go(int step){
    if(step==2*J){cnt++;return;}
    for(int v=0;v<n;v++) if(!used[v]){
        used[v]=1; pos[step]=v;
        bool ok=true;
        if(step&1){ int i=(step+1)/2; if(mask>>(i-1)&1){ // low a at pos[2a], high n-1-b at pos[2b+1]
                ok=false; for(int a=0;a<i;a++) if(A[pos[2*a]][pos[2*(i-1-a)+1]]){ok=true;break;} } }
        if(ok) go(step+1);
        used[v]=0;
    }
}
int main(){
    while(cin>>n>>J>>mask){
        memset(A,0,sizeof A);
        for(int k=0;k<n-1;k++){int u,v;cin>>u>>v;A[u][v]=A[v][u]=1;}
        cnt=0; go(0); printf("%lld\n",cnt); fflush(stdout);
    }
}
