// Complete list of alpha-labelled trees with <= 3 edges per node on n nodes, built from the LABELS, not from a tree:
// for every k and every length d choose the one edge (x, x+d) with x < k <= x+d; no cycle, no node over 3 edges.
// Reads "n canon word" (census.py), prints the lobsters never met.   ./alpha_census N < lob.txt
#include <bits/stdc++.h>
using namespace std; int n,K; vector<int> adj[32]; int comp[32]; unordered_map<string,string> want; long long leaves;
unordered_set<unsigned long long> seen;
string f(int v,int p){vector<string>c;for(int w:adj[v])if(w!=p)c.push_back(f(w,v));sort(c.begin(),c.end());string s="(";for(auto&x:c)s+=x;return s+")";}
string canon(){vector<int>d(n),lv;for(int i=0;i<n;i++){d[i]=adj[i].size();if(d[i]<=1)lv.push_back(i);}int left=n;
 while(left>2){left-=lv.size();vector<int>nx;for(int v:lv){d[v]=0;for(int w:adj[v])if(d[w]>0&&--d[w]==1)nx.push_back(w);}lv=nx;}
 string b;for(int v:lv){string s=f(v,-1);if(b.empty()||s<b)b=s;}return b;}
void go(int d){ if(d==0){leaves++;want.erase(canon());return;}
 if(want.empty())return;
 for(int x=max(0,K-d);x<K&&x+d<n;x++){int y=x+d;if(adj[x].size()>=3||adj[y].size()>=3||comp[x]==comp[y])continue;
  int sv[32];copy(comp,comp+n,sv);int a=comp[x],b=comp[y];for(int i=0;i<n;i++)if(comp[i]==b)comp[i]=a;
  adj[x].push_back(y);adj[y].push_back(x);go(d-1);adj[x].pop_back();adj[y].pop_back();copy(sv,sv+n,comp);}}
int main(int c,char**v){int N=atoi(v[1]);map<int,unordered_map<string,string>>L;string s,w;int m;while(cin>>m>>s>>w)L[m][s]=w;
 for(n=3;n<=N;n++){want=L[n];size_t t=want.size();leaves=0;for(K=1;K<=n/2;K++){for(int i=0;i<n;i++)comp[i]=i,adj[i].clear();go(n-1);}
  printf("n=%d lobsters %zu, alpha-labelled trees looked at %lld%s, without alpha:",n,t,leaves,want.empty()?" (stopped: all met)":"");for(auto&p:want)printf(" %s",p.second.c_str());puts("");fflush(stdout);}}
