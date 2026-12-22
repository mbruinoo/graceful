// All graceful lines of all trees on n nodes, grouped by rooted tree (T', v), v on slot 0.
// For every node class p: share of p-ready lines (sorted-gap rule, README 24). For j = 1, 2, ...: graph on the lines
// of one (T', v), joined when at most j brackets change place.
// usage: scan n [dom [show]] ; show = j: print the lines that do not reach a ready line with j brackets a step; dom=1 (default): v of largest degree and deg p + 1 <= deg v, p != v.  dom=2: deg v >= 3, any p != v. 
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U;
int n,N,dom=1,show=0; vector<int> pos; 
struct Line{U k; vector<unsigned char> dummy;};
unordered_map<string,int> gid; vector<vector<U>> G; vector<string> name;
string code(const vector<vector<int>>&a,int u,int par,int mark){vector<string>c;for(int w:a[u])if(w!=par)c.push_back(code(a,w,u,mark));sort(c.begin(),c.end());string s=u==mark?"[":"(";for(auto&x:c)s+=x;return s+(u==mark?"]":")");}
int par_[20]; int fnd(int x){while(par_[x]!=x)x=par_[x];return x;}
void adjof(U k,vector<vector<int>>&a){a.assign(n,{});for(int l=1;l<=N;l++){int i=(k>>(4*(l-1)))&15;a[i].push_back(i+l);a[i+l].push_back(i);}}
// v may not be isolated: 0-N always there.
void rec(int l,U k){ if(!l){vector<vector<int>>a;adjof(k,a);int D=a[0].size(),M=0;for(auto&x:a)M=max(M,(int)x.size());
    if(dom==1&&D<M)return; if(dom==2&&D<3)return;
    string s=code(a,0,-1,-1);auto it=gid.find(s);if(it==gid.end()){it=gid.emplace(s,G.size()).first;G.push_back({});name.push_back(s);}G[it->second].push_back(k);return;}
  for(int i=0;i+l<=N;i++){int x=fnd(i),y=fnd(i+l);if(x==y)continue;par_[x]=y;rec(l-1,k|((U)i<<(4*(l-1))));par_[x]=x;}}
int readyslots(U k,int*out){ // slots p that can take a leaf
  int c=0;for(int s=1;s<=N+1;s++){int K=0,mn=99;for(int l=1;l<=N;l++){int i=(k>>(4*(l-1)))&15;if(i<s&&s<=i+l){K++;mn=min(mn,l);}}
    if(K&&mn!=N-K+1)continue;int d=N+1-K;if(s-d>=0)out[c++]=s-d;if(s+d-1<=N)out[c++]=s+d-1;}return c;}
