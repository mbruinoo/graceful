// n L(planted T) / L(T) for a pile of k leaves at node 0 and at most R other nodes, root anywhere. Output: L(planted)/k! , L(T)/k! = ratio, for k = 6,7,12,13,24,25,36,37. Run: ./spare_pile 3
#include <bits/stdc++.h>
using namespace std; typedef vector<int> V;
int N; V par_,x; vector<char> un,ul; int z0; long tot; vector<int> ord; 
bool fin(){ // leftover numbers' distances from x[0] = leftover lengths
 static vector<char> s; s=ul; for(int v=0;v<=N;v++)if(!un[v]){int d=abs(v-x[0]);if(s[d])return false;s[d]=1;}return true;}
void rec(int i){int n=x.size();if(i==n){tot+=fin();return;}
 int lo=0,hi=N; if(i==z0)hi=0;
 for(int v=lo;v<=hi;v++){if(un[v]||(v==0&&i!=z0))continue;int d=abs(v-x[par_[i]]);if(ul[d])continue;un[v]=ul[d]=1;x[i]=v;rec(i+1);un[v]=ul[d]=0;}}
long cnt(V p,int z,int k){par_=p;z0=z;int n=p.size();N=n-1+k;x.assign(n,0);un.assign(N+1,0);ul.assign(N+1,0);tot=0;
 for(int v=0;v<=N;v++){if((z==0)!=(v==0))continue;if(min(v,N-v)>n)continue;un[v]=1;x[0]=v;rec(1);un[v]=0;}return tot;}
int main(int c,char**a){int R=atoi(a[1]);for(int n=1;n<=R+1;n++){V p(n,0);p[0]=-1;
 function<void(int)> g=[&](int i){if(i==n){for(int r=0;r<n;r++){printf("par");for(int q=1;q<n;q++)printf(" %d",p[q]);printf(" root %d:",r);for(int k:{6,7,12,13,24,25,36,37}){V t=p;t.push_back(r);double A=cnt(t,r,k)*(r==0?1.:1.);V u=p;u.push_back(r);u.push_back(n);double B=cnt(u,n,k);
   // L counts leaf as distinct node: if r==0 leaf counted separately, fine (distinct choice of number)
   printf(" %ld/%ld=%.2f",(long)B,(long)A,B*(n+k)/A);}puts("");}return;}for(int q=(i>1?p[i-1]:0);q<i;q++){p[i]=q;g(i+1);}};g(1);}}
