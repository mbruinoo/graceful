// Are all lines of (T,v) joined by steps with at most J brackets changing place? Growing sets, so faster than comps.cpp. usage: conn n var J ; prints every tree that is not joined
#include "lib.h"
int main(int c,char**v){int n=atoi(v[1]);Dist D{n-1,atoi(v[2])};int J=atoi(v[3]);
 // enumeration in parallel: split on the places of the longest brackets
 int N=n-1;struct P{U k;array<char,16>p;};vector<P>pre;function<void(int,U,array<char,16>)>sp=[&](int l,U k,array<char,16>p){if(l==N-4){pre.push_back({k,p});return;}for(int i=0;i+l<=N;i++){if(p[i]==p[i+l])continue;auto q=p;for(auto&x:q)if(x==p[i])x=p[i+l];sp(l-1,k|((U)i<<(4*(l-1))),q);}};array<char,16>p0;for(int i=0;i<16;i++)p0[i]=i;sp(N,0,p0);
 unordered_map<string,vector<U>>R;
 #pragma omp parallel
 {unordered_map<string,vector<U>>L;Adj a;function<void(int,U,array<char,16>)>rec=[&](int l,U k,array<char,16>p){if(!l){int dg[16]={0};for(int t=1;t<=N;t++)dg[at(k,t)]++,dg[at(k,t)+t]++;for(int i=1;i<n;i++)if(dg[i]>dg[0])return;adj(k,N,a);L[code(a,0,-1)].push_back(k);return;}for(int i=0;i+l<=N;i++){if(p[i]==p[i+l])continue;auto q=p;for(auto&x:q)if(x==p[i])x=p[i+l];rec(l-1,k|((U)i<<(4*(l-1))),q);}};
  #pragma omp for schedule(dynamic,1)
  for(size_t i=0;i<pre.size();i++)rec(N-4,pre[i].k,pre[i].p);
  #pragma omp critical
  for(auto&e:L){auto&r=R[e.first];r.insert(r.end(),e.second.begin(),e.second.end());}}
 vector<pair<string,vector<U>>>G(make_move_iterator(R.begin()),make_move_iterator(R.end()));sort(G.begin(),G.end(),[](auto&a,auto&b){return a.second.size()>b.second.size();});long tot=0;for(auto&g:G)tot+=g.second.size();fprintf(stderr,"n=%d trees %zu lines %ld largest %zu\n",n,G.size(),tot,G[0].second.size());
 long bad=0,outs=0;
 #pragma omp parallel for schedule(dynamic,1)
 for(size_t g=0;g<G.size();g++){auto&A=G[g].second;int m=A.size();vector<vector<int>>M(m);for(int i=0;i<m;i++)M[i]=D.ms(A[i]);vector<int>un(m);iota(un.begin(),un.end(),0);vector<int>S;
  while(!un.empty()){vector<int>q{un.back()};un.pop_back();for(size_t h=0;h<q.size()&&!un.empty();h++){int x=q[h];for(size_t i=0;i<un.size();){int y=un[i];if(D.d(A[x],M[x],A[y],M[y])<=J){q.push_back(y);un[i]=un.back();un.pop_back();}else i++;}}S.push_back(q.size());}
  if(S.size()>1){int b=*max_element(S.begin(),S.end());
   #pragma omp critical
   {bad++;outs+=m-b;if(bad<=6)printf("  not joined: %s, %d lines, %zu components, largest %d\n",G[g].first.c_str(),m,S.size(),b);}}}
 printf("n=%d var=%d J=%d: trees %zu, not joined %ld, lines outside the largest component %ld of %ld\n",n,D.var,J,G.size(),bad,outs,tot);}
