#pragma once
#include "common.h"
// larger blocks for the parity cases, found by special.cpp: lines "x|y|s p q a b : places".  Each is tested here from the definition before it is used.
struct Lg{string x,y;int s,p,q,a,b;};vector<Lg> lg;
void loadlg(const char*fn){ifstream f(fn);string l;while(getline(f,l)){for(char&c:l)if(c=='|')c=' ';istringstream i(l);Lg z;string t;i>>z.x>>z.y>>z.s>>z.p>>z.q>>z.a>>z.b>>t;vector<int> pl;int k;while(i>>k)pl.push_back(k);
  // nodes in reading order, first x then y; strand colours 0 and s
  vector<int> col,par;int S[2]={0,0},e[2],f0[2];for(int t=0;t<2;t++){const string&w=t?z.y:z.x;int pr=-1;for(size_t j=0;j<w.size();j++){int c=((t?z.s:0)+j)&1;par.push_back(pr);col.push_back(c);S[c]++;pr=col.size()-1;if(!j)f0[t]=pr;e[t]=pr;int u=pr;for(int m=0;m<w[j]-'0';m++){par.push_back(u);col.push_back(1-col[u]);u=col.size()-1;S[col[u]]++;}}}
  int n=col.size();set<pair<int,int>> P;set<int> D;if((int)pl.size()!=n)abort();for(int v=0;v<n;v++){if(pl[v]<0||pl[v]>=S[col[v]])abort();P.insert({col[v],pl[v]});if(par[v]>=0)D.insert(pl[v]+pl[par[v]]);}if((int)P.size()!=n||(int)D.size()!=n-2||*D.rbegin()!=n-3||pl[f0[0]]!=z.p||pl[f0[1]]!=z.q||S[col[e[0]]]-1-pl[e[0]]!=z.a||S[col[e[1]]]-1-pl[e[1]]!=z.b)abort();lg.push_back(z);}printf("larger blocks for parity read and tested: %zu\n",lg.size());}
template<class F> bool bylarger(const string&w,int s,int p,int q,F closed){int L=w.size(),n=nodes(w);for(auto&z:lg)if(z.s==s&&z.p==p&&z.q==q){int i=z.x.size(),j=z.y.size();if(i+j>=L||n-nodes(z.x)-nodes(z.y)<19||w.compare(0,i,z.x))continue;bool m=true;for(int k=0;k<j&&m;k++)m=w[L-1-k]==z.y[k];if(m&&closed(w.substr(i,L-i-j),z.a,z.b))return true;}return false;}
