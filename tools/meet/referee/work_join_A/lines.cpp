// lines.cpp N : every graceful line of a tree on N nodes with one chosen node v on slot 0 (slots 0..N-1, lengths 1..N-1 once each, brackets form a tree).
// Written from the definitions.  Output, one per rooted tree (T, v), deg v = any:
//   T code lines throatlines                 lines with v on 0 / those with a gap under every bracket
//   Y code count                             code has the leaf y marked []: number of (line, leaf of that kind, not on v) where taking y out and closing its slot
//                                            leaves the lengths 1..N-2 once each AND v still on slot 0 (y is never v)
#include <bits/stdc++.h>
using namespace std; typedef unsigned U;
int n,N,p[20],lo[20]; vector<int> K[20]; map<string,array<long,2>> T; map<string,long> Y;
int f(int x){while(p[x]!=x)x=p[x];return x;}
string code(int u,int q,int m){vector<string>c;for(int w:K[u])if(w!=q)c.push_back(code(w,u,m));sort(c.begin(),c.end());string s=u==m?"[":"(";for(auto&x:c)s+=x;return s+(u==m?"]":")");}
void line(){
  for(int i=0;i<n;i++)K[i].clear();
  for(int l=1;l<=N;l++)K[lo[l]].push_back(lo[l]+l),K[lo[l]+l].push_back(lo[l]);
  auto&t=T[code(0,-1,-1)];t[0]++;bool th=false;for(int g=0;g<N&&!th;g++){bool a=true;for(int l=1;l<=N;l++)a&=lo[l]<=g&&g<lo[l]+l;th=a;}t[1]+=th;
  for(int y=1;y<n;y++)if(K[y].size()==1&&K[y][0]!=0){int d=abs(y-K[y][0]);U s=0;bool ok=true;for(int l=1;l<=N&&ok;l++)if(l!=d){int m=l-(lo[l]<y&&y<lo[l]+l);if(m<1||(s>>m&1))ok=false;s|=1u<<m;}
    if(ok&&s==((1u<<N)-2))Y[code(0,-1,y)]++;}
}
void rec(int l){if(!l){line();return;}for(int i=0;i+l<=N;i++){int x=f(i),y=f(i+l);if(x==y)continue;p[x]=y;lo[l]=i;rec(l-1);p[x]=x;}}
int main(int c,char**v){n=atoi(v[1]);N=n-1;for(int i=0;i<n;i++)p[i]=i;rec(N);
  for(auto&e:T)printf("T %s %ld %ld\n",e.first.c_str(),e.second[0],e.second[1]);for(auto&e:Y)printf("Y %s %ld\n",e.first.c_str(),e.second);}
