// find.cpp MODE SEC < codes ([] = y, optional {} = a): labellings with v on 0 in which y comes off alone (and a too, if there is one).  Referee r_A, own code.
// MODE count: all of them, exact.   first: exact search, stops at the first.   rand: random restarts for SEC seconds per tree.
// Prints  code verdict(count | YES | NO | ?) labels in preorder.
// Idea: fix label g of y and its length D (p = g-D or g+D).  Rule T1: another edge is longer than D iff it passes over g.  Place non-leaf nodes top down under this rule, then deal the leaves by falling length.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef long long ll;
struct S{ int n,N,y,a,p; vector<int>par,inner; vector<vector<int>>kid; vector<int>hub,need,x; vector<char>us,ul; int g,D; ll cnt=0,nodes=0,lim=LLONG_MAX; bool first; mt19937_64 R; bool rnd=false; vector<int>best; vector<pair<int,int>> lf; double t1; bool out=false; vector<vector<int>> got;
 bool okk(int s,int q){int l=abs(s-q);if(us[s]||ul[l]||l==0)return false;return ((min(s,q)<g&&g<max(s,q))==(l>D))&&l!=D;}
 bool stop(){ if(out)return true; if(nodes>lim)return true; if(!rnd&&(nodes&0xfffff)==0&&omp_get_wtime()>t1){out=true;return true;} return first&&cnt>0;}
 bool comes(const vector<int>&X,int q){ int z=X[q]; vector<char>s(n+1,0); for(int u=1;u<n;u++)if(u!=q){int A=X[u],B=X[par[u]];A-=A>z;B-=B>z;int l=abs(A-B);if(!l||s[l])return false;s[l]=1;}return true;}
 void done(){ vector<int>X=x; vector<vector<int>>L(n); for(auto&e:lf)L[e.first].push_back(e.second); for(int u=0;u<n;u++){int i=0;for(int c:kid[u])if(kid[c].empty()&&c!=y)X[c]=L[u][i++];}
  if(a>=0){bool f=false;for(int c:kid[par[a]])if(kid[c].empty()&&c!=y&&comes(X,c)){swap(X[c],X[a]);f=true;break;}if(!f)return;}
  cnt++;best=X;}
 void deal(int d){ if(stop())return;nodes++; while(d>0&&ul[d])d--; if(!d){done();return;} int o[64][2],k=0; for(size_t i=0;i<hub.size();i++)if(need[i]){int q=x[hub[i]];if(q-d>0&&okk(q-d,q)){o[k][0]=i;o[k++][1]=q-d;}if(q+d<=N&&okk(q+d,q)){o[k][0]=i;o[k++][1]=q+d;}}
  if(rnd)for(int i=k-1;i>0;i--){int j=R()%(i+1);swap(o[i][0],o[j][0]);swap(o[i][1],o[j][1]);}
  for(int i=0;i<k;i++){int h=o[i][0],s=o[i][1];us[s]=1;ul[d]=1;need[h]--;lf.push_back({hub[h],s});deal(d-1);lf.pop_back();need[h]++;us[s]=0;ul[d]=0;if(stop())return;}}
 void place(size_t i){ if(stop())return;nodes++; if(i==inner.size()){ if(rnd){ll sv=nodes;ll l0=lim;nodes=0;lim=3000;deal(N);nodes=sv+1;lim=l0;}else deal(N);return;} int u=inner[i],q=x[par[u]]; int lo=1,hi=N;if(u==p)lo=hi=x[p];
  if(!rnd){for(int s=lo;s<=hi;s++)if((u==p?(us[s]=0,true):true)&&okk(s,q)){us[s]=1;ul[abs(s-q)]=1;x[u]=s;place(i+1);us[s]=0;ul[abs(s-q)]=0;if(u==p)us[s]=1;if(stop())return;}else if(u==p)us[s]=1;}
  else{ for(int t=0;t<(u==p?1:3);t++){int s; if(u==p)s=lo;else{int m=R()%8;int w=1+R()%max(1,min(N,2+(int)inner.size()));s=m<3?w:m<6?N+1-w:m==6?1+R()%N:max(1,min(N,g+(int)(R()%7)-3));} if(u==p)us[s]=0; if(okk(s,q)){us[s]=1;ul[abs(s-q)]=1;x[u]=s;place(i+1);us[s]=0;ul[abs(s-q)]=0;} if(u==p)us[s]=1; if(stop())return;}}}
 void one(int G,int d,int ps){ if(ps<0||ps>N||(p==0)!=(ps==0))return; g=G;D=d; us[g]=1;ul[D]=1;x[y]=g;if(p){x[p]=ps;us[ps]=1;} place(0); us[g]=0;ul[D]=0;if(p)us[ps]=0;}
 string run(const string&c,int mode,double sec,ll seed){ R.seed(seed); vector<int>st;string tg;kid.clear();par.clear();for(char q:c){if(strchr("([{",q)){int k=par.size();par.push_back(st.empty()?-1:st.back());kid.push_back({});if(k)kid[st.back()].push_back(k);st.push_back(k);tg+=q;}else st.pop_back();}
  n=par.size();N=n-1;y=tg.find('[');size_t z=tg.find('{');a=z==string::npos?-1:(int)z;p=par[y]; vector<char>on(n,0);for(int u=p;u>=0;u=par[u])on[u]=1; inner.clear();for(int u=1;u<n;u++)if(on[u])inner.push_back(u);for(int u=1;u<n;u++)if(!on[u]&&!kid[u].empty())inner.push_back(u);
  hub.clear();need.clear();for(int u=0;u<n;u++){int k=0;for(int q:kid[u])k+=kid[q].empty()&&q!=y;if(k&&true){hub.push_back(u);need.push_back(k);}}
  x.assign(n,0);us.assign(n+1,0);ul.assign(n+1,0);us[0]=1;cnt=nodes=0;first=mode!=0;rnd=mode==2;out=false;t1=omp_get_wtime()+sec; lf.clear();
  if(!rnd){for(int G=1;G<=N&&!stop();G++)for(int d=1;d<=N&&!stop();d++)for(int ps:{G-d,G+d})if(!stop())one(G,d,ps);}
  else while(!cnt&&omp_get_wtime()<t1){int ps,G; if(R()%4){int w=1+R()%max(2,min(N/2,8));ps=R()%2?w-1:N+1-w;}else ps=R()%(N+1); if(p==0)ps=0;if(p&&!ps)continue; int m=R()%4; G=m<2?max(1,min(N,N/2+(int)(R()%9)-4)):1+R()%N; if(G==ps)continue; nodes=0;lim=400; one(G,abs(G-ps),ps);}
  string r=c+" "+(mode==0?to_string(cnt)+(out?"?":""):cnt?"YES":rnd||out?"?":"NO"); if(cnt){r+=" ";for(int u=0;u<n;u++)r+=(u?",":"")+to_string(best[u]);} return r;}
};
int main(int c,char**v){string m=v[1];int mode=m=="count"?0:m=="first"?1:2;double sec=atof(v[2]);vector<string>L;string s;while(cin>>s)L.push_back(s);
 #pragma omp parallel for schedule(dynamic,1) num_threads(c>3?atoi(v[3]):4)
 for(size_t i=0;i<L.size();i++){S q;string r=q.run(L[i],mode,sec,i*7919+1);
  #pragma omp critical
  {puts(r.c_str());fflush(stdout);}}}
