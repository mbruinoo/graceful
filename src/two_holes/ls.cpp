// ls p sizes count seconds seed: random trees with p edges (Pruefer), v a random node of 3+ neighbours, random nodes w_i
// (all different from each other and from v). Weighted local search for a hole at each w_i (v on 0). It only FINDS
// solutions (every one is re-checked from scratch); a request it does not solve is "open", not refuted.
// Requests with sum condition p < t_i t_j - max(t_i,t_j) (no two strides exist) are counted as "none by arithmetic".
#include <bits/stdc++.h>
using namespace std;
int main(int ac,char**av){
 int p=atoi(av[1]);vector<int>T;{stringstream ss(av[2]);string x;while(getline(ss,x,','))T.push_back(atoi(x.c_str()));}
 int count=atoi(av[3]);double secs=atof(av[4]);mt19937_64 R(atoi(av[5])),S(999+atoi(av[5]));
 int h=T.size(),n=p+1,N=n;for(int t:T)N+=t;int solved=0,openc=0;double sum=0,mx=0;
 for(int z=0;z<count;z++){
  vector<vector<int>>a;vector<pair<int,int>>E;int v;vector<int>W;
  while(true){vector<int>pr(n-2),deg(n,1);for(int&x:pr){x=R()%n;deg[x]++;}a.assign(n,{});E.clear();
   set<int>lv;for(int i=0;i<n;i++)if(deg[i]==1)lv.insert(i);
   for(int x:pr){int l=*lv.begin();lv.erase(lv.begin());E.push_back({l,x});if(--deg[x]==1)lv.insert(x);}
   E.push_back({*lv.begin(),*lv.rbegin()});for(auto&e:E){a[e.first].push_back(e.second);a[e.second].push_back(e.first);}
   vector<int>V;for(int i=0;i<n;i++)if(a[i].size()>=3)V.push_back(i);if(V.empty())continue;v=V[R()%V.size()];
   vector<int>o;for(int i=0;i<n;i++)if(i!=v)o.push_back(i);shuffle(o.begin(),o.end(),R);W.assign(o.begin(),o.begin()+h);break;}
  // admissible strides
  auto strides_ok=[&](const vector<int>&k){set<int>L;for(int i=0;i<h;i++)for(int x=1;x<=T[i];x++){int l=k[i]*x;if(l>=N||!L.insert(l).second)return false;}return true;};
  vector<vector<int>>K;{vector<int>k(h,1);function<void(int)>f=[&](int i){if(i==h){if(strides_ok(k))K.push_back(k);return;}for(k[i]=1;k[i]*T[i]<N;k[i]++)f(i+1);};f(0);}
  if(K.empty()){printf("p %d sizes %s: none by arithmetic\n",p,av[2]);return 0;}
  auto t0=chrono::steady_clock::now();bool done=false;double el=0;
  while(!done&&el<secs){
   // small strides are tried more often
   vector<int>k=K[min(S()%K.size(),S()%K.size())];vector<int>e(h,1),f(n),used(N,0);
   {vector<int>o(N-1);iota(o.begin(),o.end(),1);shuffle(o.begin(),o.end(),S);int j=0;for(int u=0;u<n;u++)f[u]=u==v?0:o[j++];}
   for(int i=0;i<h;i++)e[i]=f[W[i]]<N/2?1:-1;
   vector<int>cn(N,0),cl(N,0),wn(N,1),wl(N,1);long long cost=0;int viol=0,wo=1;
   auto num=[&](int x,int d){if(x<0||x>=N){cost+=d*wo;viol+=d;return;}if(d>0){if(cn[x]++>=1){cost+=wn[x];viol++;}}else{if(--cn[x]>=1){cost-=wn[x];viol--;}}};
   auto len=[&](int l,int d){if(d>0){if(cl[l]++>=1){cost+=wl[l];viol++;}}else{if(--cl[l]>=1){cost-=wl[l];viol--;}}};
   auto hole=[&](int i,int d){for(int x=1;x<=T[i];x++)num(f[W[i]]+e[i]*k[i]*x,d);};
   for(int u=0;u<n;u++)num(f[u],1);for(int i=0;i<h;i++){hole(i,1);for(int x=1;x<=T[i];x++)len(k[i]*x,1);}
   for(auto&q:E)len(abs(f[q.first]-f[q.second]),1);
   auto setn=[&](int u,int x){ // move node u to number x (unconnected edge bookkeeping kept exact)
     num(f[u],-1);for(int i=0;i<h;i++)if(W[i]==u)hole(i,-1);for(int w:a[u])len(abs(f[u]-f[w]),-1);
     f[u]=x;for(int w:a[u])len(abs(f[u]-f[w]),1);num(x,1);for(int i=0;i<h;i++)if(W[i]==u)hole(i,1);};
   vector<int>at(N,-1);for(int u=0;u<n;u++)at[f[u]]=u;
   vector<vector<int>>tabu(n,vector<int>(N,0));
   for(int it=0;it<40000;it++){
    if(!viol){done=true;break;}
    if((it&255)==0){el=chrono::duration<double>(chrono::steady_clock::now()-t0).count();if(el>=secs)break;}
    long long best=LLONG_MAX;int bu=-1,bx=-1,cnt=0;
    for(int u=0;u<n;u++){if(u==v)continue;int old=f[u];
     for(int x=1;x<N;x++){if(x==old)continue;int o=at[x];if(o>=0&&o<u)continue;
      // exact cost after the move or swap
      if(o>=0){setn(o,old);}setn(u,x);long long c=cost;int vi=viol;setn(u,old);if(o>=0)setn(o,x);
      if(tabu[u][x]>it&&vi)continue;
      if(c<best){best=c;bu=u;bx=x;cnt=1;}else if(c==best&&S()%(++cnt)==0){bu=u;bx=x;}}}
    // flip one hole
    int bh=-1;for(int i=0;i<h;i++){hole(i,-1);e[i]=-e[i];hole(i,1);if(cost<best){best=cost;bh=i;}hole(i,-1);e[i]=-e[i];hole(i,1);}
    long long before=cost;
    if(bh>=0){hole(bh,-1);e[bh]=-e[bh];hole(bh,1);}
    else if(bu>=0){int old=f[bu],o=at[bx];if(o>=0){setn(o,old);tabu[o][bx]=it+5+S()%10;}setn(bu,bx);tabu[bu][old]=it+5+S()%10;at[bx]=bu;at[old]=o;}
    if(cost>=before){ // stuck: raise the weight of what is violated
     for(int x=0;x<N;x++){if(cn[x]>1){wn[x]++;cost+=cn[x]-1;}if(cl[x]>1){wl[x]++;cost+=cl[x]-1;}}
     for(int i=0;i<h;i++){int end=f[W[i]]+e[i]*k[i]*T[i];if(end<0||end>=N){hole(i,-1);wo++;hole(i,1);break;}}}
   }
   if(done){vector<int>nums=f,lens;for(int i=0;i<h;i++)for(int x=1;x<=T[i];x++){nums.push_back(f[W[i]]+e[i]*k[i]*x);lens.push_back(k[i]*x);}
     for(auto&q:E)lens.push_back(abs(f[q.first]-f[q.second]));sort(nums.begin(),nums.end());sort(lens.begin(),lens.end());
     assert(f[v]==0&&(int)nums.size()==N&&(int)lens.size()==N-1);for(int i=0;i<N;i++)assert(nums[i]==i);for(int i=1;i<N;i++)assert(lens[i-1]==i);}
   el=chrono::duration<double>(chrono::steady_clock::now()-t0).count();
  }
  if(done){solved++;sum+=el;mx=max(mx,el);}else{openc++;printf("  open #%d: v=%d w=",z,v);for(int w:W)printf("%d,",w);printf(" tree=");for(auto&q:E)printf("%d-%d,",q.first,q.second);puts("");}
  fflush(stdout);
  if(z%5==4||z==count-1){printf("p %d sizes %s: tried %d solved %d open %d (mean %.1f s, longest %.1f s)\n",p,av[2],z+1,solved,openc,sum/max(1,solved),mx);fflush(stdout);}
 }}
