// BRANCH SWAP: every node keeps its slot except one branch of v (at u) that is laid anew together with the leg of k on q.  All lines, v on 0, deg v >= 3, no leaf on v.
// ./branch n k B     B = largest branch (nodes) allowed to move.   Counts (T',v,p,q) and lines.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;int n,N,K,B;
static unsigned ready(const int*lo,const int*hi,int M){unsigned r=0;for(int g=1;g<=M;g++){int k=0;while(k<M&&lo[M-k]<g&&hi[M-k]>=g)k++;bool s=true;for(int l=M-k-1;l>=1&&s;l--)if(lo[l]<g&&hi[l]>=g)s=false;if(!s)continue;int x=g-(M-k+1);if(x>=0)r|=1u<<x;x=g+M-k;if(x<=M)r|=1u<<x;}return r;}
int main(int c,char**v){n=atoi(v[1]);K=atoi(v[2]);B=atoi(v[3]);N=n-1;int M=N+K;vector<vector<array<int,2>>>L;
 {vector<array<int,2>>e;vector<int>u(n);iota(u.begin(),u.end(),0);function<void(int,vector<int>)>r=[&](int l,vector<int>u){if(!l){int d[32]={0};for(auto&x:e)d[x[0]]++,d[x[1]]++;if(d[0]<3)return;for(auto&x:e)if(!x[0]&&d[x[1]]==1)return;L.push_back(e);return;}for(int i=0;i+l<=N;i++)if(u[i]!=u[i+l]){auto w=u;int a=u[i],b=u[i+l];for(int&z:w)if(z==a)z=b;e.push_back({i,i+l});r(l-1,w);e.pop_back();}};r(N,u);}
 struct S{long lines=0,a=0,sm=0;};map<string,S>G;
 #pragma omp parallel for schedule(dynamic,1)
 for(size_t z=0;z<L.size();z++){auto&E=L[z];vector<vector<int>>a(n);int lo[24],hi[24];for(auto&e:E){a[e[0]].push_back(e[1]);a[e[1]].push_back(e[0]);lo[e[1]-e[0]]=e[0];hi[e[1]-e[0]]=e[1];}unsigned R=ready(lo,hi,N);if(!(R&~1u))continue;
  vector<int>par(n,-1),ord{0};for(int i=0;i<(int)ord.size();i++)for(int w:a[ord[i]])if(w!=par[ord[i]])par[w]=ord[i],ord.push_back(w);
  function<string(int,int,int)>code=[&](int u,int p,int q){vector<string>s;for(int w:a[u])if(w!=par[u])s.push_back(code(w,p,q));if(u==q)s.push_back("Q");sort(s.begin(),s.end());string t=u==p?"[":"(";for(auto&x:s)t+=x;return t+(u==p?"]":")");};
  vector<unsigned>I(n,0);bool small=false;
  for(int u:a[0]){vector<int>br{u};for(int i=0;i<(int)br.size();i++)for(int w:a[br[i]])if(w!=par[br[i]])br.push_back(w);if((int)br.size()>B)continue;small=true;
   unsigned inb=0;for(int w:br)inb|=1u<<w;unsigned P0=0,U0=0;int l2[24],h2[24];for(int s=0;s<n;s++)if(!(inb>>s&1))P0|=1u<<s;for(int l=1;l<=N;l++)if(!(inb>>lo[l]&1)&&!(inb>>hi[l]&1)){U0|=1u<<l;l2[l]=lo[l];h2[l]=hi[l];}
   int pos[24];for(int s=0;s<n;s++)pos[s]=s;
   for(int q=0;q<n;q++){ // new nodes: branch in order, then the leg
    function<void(int,unsigned,unsigned)>r=[&](int i,unsigned P,unsigned U){if(i==(int)br.size()+K){unsigned rr=ready(l2,h2,M);for(int p=1;p<n;p++)if((R>>p&1)&&(rr>>pos[p]&1))I[q]|=1u<<p;return;}
     int at=i<(int)br.size()?pos[par[br[i]]]:i==(int)br.size()?pos[q]:pos[n];for(int s=1;s<=M;s++){int l=abs(s-at);if((P>>s&1)||(U>>l&1))continue;if(i<(int)br.size()){int sv=pos[br[i]];pos[br[i]]=s;l2[l]=min(s,at);h2[l]=max(s,at);r(i+1,P|1u<<s,U|1u<<l);pos[br[i]]=sv;}else{int sv=pos[n];pos[n]=s;l2[l]=min(s,at);h2[l]=max(s,at);r(i+1,P|1u<<s,U|1u<<l);pos[n]=sv;}}};
    r(0,P0,U0);}}
  map<string,int>loc;for(int p=1;p<n;p++)if(R>>p&1)for(int q=0;q<n;q++)loc[code(0,p,q)]|=I[q]>>p&1;
  #pragma omp critical
  for(auto&t:loc){S&s=G[t.first];s.lines++;s.a+=t.second;s.sm+=small;}}
 long C=0,na=0,ns=0;double sh=0;vector<pair<long,string>>ex;for(auto&e:G){C++;ns+=!e.second.sm;if(e.second.sm&&!e.second.a){na++;ex.push_back({e.second.lines,e.first});}sh+=1.*e.second.a/e.second.lines;}sort(ex.rbegin(),ex.rend());
 printf("T' %d leg %d, v without leaves, branch of up to %d nodes laid anew: cases %ld, no such branch %ld, no line works %ld, mean share of lines %.2f |",n,K,B,C,ns,na,sh/C);for(size_t i=0;i<ex.size()&&i<4;i++)printf(" %ld %s",ex[i].first,ex[i].second.c_str());puts("");}
