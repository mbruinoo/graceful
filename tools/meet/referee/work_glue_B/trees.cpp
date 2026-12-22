// trees N mode : all trees on N dots, one per line. mode r: rooted trees; mode D: (tree, every dot of largest degree) up to symmetry;
// mode d1: every dot of degree one less than largest; mode l: (T minus a leaf l, rooted at its neighbour p) prefixed by a tree number.
// Output: parenthesis code of the tree rooted at the chosen dot. Trees are made by adding a leaf everywhere and removing repeats.
#include <bits/stdc++.h>
using namespace std; typedef vector<vector<int>> G;
string code(const G&g,int v,int p){vector<string>c;for(int u:g[v])if(u!=p)c.push_back(code(g,u,v));sort(c.begin(),c.end());string s="(";for(auto&x:c)s+=x;return s+")";}
string freec(const G&g){int n=g.size();string b;// smallest code over the centres
 vector<int>deg(n),q;int left=n;for(int i=0;i<n;i++){deg[i]=g[i].size();if(deg[i]<=1)q.push_back(i);}
 while(left>2){left-=q.size();vector<int>w;for(int v:q)for(int u:g[v])if(--deg[u]==1)w.push_back(u);q=w;}
 for(int v:q){string s=code(g,v,-1);if(b.empty()||s<b)b=s;}return b;}
G parse(const string&s){G g;vector<int>st;for(char c:s){if(c=='('){int v=g.size();g.push_back({});if(st.size()){g[v].push_back(st.back());g[st.back()].push_back(v);}st.push_back(v);}else st.pop_back();}return g;}
int main(int c,char**a){int N=atoi(a[1]);string m=a[2];set<string>S={"()"};
 for(int n=2;n<=N;n++){set<string>R;for(auto&s:S){G g=parse(s);for(int v=0;v<n-1;v++){G h=g;h.push_back({v});h[v].push_back(n-1);R.insert(freec(h));}}S=R;}
 int id=0;for(auto&s:S){G g=parse(s);id++;size_t D=0;for(auto&x:g)D=max(D,x.size());set<string>o;
  for(int v=0;v<N;v++){if(m=="r"||(m=="D"&&g[v].size()==D)||(m=="d1"&&g[v].size()+1==D))o.insert(code(g,v,-1));
   if(m=="l"&&g[v].size()==1)o.insert(code(g,g[v][0],v));}
  if(m=="f")o.insert(s);
  for(auto&x:o){if(m=="l")printf("%d ",id);puts(x.c_str());}}}