int diff(U a,U b){U x=a^b;x|=x>>1;x|=x>>2;x&=0x1111111111111111ULL;return __builtin_popcountll(x);}
int main(int c,char**v){n=atoi(v[1]);N=n-1;if(c>2)dom=atoi(v[2]);if(c>3)show=atoi(v[3]);int verbose=c>4;for(int i=0;i<n;i++)par_[i]=i;rec(N,0);
  long L=0;size_t mx=0;for(auto&g:G){L+=g.size();mx=max(mx,g.size());}
  printf("n=%d dom=%d rooted trees %zu lines %ld largest group %zu\n",n,dom,G.size(),L,mx);
  const int J=N+1; vector<long> conn(J+2),allreach(J+2),linereach(J+2),maxst(J+2); long cases=0,none=0,lp=0;double sumshare=0;vector<double>sh;
  vector<long> bottl(J+2),one(J+2);
  vector<string> shw;
  #pragma omp parallel for schedule(dynamic)
  for(size_t gi=0;gi<G.size();gi++){auto&g=G[gi];int m=g.size();
    vector<vector<int>>a; map<string,vector<char>> rd; // p class -> ready flag
    {adjof(g[0],a);for(int p=1;p<n;p++){if(dom==1&&a[p].size()+1>a[0].size())continue;rd[code(a,0,-1,p)].assign(m,0);}}
    for(int t=0;t<m;t++){int o[64],q=readyslots(g[t],o);adjof(g[t],a);for(int i=0;i<q;i++)if(o[i]){auto it=rd.find(code(a,0,-1,o[i]));if(it!=rd.end())it->second[t]=1;}}
    // one-shot distances and bottleneck
    vector<long> cn(J+2),ar(J+2),lr(J+2),ms(J+2),bo(J+2),on(J+2);
    vector<unsigned char> D; bool big=m>40000; 
    long nn=0,cs=0;vector<double>s2;
    for(auto&r:rd){long z=0;for(char x:r.second)z+=x;cs++;if(!z){nn++;
        #pragma omp critical
        shw.push_back(r.first+" lines "+to_string(m));}s2.push_back((double)z/m);}
    // BFS per j
    vector<vector<int>> nb; int need=-1;
    vector<vector<array<int,2>>> byj(J+1);
    if(!big){for(int x=0;x<m;x++)for(int y=0;y<x;y++){int d=diff(g[x],g[y]);if(d<=6)byj[d].push_back({x,y});}}
    nb.assign(m,{});vector<int>uf(m);iota(uf.begin(),uf.end(),0);function<int(int)>f=[&](int x){while(uf[x]!=x)x=uf[x]=uf[uf[x]];return x;};int comp=m;
    for(int j=1;j<=6&&!big;j++){for(auto&e:byj[j]){nb[e[0]].push_back(e[1]);nb[e[1]].push_back(e[0]);int x=f(e[0]),y=f(e[1]);if(x!=y){uf[x]=y;comp--;}}
      if(comp==1){cn[j]=1;if(need<0)need=j;}
      for(auto&r:rd){vector<int>dist(m,-1);deque<int>q;for(int x=0;x<m;x++)if(r.second[x]){dist[x]=0;q.push_back(x);}if(q.empty())continue;
        int far=0;long got=0;while(q.size()){int x=q.front();q.pop_front();got++;far=dist[x];for(int y:nb[x])if(dist[y]<0){dist[y]=dist[x]+1;q.push_back(y);}}
        if(got==m)ar[j]++;else if(j==show){
        #pragma omp critical
        {int tt=0;for(int x=0;x<m;x++)if(dist[x]<0&&!tt++){printf("  stuck j=%d %s, %ld of %d lines, e.g.",j,r.first.c_str(),m-got,m);for(int l=N;l;l--){int i=(g[x]>>(4*(l-1)))&15;printf(" %d-%d",i,i+l);}puts("");}}}lr[j]+=got;ms[j]=max(ms[j],(long)far);}}
    #pragma omp critical
    {cases+=cs;none+=nn;for(double x:s2)sh.push_back(x);if(!big)lp+=(cs-nn)*(long)m;for(int j=1;j<=6;j++){conn[j]+=cn[j];allreach[j]+=ar[j];linereach[j]+=lr[j];maxst[j]=max(maxst[j],ms[j]);}
     if(big)printf("skipped big group %s %d\n",name[gi].c_str(),m); if(need<0&&verbose)printf("not connected at 6: %s %d\n",name[gi].c_str(),m);}
  }
  sort(sh.begin(),sh.end());double s=0;for(double x:sh)s+=x;
  printf("cases (T',v,p) %ld, none ready %ld; share ready: mean %.3f, min nonzero %.4f, 5%% %.3f, median %.3f\n",cases,none,s/cases,*upper_bound(sh.begin(),sh.end(),0.0),sh[sh.size()/20],sh[sh.size()/2]);
  if(shw.size()<40||verbose)for(auto&x:shw)printf("  none: %s\n",x.c_str());
  for(int j=1;j<=6;j++)printf("j=%d connected %ld/%zu ; cases all lines reach %ld/%ld ; share of (line,p) reaching %.5f ; most steps %ld\n",j,conn[j],G.size(),allreach[j],cases-none,(double)linereach[j]/lp,maxst[j]);
}
