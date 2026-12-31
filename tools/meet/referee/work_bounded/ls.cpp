// referee: swaps within a colour, never raising sum e(t)^2; usage ./ls mode n-or-k seed seconds
// mode 0 spider with k legs of 2; 1 complete binary tree on n; 2 random attachment, max degree D=3; 3 same D=10
#include <bits/stdc++.h>
using namespace std;
int main(int ac,char**av){
 int mode=atoi(av[1]),N=atoi(av[2]); mt19937_64 r(atoi(av[3])); double secs=atof(av[4]);
 int n=mode==0?2*N+1:N; vector<vector<int>>g(n); auto add=[&](int a,int b){g[a].push_back(b);g[b].push_back(a);};
 if(mode==0)for(int i=0;i<N;i++){add(0,1+2*i);add(1+2*i,2+2*i);}
 else if(mode==1)for(int i=1;i<n;i++)add(i,(i-1)/2);
 else{int D=mode==2?3:10;vector<int>open={0};for(int i=1;i<n;i++){int j=r()%open.size(),p=open[j];add(p,i);if((int)g[p].size()>=D){open[j]=open.back();open.pop_back();}open.push_back(i);}}
 // depth-first low/high start
 vector<int>col(n,-1),ord,st={0};col[0]=0;while(st.size()){int v=st.back();st.pop_back();ord.push_back(v);for(int u:g[v])if(col[u]<0){col[u]=col[v]^1;st.push_back(u);}}
 vector<int>num(n),at(n);int lo=0,hi=n-1;for(int v:ord){num[v]=col[v]?hi--:lo++;at[num[v]]=v;}
 int nlow=lo; vector<int>e(n,0);{vector<int>h(n+1,0);for(int v=0;v<n;v++)for(int u:g[v])if(u>v)h[abs(num[u]-num[v])]++;long long c=0;for(int t=n-1;t>=0;t--){e[t]=c-(n-1-t);c+=h[t];}}
 auto mx=[&]{int m=0;for(int x:e)m=max(m,abs(x));return m;};
 int start=mx(); auto t0=chrono::steady_clock::now(); long long it=0; vector<pair<int,int>>ch; vector<int>d(n,0);
 int best=start;
 while(true){ if((++it&65535)==0){int m=mx();best=m;if(chrono::duration<double>(chrono::steady_clock::now()-t0).count()>secs||m==0)break;}
  int u=r()%n; int W=(r()%2)?20:((r()%2)?500:n); int x=num[u]+(int)(r()%(2*W+1))-W; if(x<0||x>=n)continue; int v=at[x]; if(v==u||col[u]!=col[v])continue;
  // length changes
  ch.clear(); auto f=[&](int a,int b,int nb){for(int w:g[a]){ if(w==b)continue; ch.push_back({abs(num[a]-num[w]),abs(nb-num[w])});}}; f(u,v,num[v]); f(v,u,num[u]);
  long long cost=0;for(auto&p:ch)cost+=abs(p.first-p.second); if(cost>3000 && mode!=0)continue;
  // e(t) counts edges longer than t: l->l2 adds +1 on [l,l2) or -1 on [l2,l)
  vector<int>touched; for(auto&p:ch){int a=min(p.first,p.second),b=max(p.first,p.second),s=p.second>p.first?1:-1;for(int t=a;t<b;t++){if(!d[t])touched.push_back(t);d[t]+=s;}}
  long long delta=0; sort(touched.begin(),touched.end()); touched.erase(unique(touched.begin(),touched.end()),touched.end()); for(int t:touched)delta+=2LL*e[t]*d[t]+(long long)d[t]*d[t];
  if(delta<=0){for(int t:touched)e[t]+=d[t]; swap(num[u],num[v]);at[num[u]]=u;at[num[v]]=v;}
  for(int t:touched)d[t]=0;
 }
 // independent recount
 vector<int>h(n+1,0),seen(n,0);for(int v=0;v<n;v++){seen[num[v]]++;for(int u:g[v])if(u>v)h[abs(num[u]-num[v])]++;}
 for(int v=0;v<n;v++)assert(seen[v]==1);
 bool a=1,b=1;for(int v=0;v<n;v++){if((num[v]<nlow)!=(col[v]==0))a=0;}assert(a&&b);
 long long c=0;int m=0,nz=0;for(int t=n-1;t>=0;t--){int x=c-(n-1-t);m=max(m,abs(x));nz+=x!=0;c+=h[t];}
 printf("mode %d N %d: start %d end %d nonzero %.1f%%\n",mode,N,start,m,100.0*nz/n);
}
