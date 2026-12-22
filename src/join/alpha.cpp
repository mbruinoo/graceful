// alpha.cpp N : all throat lines (all brackets pass over one gap) of all trees on N nodes.  depth t of a node = slots between it and the throat.
// "H code mask": tree rooted at v = slot 0, node q marked [] or [..], mask of depths of q.   "B code mask m2": branch rooted at b, mask of the numbers of slots behind b
// (on its own side, away from the throat).   Lines are counted up to nothing.
#include <bits/stdc++.h>
using namespace std; typedef unsigned U;
int N,n,a; int p[20]; int lo[20]; map<string,U> H,Bm; long cnt=0;
int f(int x){while(p[x]!=x)x=p[x];return x;}
vector<int> K[20];
string code(int u,int q,int m){vector<string>c;for(int w:K[u])if(w!=q)c.push_back(code(w,u,m));sort(c.begin(),c.end());string s=u==m?"[":"(";for(auto&x:c)s+=x;return s+(u==m?"]":")");}
void line(){cnt++;for(int i=0;i<n;i++)K[i].clear();for(int l=1;l<=N;l++)K[lo[l]].push_back(lo[l]+l),K[lo[l]+l].push_back(lo[l]);
  for(int q=0;q<n;q++){H[code(0,-1,q)]|=1u<<(q<a?a-1-q:q-a);} for(int b=0;b<n;b++)Bm[code(b,-1,-1)]|=1u<<(b<a?b:N-b);}
void rec(int l){if(!l){line();return;}for(int i=max(0,a-l);i<a&&i+l<=N;i++){int x=f(i),y=f(i+l);if(x==y)continue;p[x]=y;lo[l]=i;rec(l-1);p[x]=x;}}
int main(int c,char**v){n=atoi(v[1]);N=n-1;for(a=1;a<n;a++){for(int i=0;i<n;i++)p[i]=i;rec(N);}
  for(auto&e:H)printf("H %s %u\n",e.first.c_str(),e.second);for(auto&e:Bm)printf("B %s %u\n",e.first.c_str(),e.second);fprintf(stderr,"%d nodes, %ld throat lines\n",n,cnt);}
