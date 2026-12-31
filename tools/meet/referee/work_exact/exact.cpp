// Referee's implementation of src/blurred/EXACT.md, written from the text only.
// Usage: exact shape Delta n lambda seed [mode]
// mode: run | norepair | shortb (b cut to R/2, control) | mixed (unit move partner from the other colour region, control)
// C = 480*Delta^3*lambda (= 8W). lambda is scaled down from 1000 Delta^3 w; everything else as in the text.
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
int main(int argc,char**argv){
  string shape=argv[1]; int D=atoi(argv[2]); int n=atoi(argv[3]); ll lam=atoll(argv[4]); unsigned seed=atoi(argv[5]); string mode=argc>6?argv[6]:"run";
  mt19937 rng(seed);
  vector<int> par(n,-1),deg0(n,0); vector<char> spine(n,0);
  auto link=[&](int c,int p){par[c]=p;deg0[c]++;deg0[p]++;};
  auto rnd=[&](int m){return (int)(rng()%m);};
  if(shape=="path"){for(int i=1;i<n;i++)link(i,i-1);}
  else if(shape=="midpath"){for(int i=1;i<n;i++)link(i, i==n/2?0:i-1);}
  else if(shape=="binary"){for(int i=1;i<n;i++)link(i,(i-1)/(D-1));}
  else if(shape=="random"){vector<int> open={0};for(int i=1;i<n;i++){int j=rnd(open.size());int p=open[j];link(i,p);if(deg0[p]>=D){open[j]=open.back();open.pop_back();}open.push_back(i);}}
  else if(shape=="deep"){ // random, parent among the last 20 open nodes
    vector<int> open={0};for(int i=1;i<n;i++){int m=min<int>(20,open.size());int j=open.size()-1-rnd(m);int p=open[j];link(i,p);if(deg0[p]>=D){open.erase(open.begin()+j);}open.push_back(i);}}
  else if(shape=="spider"){vector<int> last(D,0);for(int i=1;i<n;i++){int l=(i<=D)?i-1:(rnd(D));link(i,last[l]);last[l]=i;}}
  else if(shape=="lobster"){ // spine, each spine node gets twigs of depth <=2
    int i=1,s=0;spine[0]=1;while(i<n){ int cnt=rnd(D-1); for(int c=0;c<cnt&&i<n&&deg0[s]<D-1;c++){int a=i++;link(a,s);int g=rnd(D);for(int h=0;h<g&&i<n&&deg0[a]<D;h++){link(i,a);i++;}} if(i<n){link(i,s);s=i;spine[i]=1;i++;}}}
  else if(shape=="comb"){int s=0,i=1;int L=max(1,D>2?7:1);while(i<n){int t=s;for(int k=0;k<rnd(2*L+1)&&i<n;k++){link(i,t);t=i++;} if(i<n){link(i,s);s=i++;}}}
  else if(shape=="subdiv"||shape=="subdivL"){ll M=shape=="subdiv"?3*lam:80*lam; // binary tree whose edges are paths of random length up to L = 3*lambda (few leaves)
    deque<int> q={0};int i=1;while(i<n){int u=q.front();q.pop_front();int kids=(u==0)?D:D-1;for(int c=0;c<kids&&i<n;c++){int L=1+rnd(M+1);int t=u;for(int k=0;k<L&&i<n;k++){link(i,t);t=i++;}q.push_back(t);}}}
  else if(shape=="mix"){ // stretches of bushy random tree and long paths along a trunk
    int s=0,i=1;while(i<n){int L=rnd(40*lam)+1;if(rng()&1){for(int k=0;k<L&&i<n;k++){link(i,s);s=i++;}}else{for(int k=0;k<L&&i+1<n;k++){link(i,s);s=i++; if(deg0[s]<D){link(i,s);i++;}}}}}
  else return 2;
  // preorder, spine child last else largest subtree last
  int Delta=*max_element(deg0.begin(),deg0.end());
  vector<int> head(n,-1),nxt(n,-1);for(int i=n-1;i>0;i--){nxt[i]=head[par[i]];head[par[i]]=i;}
  vector<int> bfs={0};bfs.reserve(n);for(int h=0;h<(int)bfs.size();h++){for(int c=head[bfs[h]];c>=0;c=nxt[c])bfs.push_back(c);}
  if((int)bfs.size()!=n){puts("not a tree");return 2;}
  vector<int> sz(n,1);for(int h=n-1;h>0;h--)sz[par[bfs[h]]]+=sz[bfs[h]];
  vector<int> ord;ord.reserve(n);vector<int> st={0},ch;
  while(st.size()){int u=st.back();st.pop_back();ord.push_back(u);ch.clear();for(int c=head[u];c>=0;c=nxt[c])ch.push_back(c);
    sort(ch.begin(),ch.end(),[&](int a,int b){return make_pair(spine[a],sz[a])>make_pair(spine[b],sz[b]);});for(int c:ch)st.push_back(c);}
  vector<int> pos(n);for(int i=0;i<n;i++)pos[ord[i]]=i;
  vector<int> p(n,-1);for(int u=1;u<n;u++)p[pos[u]]=pos[par[u]];
  vector<int> off(n+1,0),adj(2*(n-1));{for(int i=1;i<n;i++){off[i]++;off[p[i]]++;}for(int i=1;i<=n;i++)off[i]+=off[i-1];for(int i=1;i<n;i++){adj[--off[i]]=p[i];adj[--off[p[i]]]=i;}}
  auto dg=[&](int i){return off[i+1]-off[i];};
  vector<char> col(n,0);for(int i=1;i<n;i++)col[i]=col[p[i]]^1;
  vector<int> Pf(n+1,0);for(int i=0;i<n;i++)Pf[i+1]=Pf[i]+(col[i]==0);
  auto P=[&](int i){return Pf[i];};auto Q=[&](int i){return i-Pf[i];};
  vector<int> lab(n);for(int i=0;i<n;i++)lab[i]=col[i]?n-1-Q(i):P(i);
  vector<int> at(n,-1);for(int i=0;i<n;i++){if(at[lab[i]]>=0){puts("FAIL not one-to-one at start");return 1;}at[lab[i]]=i;}
  vector<int> cut(n+1,0);{vector<int>d(n+2,0);for(int i=1;i<n;i++){d[p[i]+1]++;d[i+1]--;}int s=0;for(int K=0;K<=n;K++){s+=d[K];cut[K]=s;}}
  int maxcut=*max_element(cut.begin(),cut.end());
  ll w=max(maxcut,Delta); ll Dl=max(Delta,2);
  ll R=25*Dl*Dl*lam, b=2*Dl*(R+lam)+lam, C=480*Dl*Dl*Dl*lam;
  if(mode=="shortb") b=R/2;
  // Theorem A check, all t
  vector<int> hist(n,0);for(int i=1;i<n;i++)hist[abs(lab[i]-lab[p[i]])]++;
  auto Nall=[&](vector<int>&h){vector<ll>N(n,0);ll s=0;for(int t=n-1;t>=0;t--){N[t]=s;s+=h[t];}return N;};
  {auto N=Nall(hist);ll lo=0,hi=0,bad=0;for(ll t=0;t<n-1;t++){ll e=N[t]-(n-1-t);ll K=n-1-t;lo=min(lo,e);hi=max(hi,e);if(e<-1||e>cut[K]-1+0)bad++;}
   printf("%s D=%d n=%d lam=%lld seed=%u %s: maxdeg=%d maxcut=%d bound=%.0f w=%lld C=%lld e_all=[%lld,%lld] thmA_bad=%lld",shape.c_str(),D,n,lam,seed,mode.c_str(),Delta,maxcut,(Delta-1)*log2((double)n)+Delta,w,C,lo,hi,bad);}
  vector<int> bounds;for(ll t=C;t<=n-1-C/2.0;t+=C)bounds.push_back(t);
  auto newlab=lab;
  ll moves=0,wrong=0,fail=0,c1a=0,c1b=0,c2=0,units=0,nonzero=0; string why;
  vector<char> used(n,0);
  auto local=[&](ll i){for(int k=off[i];k<off[i+1];k++)if(llabs((ll)adj[k]-i)>lam)return false;return true;};
  {auto N=Nall(hist);
  for(int t:bounds){ ll K=n-1-t; ll e=N[t]-(n-1-t); if(!e)continue; nonzero++; if(mode=="norepair")continue;
    vector<int> A[2],B[2],Pp[2],Pm[2];
    auto coll=[&](ll lo,ll hi,vector<int>*out){for(ll i=max(0LL,lo);i<=min<ll>(n-1,hi);i++)if(local(i))out[col[i]].push_back(i);};
    coll(K-R,K-2*lam,A);coll(K+2*lam,K+R,B);coll(K+b,K+b+lam,Pp);coll(K-b-lam,K-b,Pm);
    size_t ip[2]={0,0},im[2]={0,0};
    auto take=[&](vector<int>&v,int degwant)->int{for(int i:v)if(!used[i]&&(degwant==0||dg(i)==degwant)){used[i]=1;return i;}return -1;};
    ll cur=e;
    auto apply=[&](vector<int> cyc,ll pred){ // cyc[0] takes label of cyc[1], cyc[1] of cyc[2], ..., last of cyc[0]
      set<pair<int,int>> ed;for(int v:cyc)for(int k=off[v];k<off[v+1];k++)ed.insert({min(v,adj[k]),max(v,adj[k])});
      auto cnt=[&]{ll c=0;for(auto&x:ed)c+=abs(newlab[x.first]-newlab[x.second])>t;return c;};
      ll before=cnt();vector<int> old;for(int v:cyc)old.push_back(newlab[v]);for(size_t j=0;j<cyc.size();j++)newlab[cyc[j]]=old[(j+1)%cyc.size()];
      ll d=cnt()-before;moves++;if(d!=pred)wrong++;cur+=d;};
    bool ok=true;
    auto drop=[&](int v,int c){int u=take(Pp[c],0);if(u<0){ok=false;why="no P+";return;}apply({v,u},-dg(v));};
    auto lift=[&](int u,int c){int v=take(Pm[c],0);if(v<0){ok=false;why="no P-";return;}apply({u,v},dg(u));};
    vector<int> LA[2],LB[2];for(int c=0;c<2;c++){for(int i:A[c])if(dg(i)==1)LA[c].push_back(i);for(int i:B[c])if(dg(i)==1)LB[c].push_back(i);}
    int ca=LA[0].size()>=2*w?0:LA[1].size()>=2*w?1:-1, cb=LB[0].size()>=2*w?0:LB[1].size()>=2*w?1:-1;
    if(ca>=0){c1a++;int c=ca;
      if(e>0){for(ll j=0;j<e&&ok;j++){int v=take(LA[c],1);if(v<0){ok=false;why="leaf A";break;}drop(v,c);}}
      else{int u=take(B[c],0);if(u<0){ok=false;why="no B";}else{lift(u,c);for(int j=0;j<dg(u)-1&&ok;j++){int v=take(LA[c],1);if(v<0){ok=false;why="leaf A";break;}drop(v,c);}}}
    } else if(cb>=0){c1b++;int c=cb;
      if(e<0){int u=take(LB[c],1);if(u<0){ok=false;why="leaf B";}else lift(u,c);}
      else{ll Ds=0;while(Ds<e&&ok){int v=take(A[c],0);if(v<0){ok=false;why="no A";break;}Ds+=dg(v);drop(v,c);}for(ll j=0;j<Ds-e&&ok;j++){int u=take(LB[c],1);if(u<0){ok=false;why="leaf B";break;}lift(u,c);}}
    } else {c2++;
      if(e<0||(e&1)){ // unit move
        bool done=false;
        for(ll i=max(0LL,K-10*Dl*lam);i<=K-6*Dl*lam&&!done;i++){ if(col[i]!=1||dg(i)!=2||!local(i)||used[i])continue;
          ll x1=min(lab[adj[off[i]]],lab[adj[off[i]+1]]); ll y=x1+t+1; if(y>=n)continue; int wp=at[y];
          if(col[wp]!=1||dg(wp)!=2||!local(wp)||used[wp])continue;
          if(!(wp>=K+2*lam&&wp<=K+R)){wrong++;why="w' outside B";continue;}
          int r=take(Pm[1],0);if(r<0)break;used[i]=used[wp]=1; apply({(int)i,wp,r},dg(wp)-1);done=true;units++;}
        if(!done){ok=false;why="no unit move";}
      }
      int c=(e<0||(e&1))?1:(A[1].size()?1:0);
      while(cur>0&&ok){int v=take(A[c],2);if(v<0){ok=false;why="no deg2 in A";break;}drop(v,c);}
    }
    if(!ok||cur!=0){fail++;if(why.empty())why="residual "+to_string(cur)+" from e="+to_string(e);}
  }}
  // verification from the definition
  vector<char> seen(n,0);ll dup=0;for(int i=0;i<n;i++){int x=newlab[i];if(x<0||x>=n||seen[x])dup++;else seen[x]=1;}
  vector<int> h2(n,0);for(int i=1;i<n;i++){int d=abs(newlab[i]-newlab[p[i]]);if(d==0)dup++;h2[d]++;}
  ll badblocks=0,nb=bounds.size()+1;ll lo=0;for(size_t j=0;j<=bounds.size();j++){ll hi=j<bounds.size()?bounds[j]:n-1;ll c=0;for(ll d=lo+1;d<=hi;d++)c+=h2[d];if(c!=hi-lo)badblocks++;lo=hi;}
  printf(" | bounds=%zu nonzero=%lld cases(1a,1b,2)=%lld,%lld,%lld units=%lld moves=%lld wrong=%lld fail=%lld(%s) notinj=%lld badblocks=%lld/%lld\n",bounds.size(),nonzero,c1a,c1b,c2,units,moves,wrong,fail,why.c_str(),dup,badblocks,nb);
}
