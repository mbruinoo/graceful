#include <bits/stdc++.h>
using namespace std;
int m; long long cnt;
int par_[16];
int fnd(int*p,int x){while(p[x]!=x)x=p[x];return x;}
void rec(int d,int*p){ if(d==0){cnt++;return;}
 for(int a=0;a+d<m;a++){int q[16];memcpy(q,p,sizeof(int)*m);int x=fnd(q,a),y=fnd(q,a+d);if(x==y)continue;q[x]=y;rec(d-1,q);} }
int main(int c,char**v){m=atoi(v[1]);int p[16];for(int i=0;i<m;i++)p[i]=i;rec(m-1,p);printf("%d %lld\n",m,cnt);}
