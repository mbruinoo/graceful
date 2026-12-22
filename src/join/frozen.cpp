// frozen.cpp NMAX : candidate "leaves last, one line": every T with deg v >= 3 has a line with v on 0 from which single leaves, each on a node with another branch, come off one after
// another (rest untouched) until the tree is legs-only (every leaf not on v on a node of degree 2, or a star).  Leaves on v may also go while deg v stays 3 or more.   Exhaustive.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U; int n,N; int p[20],lo[20]; vector<int> K[20]; unordered_set<U> G; map<string,bool> T; long nl;
int f(int x){while(p[x]!=x)x=p[x];return x;}
string code(int u,int q){vector<string>c;for(int w:K[u])if(w!=q)c.push_back(code(w,u));sort(c.begin(),c.end());string s="(";for(auto&x:c)s+=x;return s+")";}
unordered_set<U> Gp;
void line(){for(int i=0;i<n;i++)K[i].clear();for(int l=1;l<=N;l++)K[lo[l]].push_back(lo[l]+l),K[lo[l]+l].push_back(lo[l]);if(K[0].size()<3)return;nl++;
  bool lonly=true,good=false;for(int y=1;y<n&&!good;y++)if(K[y].size()==1){int q=K[y][0];if(q&&K[q].size()==2)continue;if(q)lonly=false;else if(K[0].size()==3)continue;
     int d=abs(y-q);bool ok=true;for(int l=1;l<=N&&ok;l++)if(l!=d){bool o=lo[l]<y&&y<lo[l]+l;ok=(l>d)==o;}if(!ok)continue;
     U k=0;for(int l=1;l<=N;l++)if(l!=d){int a=lo[l];a-=a>y;int l2=l>d?l-1:l;k|=(U)a<<(4*(l2-1));}if(Gp.count(k))good=true;}
  if(lonly)good=true;if(good){U k=0;for(int l=1;l<=N;l++)k|=(U)lo[l]<<(4*(l-1));G.insert(k);}bool&b=T[code(0,-1)];b|=good;}
void rec(int l){if(!l){line();return;}for(int i=0;i+l<=N;i++){int x=f(i),y=f(i+l);if(x==y)continue;p[x]=y;lo[l]=i;rec(l-1);p[x]=x;}}
int main(int c,char**v){for(n=4;n<=atoi(v[1]);n++){N=n-1;Gp.swap(G);G.clear();T.clear();nl=0;for(int i=0;i<n;i++)p[i]=i;rec(N);int bad=0;string e;for(auto&t:T)if(!t.second){bad++;if(e.size()<120)e+=t.first+" ";}
  printf("%d nodes: %zu trees, %ld lines, good lines %zu, trees without %d  %s\n",n,T.size(),nl,G.size(),bad,e.c_str());fflush(stdout);}}
