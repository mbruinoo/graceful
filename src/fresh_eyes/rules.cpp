// (1) For m: which pairs of edges {a,b},{c,d} of different lengths lie together in some graceful tree on 0..m-1?  prints the missing pairs.
//     The same with the two sides told apart relative to 0 (edge written (x,y), x on the side of 0).
// (2) all maps phi:[0,m-1]->[0,N-1] injective with phi(pair) lengths different whenever a graceful tree holds both edges; N from m to M.
#include <bits/stdc++.h>
using namespace std; int m; set<array<int,4>> ok, okS; vector<int> par; int p[32];
int fnd(vector<int>&q,int x){while(q[x]!=x)x=q[x];return x;}
long long trees=0;
void rec(int k,vector<int> q){ if(k==0){trees++; vector<int> col(m,-1);col[0]=0;bool ch=true;while(ch){ch=false;for(int d=1;d<m;d++){int a=p[d],b=a+d;if(col[a]>=0&&col[b]<0){col[b]=1-col[a];ch=true;}if(col[b]>=0&&col[a]<0){col[a]=1-col[b];ch=true;}}}
  for(int d=1;d<m;d++)for(int e=1;e<d;e++){ok.insert({p[d],d,p[e],e});int a=p[d]+(col[p[d]]?d:0),c=p[e]+(col[p[e]]?e:0);okS.insert({a,2*p[d]+d-a,c,2*p[e]+e-c});}return;}
 for(int i=0;i+k<m;i++){int a=fnd(q,i),b=fnd(q,i+k);if(a==b)continue;auto r=q;r[a]=b;p[k]=i;rec(k-1,r);}}
int N;vector<int> phi;vector<char>used;long long cnt;vector<vector<int>> sols;
bool good(int t){ // edges with larger end t against all edges within [0,t]
 for(int a=0;a<t;a++){int D=t-a,F=abs(phi[t]-phi[a]);for(int d=1;d<=t;d++)for(int c=0;c<d;c++){int E=d-c;if(E==D)continue;if(abs(phi[d]-phi[c])!=F)continue;
   array<int,4> k=D>E?array<int,4>{a,D,c,E}:array<int,4>{c,E,a,D};if(ok.count(k))return false;}}return true;}
void sol(int t){if(t==m){cnt++;sols.push_back(phi);return;}for(int v=0;v<N;v++)if(!used[v]){phi[t]=v;if(!good(t))continue;used[v]=1;sol(t+1);used[v]=0;}}
int main(int c,char**v){int M=atoi(v[1]);for(m=3;m<=M;m++){ok.clear();okS.clear();trees=0;vector<int>q(m);iota(q.begin(),q.end(),0);rec(m-1,q);
  int miss=0,tot=0;string s;for(int d=1;d<m;d++)for(int e=1;e<d;e++)for(int a=0;a+d<m;a++)for(int b=0;b+e<m;b++){tot++;if(!ok.count({a,d,b,e})){miss++;if(miss<7)s+=" {"+to_string(a)+","+to_string(a+d)+"}&{"+to_string(b)+","+to_string(b+e)+"}";}}
  int ms=0;string s2;for(int x=0;x<m;x++)for(int y=1;y<m;y++)for(int z=0;z<m;z++)for(int w=1;w<m;w++){if(x==y||z==w||x==w||y==z)continue;if(abs(x-y)<=abs(z-w))continue;if(!okS.count({x,y,z,w})){ms++;if(ms<5)s2+=" ("+to_string(x)+","+to_string(y)+")("+to_string(z)+","+to_string(w)+")";}}
  printf("m=%d trees=%lld pairs %d missing %d%s | sided missing %d%s\n",m,trees,tot,miss,s.c_str(),ms,s2.c_str());
  if(m<=8)for(N=m;N<=2*m+1;N++){phi.assign(m,0);used.assign(N,0);cnt=0;sols.clear();sol(0);int aff=0;string ex;for(auto&f:sols){bool A=true;for(int i=2;i<m;i++)if(f[i]-f[i-1]!=f[1]-f[0])A=false;if(A)aff++;else if(ex.size()<60){ex+=" [";for(int x:f)ex+=to_string(x)+" ";ex+="]";}}
   printf("   N=%d rules %lld affine %d%s\n",N,cnt,aff,ex.c_str());}fflush(stdout);}}
