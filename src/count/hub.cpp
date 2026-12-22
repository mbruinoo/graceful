// exact count for trees with few inner nodes and any number of leaves. stdin: marked codes of T' ([..] = p). Counts lines of T = T' + leaf y on p, v on 0, y coming off alone
// (each unlabelled-leaf line once; equal branches are counted once per order). CAP=c stops at c. Pruned by the bracket rule T1 for y.
#include <bits/stdc++.h>
using namespace std; typedef long long ll;
int N;vector<vector<int>>ch;int P;vector<int>core,par;vector<int>lv;vector<int>slot;vector<char>us,ul;int yS,yD;ll cnt,cap,nodes,lim;vector<int>hubs;bool ANY;
inline bool okb(int a,int b){if(ANY)return true;int l=abs(a-b);bool o=min(a,b)<yS&&yS<max(a,b);return l>yD?o:!o;}
bool stop(){return cnt>=cap||nodes>lim;}
void leaves(int d){if(stop())return;nodes++;while(d>0&&ul[d])d--;if(!d){cnt++;if(getenv("SHOW")){printf("  y %d len %d | inner:",yS,yD);for(int u:core)printf(" %d-%d",slot[par[u]],slot[u]);puts("");}return;}for(int h:hubs)if(lv[h])for(int s:{slot[h]-d,slot[h]+d})if(s>0&&s<=N&&!us[s]&&okb(slot[h],s)){us[s]=1;lv[h]--;leaves(d-1);us[s]=0;lv[h]++;if(stop())return;}}
void cor(size_t i){if(stop())return;nodes++;if(i==core.size()){leaves(N);return;}int u=core[i],q=slot[par[u]];for(int s=1;s<=N;s++)if(!us[s]&&!ul[abs(s-q)]&&okb(q,s)){us[s]=1;ul[abs(s-q)]=1;slot[u]=s;cor(i+1);us[s]=0;ul[abs(s-q)]=0;if(stop())return;}}
int main(){cap=getenv("CAP")?atoll(getenv("CAP")):(ll)4e18;lim=getenv("LIM")?atoll(getenv("LIM")):(ll)4e18;ANY=getenv("ALL");string s;while(cin>>s){ch.assign(1,{});par.assign(1,-1);vector<int>st;P=0;bool f=true;for(char c:s){if(c=='('||c=='['){int u;if(f){u=0;f=false;}else{u=ch.size();ch.push_back({});par.push_back(st.back());ch[st.back()].push_back(u);}if(c=='[')P=u;st.push_back(u);}else st.pop_back();}
  int y=-1;if(!ANY){y=ch.size();ch.push_back({});par.push_back(P);ch[P].push_back(y);}int n=ch.size();N=n-1;lv.assign(n,0);slot.assign(n,0);us.assign(n,0);ul.assign(n,0);us[0]=1;core.clear();
  // y first: choose path v..p,y first by order: BFS but p's ancestors first
  vector<char>on(n,0);for(int q=(y>=0?par[y]:0);q>=0;q=par[q])on[q]=1;for(int u=1;u<n;u++)if(u!=y){if(ch[u].empty()&&!on[u])lv[par[u]]++;else if(on[u])core.push_back(u);}for(int u=1;u<n;u++)if(u!=y&&!on[u]&&!ch[u].empty())core.push_back(u);
  hubs.clear();for(int u=0;u<n;u++)if(lv[u])hubs.push_back(u);cnt=nodes=0;
  if(ANY)cor(0);else for(int g=1;g<=N&&!stop();g++)for(int d=1;d<=N&&!stop();d++)for(int ps:{g-d,g+d}){if(ps<0||ps>N||(ps==0)!=(P==0))continue;yS=g;yD=d;us[g]=1;ul[d]=1;
     // place path with p fixed at ps
     vector<int>c0=core;function<void(size_t)>pc=[&](size_t i){if(stop())return;if(i==core.size()){leaves(N);return;}int u=core[i],q=slot[par[u]];int a=1,b=N;if(u==P)a=b=ps;for(int s=a;s<=b;s++)if(!us[s]&&!ul[abs(s-q)]&&okb(q,s)){us[s]=1;ul[abs(s-q)]=1;slot[u]=s;pc(i+1);us[s]=0;ul[abs(s-q)]=0;}};
     if(P==0||(!us[ps]))pc(0);us[g]=0;ul[d]=0;}
  printf("%d %lld%s %s\n",n,cnt,nodes>lim?"?":cnt>=cap?"+":"",s.c_str());fflush(stdout);}}
