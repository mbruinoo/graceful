// How small can the error e(t) = #(edges longer than t) - (n-1-t) be made?  Low/high numbering (every edge joins
// the two colours), start: depth-first, largest branch last; then swap the numbers of two nodes of one colour
// whenever sum e(t)^2 does not go up.  usage: ./flat n shape seconds seed   (shape: binary random3 random4 comb spider2 legs3)
#include <bits/stdc++.h>
using namespace std;
int main(int argc,char**argv){
  int n=atoi(argv[1]);string sh=argv[2];double T=atof(argv[3]);mt19937_64 g(atoi(argv[4]));
  auto R=[&](int m){return (int)(g()%m);};
  vector<int>par(n,-1);
  if(sh=="binary")for(int i=1;i<n;i++)par[i]=(i-1)/2;
  else if(sh=="spider2")for(int i=1;i<n;i++)par[i]=(i%2==1)?0:i-1;
  else if(sh=="mixspider"){int i=1;while(i<n){int L=1+R(6);int p=0;while(L--&&i<n){par[i]=p;p=i;i++;}}}
  else if(sh=="bignode"){int d=n/10;for(int i=1;i<n;i++)par[i]=i<=d?0:1+R(i-1);}
  else if(sh=="hubspider"){int arms=10,legs=(n-1-2*arms)/(4*arms),i=1;vector<int>h;for(int a=0;a<arms;a++){par[i]=0;h.push_back(i);i++;par[i]=i-1;h.push_back(i);i++;}
      for(int u:h)for(int l=0;l<legs;l++){par[i]=u;par[i+1]=i;i+=2;}while(i<n)par[i++]=0;}
  else if(sh=="subbin"){int m=n/3;for(int i=1;i<m;i++)par[i]=(i-1)/2;for(int i=m;i<n;i++)par[i]=i-m;}
  else if(sh=="hairy8"){int i=1,c=0;while(i<n){int hub=c;for(int l=0;l<6&&i+1<n;l++){par[i]=hub;par[i+1]=i;i+=2;}if(i<n){par[i]=hub;c=i;i++;}}}
  else {int D=stoi(sh.substr(sh.find_first_of("0123456789")));vector<int>deg(n),op={0};for(int i=1;i<n;i++){int k=R(op.size()),p=op[k];par[i]=p;deg[p]++;deg[i]=1;
      if(deg[p]>=D){op[k]=op.back();op.pop_back();}op.push_back(i);}}
  vector<vector<int>>kid(n),nb(n);for(int i=1;i<n;i++){kid[par[i]].push_back(i);nb[i].push_back(par[i]);nb[par[i]].push_back(i);}
  vector<int>sz(n,1),col(n);for(int u=n-1;u>0;u--)sz[par[u]]+=sz[u];for(int u=1;u<n;u++)col[u]=col[par[u]]^1;
  vector<int>st={0},x(n),at(n);int c0=0,c1=0;
  while(st.size()){int u=st.back();st.pop_back();x[u]=col[u]?n-1-c1++:c0++;
    auto k=kid[u];sort(k.begin(),k.end(),[&](int a,int b){return sz[a]>sz[b];});for(int v:k)st.push_back(v);}
  for(int u=0;u<n;u++)at[x[u]]=u;
  vector<int>cnt(n+1,0);for(int i=1;i<n;i++)cnt[abs(x[i]-x[par[i]])]++;
  vector<long long>e(n,0);long long acc=0;for(int t=n-2;t>=0;t--){acc+=cnt[t+1];e[t]=acc-(n-1-t);}
  auto mx=[&]{long long m=0;for(int t=0;t<n-1;t++)m=max(m,llabs(e[t]));return m;};
  long long start=mx();
  auto t0=chrono::steady_clock::now();long long it=0,acc_=0;double cost=0;for(auto v:e)cost+=v*v;
  int low=c0;vector<pair<int,int>>ev;double nextrep=T/4;
  while(cost>0){
    if((++it&8191)==0){double s=chrono::duration<double>(chrono::steady_clock::now()-t0).count();if(s>T)break;}
    int u=R(n);int D=1<<R(14);int y=x[u]+(1+R(D))*((g()&1)?1:-1);
    if(y<0||y>=n)continue;int w=at[y];static bool any=getenv("ANY");if(!any&&col[w]!=col[u])continue;if(w==u)continue;
    // length changes: each old length a -> b changes e(t) by +1 on [a,b) or -1 on [b,a)
    ev.clear();long long span=0;
    auto add=[&](int a,int b){if(a<b){ev.push_back({a,1});ev.push_back({b,-1});}else if(b<a){ev.push_back({b,-1});ev.push_back({a,1});}};
    for(int v:nb[u])if(v!=w)add(abs(x[u]-x[v]),abs(y-x[v]));
    for(int v:nb[w])if(v!=u)add(abs(x[w]-x[v]),abs(x[u]-x[v]));
    sort(ev.begin(),ev.end());
    double d=0;int cur=0;
    for(size_t k=0;k+1<ev.size();k++){cur+=ev[k].second;if(cur){for(int t=ev[k].first;t<ev[k+1].first;t++)d+=2.0*cur*e[t]+1.0*cur*cur;}}
    if(d<=0){cur=0;for(size_t k=0;k+1<ev.size();k++){cur+=ev[k].second;if(cur)for(int t=ev[k].first;t<ev[k+1].first;t++)e[t]+=cur;}
      cost+=d;swap(x[u],x[w]);at[x[u]]=u;at[x[w]]=w;acc_++;}
  }
  // recount
  fill(cnt.begin(),cnt.end(),0);for(int i=1;i<n;i++)cnt[abs(x[i]-x[par[i]])]++;
  acc=0;long long m=0,nz=0,sum=0;for(int t=n-2;t>=0;t--){acc+=cnt[t+1];long long v=acc-(n-1-t);assert(v==e[t]);m=max(m,llabs(v));nz+=v!=0;sum+=llabs(v);}
  if(getenv("HUBS")){printf("hub positions as share of n:");for(int u=0;u<n;u++)if(nb[u].size()>8)printf(" %.2f",(double)x[u]/(n-1));printf("\n");for(int u=1;u<n;u++)if(nb[u].size()>8){vector<int>a,b;for(int v:nb[u])if(v!=par[u]&&nb[v].size()==2){a.push_back(x[v]);for(int w:nb[v])if(w!=u)b.push_back(x[w]);}if(a.empty())continue;sort(a.begin(),a.end());sort(b.begin(),b.end());auto Q=[&](vector<int>&c){printf("%3d %3d %3d %3d %3d",c[0],c[c.size()/4],c[c.size()/2],c[c.size()*3/4],c.back());};printf("hub x=%3d  middle nodes: ",x[u]);Q(a);printf("  ends: ");Q(b);printf("\n");}}
  vector<int>seen(n);for(int v:x)seen[v]++;for(int v:seen)assert(v==1);
  printf("%-8s n=%d seed=%s: max|e| depth-first %lld -> %lld, lengths t with e!=0: %lld, mean|e| %.3f (%.0f s)\n",
    sh.c_str(),n,argv[4],start,m,nz,(double)sum/(n-1),chrono::duration<double>(chrono::steady_clock::now()-t0).count());
}
