#include <bits/stdc++.h>
using namespace std;
static const string L="eabcdfghijk";
/* leaves on each child of v; e has no v */
static const vector<int> KID[11]={{},{},{0},{0,0},{1},{2},{0,1},{0,2},{1,1},{1,2},{2,2}};
static int lid(char c){auto p=L.find(c);assert(p!=string::npos);return p;}
static int lsize(int l){ if(l==0)return 1; int s=2; for(int k:KID[l]) s+=1+k; return s;}
struct Tree{int n=0;vector<pair<int,int>>E;vector<int>spine,start; int add(){return n++;}
  void edge(int a,int b){E.push_back({a,b});}};
/* append the letter's nodes; order: spine, v, each child then its leaves */
static void addletter(Tree&t,int l,int prev){ t.start.push_back(t.n); int u=t.add(); if(prev>=0)t.edge(prev,u); t.spine.push_back(u);
  if(l==0)return; int v=t.add(); t.edge(u,v); for(int k:KID[l]){int w=t.add();t.edge(v,w);for(int i=0;i<k;i++){int x=t.add();t.edge(w,x);}}}
static Tree build(const string&w,bool cap){Tree t;int prev=-1; if(cap){prev=t.add();} for(char c:w){addletter(t,lid(c),prev);prev=t.spine.back();} return t;}
static vector<int> colours(const Tree&t){vector<vector<int>>g(t.n);for(auto&e:t.E){g[e.first].push_back(e.second);g[e.second].push_back(e.first);}
  vector<int>c(t.n,-1),st={0};c[0]=0;while(st.size()){int x=st.back();st.pop_back();for(int y:g[x])if(c[y]<0){c[y]=1-c[x];st.push_back(y);}}
  for(int x:c)assert(x>=0);return c;}
/* sum labelling: each colour 0..size-1 once, edge sums 0..n-2 once */
static bool issum(const Tree&t,const vector<int>&f){if((int)f.size()!=t.n||(int)t.E.size()!=t.n-1)return false;auto c=colours(t);int sz[2]={0,0};for(int x:c)sz[x]++;
  vector<char>s0(t.n,0),s1(t.n,0),es(t.n,0);for(int i=0;i<t.n;i++){if(f[i]<0||f[i]>=sz[c[i]])return false;auto&s=c[i]?s1:s0;if(s[f[i]])return false;s[f[i]]=1;}
  for(auto&e:t.E){int s=f[e.first]+f[e.second];if(s<0||s>t.n-2||es[s])return false;es[s]=1;}return true;}
/* alpha-labelling from the definition */
static bool isalpha(const Tree&t,const vector<int>&g){int m=t.n-1;vector<char>u(m+1,0),d(m+1,0);for(int x:g){if(x<0||x>m||u[x])return false;u[x]=1;}
  int lo=-1,hi=m+1;for(auto&e:t.E){int a=g[e.first],b=g[e.second];int df=abs(a-b);if(df<1||d[df])return false;d[df]=1;lo=max(lo,min(a,b));hi=min(hi,max(a,b));}return lo<hi;}
