// count trees on n nodes for which every node takes every place of its side in some alpha-labelling
#include <bits/stdc++.h>
using namespace std; int n; vector<int> par; vector<int> side; int A,B;
vector<int> ord,pr,sd; int f; bool dfs(int i,unsigned ua,unsigned ub,unsigned us,vector<int>&p){
 if(i==n) return true; int v=ord[i]; int S=sd[v]?B:A; unsigned u=sd[v]?ub:ua; int q=p[pr[v]];
 for(int t=0;t<S;t++) if(!(u>>t&1)&&!(us>>(t+q)&1)){p[v]=t; if(dfs(i+1,sd[v]?ua:ua|1u<<t,sd[v]?ub|1u<<t:ub,us|1u<<(t+q),p)) return true;} return false;}
int main(int c,char**a){n=atoi(a[1]); vector<int> e(2*(n-1)); long T=0,U=0,Z=0,E=0; 
 while(true){bool ok=true; for(auto&x:e) if(scanf("%d",&x)!=1){ok=false;break;} if(!ok)break; T++;
 vector<vector<int>> g(n); for(int i=0;i<n-1;i++){g[e[2*i]].push_back(e[2*i+1]);g[e[2*i+1]].push_back(e[2*i]);}
 bool full=true,zero=true; for(int v=0;v<n&&(full||zero);v++){ord.assign(1,v);pr.assign(n,-1);sd.assign(n,0);
  for(int i=0;i<(int)ord.size();i++)for(int w:g[ord[i]])if(w!=pr[ord[i]]){pr[w]=ord[i];sd[w]=!sd[ord[i]];ord.push_back(w);}
  B=accumulate(sd.begin(),sd.end(),0);A=n-B;
  for(int t=0;2*t<A&&(full||(zero&&t==0));t++){vector<int>p(n);p[v]=t; if(!dfs(1,1u<<t,0,0,p)){full=false;if(t==0)zero=false;}}}
 U+=full;E+=full&&2*A==n;Z+=zero;}
 printf("n=%d trees=%ld every node on place 0=%ld every node on every place of its side=%ld, of these with equal sides=%ld\n",n,T,Z,U,E);}
