// Number rules phi:[0,m-1]->[0,N-1] that keep edge lengths different in every graceful tree on m nodes.
// Uses the pair lemma (notes/fresh_eyes.md, Lemma 1; rules.cpp confirms the exceptional list for m<=10 by listing all trees).
// SIDE=1: one map for the side of v and one for the other, compatibility read off all graceful trees (m<=9).
#include <bits/stdc++.h>
using namespace std; int m,N; 
bool exc(int a,int b,int c,int d){int L=m-1;if(b-a==d-c)return true; if(b==c||d==a){int lo=min(a,c),hi=max(b,d);if(lo==0&&hi==L)return true;
  int mid=b==c?b:a; if((lo==0&&mid==1&&hi==L-1)||(lo==1&&mid==L-1&&hi==L))return true;} return false;}
vector<int> f; vector<char> us; long long cnt,aff; vector<vector<int>> ex;
bool good(int t){for(int a=0;a<t;a++){int F=abs(f[t]-f[a]);for(int d=1;d<=t;d++)for(int c=0;c<d;c++)if(abs(f[d]-f[c])==F&&!exc(a,t,c,d))return false;}return true;}
void sol(int t){if(t==m){cnt++;bool A=true;for(int i=2;i<m;i++)if(f[i]-f[i-1]!=f[1]-f[0])A=false;if(A)aff++;else if(ex.size()<3)ex.push_back(f);return;}
 for(int v=0;v<N;v++)if(!us[v]){f[t]=v;if(good(t)){us[v]=1;sol(t+1);us[v]=0;}}}
set<array<int,4>> ok; int p[32]; int fnd(vector<int>&q,int x){while(q[x]!=x)x=q[x];return x;}
void rec(int k,vector<int> q){if(!k){vector<int>c(m,-1);c[0]=0;bool ch=true;while(ch){ch=false;for(int d=1;d<m;d++){int a=p[d],b=a+d;if(c[a]>=0&&c[b]<0)c[b]=1-c[a],ch=true;if(c[b]>=0&&c[a]<0)c[a]=1-c[b],ch=true;}}
  for(int d=1;d<m;d++)for(int e=1;e<d;e++){int x=c[p[d]]?p[d]+d:p[d],z=c[p[e]]?p[e]+e:p[e];array<int,4>k1{x,2*p[d]+d-x,z,2*p[e]+e-z},k2{z,2*p[e]+e-z,x,2*p[d]+d-x};ok.insert(k1);ok.insert(k2);}return;}
 for(int i=0;i+k<m;i++){int a=fnd(q,i),b=fnd(q,i+k);if(a==b)continue;auto r=q;r[a]=b;p[k]=i;rec(k-1,r);}}
int A[32],B[32]; long long sc; vector<string> sx;
// order: A0,B0?,A1,B1,...  (B0 and A(m-1)... allowed; 0 is always on side A so B0 is unused)
bool gs(int t){ // t = 2i (A_i) or 2i+1 (B_i): compare edges using the newest value with all edges
 auto FA=[&](int i){return 2*i<=t;};auto FB=[&](int i){return i>0&&2*i+1<=t;};
 int i=t/2;bool isA=t%2==0;for(int j=0;j<m;j++){int x=isA?i:j,y=isA?j:i;if(x==y||!FA(x)||!FB(y))continue;int F=abs(A[x]-B[y]);if(F==0)return false;
  for(int z=0;z<m;z++)for(int w=1;w<m;w++){if(z==w||!FA(z)||!FB(w)||abs(z-w)==abs(x-y))continue;if(abs(A[z]-B[w])==F&&ok.count({x,y,z,w}))return false;}}return true;}
void ss(int t){if(t==2*m){bool same=true;int e=A[1]-A[0];for(int i=1;i<m;i++)if((i<m-1&&A[i]!=A[0]+e*i)||B[i]!=A[0]+e*i)same=false;if(!same||abs(e)!=1){sc++;if(sx.size()<3){string s="A";for(int i=0;i<m-1;i++)s+=" "+to_string(A[i]);s+=" B";for(int i=1;i<m;i++)s+=" "+to_string(B[i]);sx.push_back(s);}}return;}
 if(t==1){ss(2);return;} if(t==2*m-2){A[m-1]=-999;ss(t+1);return;} /* m-1 is always next to 0, so never on side A */ int i=t/2;for(int v=0;v<N;v++){bool dup=false;if(t%2==0){for(int j=0;j<i;j++)if(A[j]==v)dup=true;A[i]=v;}else{for(int j=1;j<i;j++)if(B[j]==v)dup=true;B[i]=v;}if(dup)continue;if(gs(t))ss(t+1);}}
int main(int c,char**v){int M=atoi(v[1]);bool side=getenv("SIDE");for(m=3;m<=M;m++){int h=(m-1)/2;
  if(side){ok.clear();vector<int>q(m);iota(q.begin(),q.end(),0);rec(m-1,q);}
  for(int s=0;s<=h;s++){N=m+s;if(side){sc=0;sx.clear();ss(0);printf("m=%d s=%d two-sided rules other than shift/mirror: %lld",m,s,sc);for(auto&x:sx)printf(" [%s]",x.c_str());puts("");}
   else{f.assign(m,0);us.assign(N,0);cnt=aff=0;ex.clear();sol(0);printf("m=%d s=%d rules %lld shift/mirror %lld",m,s,cnt,aff);for(auto&x:ex){printf(" [");for(int y:x)printf("%d ",y);printf("]");}puts("");}fflush(stdout);}}}
