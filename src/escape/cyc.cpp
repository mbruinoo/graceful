// Tower X -> ring + X for core lines (see core.cpp), found from both ends: forward by leaf inserts and J-steps, backward by leaf removals and
// J-steps, meeting at size MID. usage: cyc t c J MID seed [CAP] [ty]      Prints the tower.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;typedef string V;int t,J; // V: slots in walk order, as bytes
V ring(const V&x,int ty){int m=x.size()+2*t+1+ty,M=m-1;V w;if(ty==0){for(int i=0;i<=t;i++){w.push_back(t-i);if(i<t)w.push_back(M-t+1+i);}for(int z:x)w.push_back(M-t-z);}else{for(int i=0;i<=t;i++)w.push_back(t-i),w.push_back(M-t+i);for(int z:x)w.push_back(t+1+z);}return w;}
bool gapok(const V&w,int m,int g,int&d){int k=0,mn=m;for(int i=1;i<m;i++){int a=min(w[i],w[i-1]),b=max(w[i],w[i-1]);if(a<g&&g<=b)k++,mn=min(mn,b-a);}d=m-k;return !(k&&mn!=m-k);}
template<class F>void ins(const V&w,F f){int m=w.size(),d;for(int g=t+1;g<=m;g++){if(!gapok(w,m,g,d))continue;int p=w[m-1];p+=p>=g;if(abs(p-g)!=d)continue;V y=w;for(auto&z:y)z+=z>=g;y.push_back(g);f(y);}}
template<class F>void rem(const V&w,F f){int m=w.size();int g=w[m-1];if(g<=t)return;V x=w;x.pop_back();for(auto&z:x)z-=z>g;bool ok=false;unsigned long long u=0;for(int i=1;i<m-1;i++){int l=abs(x[i]-x[i-1]);if(u>>l&1)return;u|=1ull<<l;}ins(x,[&](const V&y){ok|=y==w;});if(ok)f(x);}
template<class F>void moves(const V&w,F f){int m=w.size();int lo[64],c[64],l2[64],R[8],g[64][2],dg[64];lo[0]=0;for(int i=1;i<m;i++)lo[abs(w[i]-w[i-1])]=min(w[i],w[i-1]);
  auto cap=[&](int s){return s==t?1:2;};int fr[24],nf=0;
  auto test=[&]{memset(dg,0,sizeof(int)*m);for(int l=1;l<m;l++){int a=l2[l],b=a+l;g[a][dg[a]++]=b;g[b][dg[b]++]=a;}V y;y.push_back(t);int pr=-1,u=t;while((int)y.size()<=m){int nx=-1;for(int k=0;k<dg[u];k++)if(g[u][k]!=pr)nx=g[u][k];if(nx<0)break;pr=u;u=nx;y.push_back(u);}if((int)y.size()==m)f(y);};
  for(int s=0;s<m;s++)c[s]=cap(s);for(int l=1;l<m;l++)c[lo[l]]--,c[lo[l]+l]--,l2[l]=lo[l];for(int s=0;s<m;s++)if(c[s]>0)fr[nf++]=s;
  function<void(int,int)>pl=[&](int i,int j){if(i==j){test();return;}int l=R[i];for(int k=0;k<nf;k++){int s=fr[k];if(s==lo[l]||s+l>=m||c[s]<=0||c[s+l]<=0)continue;bool dup=false;for(int q=0;q<k;q++)dup|=fr[q]==s;if(dup)continue;c[s]--;c[s+l]--;l2[l]=s;pl(i+1,j);c[s]++;c[s+l]++;}l2[l]=lo[l];};
  function<void(int,int,int)>pk=[&](int i,int f0,int j){if(i==j){pl(0,j);return;}for(int l=f0;l<m;l++){R[i]=l;c[lo[l]]++;c[lo[l]+l]++;fr[nf++]=lo[l];fr[nf++]=lo[l]+l;pk(i+1,l+1,j);nf-=2;c[lo[l]]--;c[lo[l]+l]--;}};
  for(int j=1;j<=J;j++)pk(0,1,j);}
struct Side{vector<V>w;vector<int>par;vector<char>op;unordered_map<V,int>id;int add(const V&y,int p,char o){auto r=id.emplace(y,w.size());if(!r.second)return -1;w.push_back(y);par.push_back(p);op.push_back(o);return w.size()-1;}};
int main(int c,char**v){t=atoi(v[1]);int c0=atoi(v[2]);J=atoi(v[3]);int mid=atoi(v[4]);mt19937 rg(atoi(v[5]));size_t CAP=c>6?atol(v[6]):200000;int ty=c>7?atoi(v[7]):0;
 // random X of size c0
 for(int tr=0;tr<60;tr++){V X;{vector<char>us(c0,0),ul(c0,0);X.push_back(t);us[t]=1;long nd=0;function<bool()>r=[&]{if((int)X.size()==c0)return true;if(++nd>2000000)return false;int q=X.back();vector<int>o;for(int y=0;y<c0;y++)if(!us[y]&&!ul[abs(y-q)])o.push_back(y);shuffle(o.begin(),o.end(),rg);for(int y:o){int l=abs(y-q);us[y]=ul[l]=1;X.push_back(y);if(r())return true;X.pop_back();us[y]=ul[l]=0;}return false;};if(!r())continue;}
  V G=ring(X,ty);int ms=G.size();Side S[2];vector<int>cur[2];bool dead=false;
  size_t SM=400;
  for(int sd=0;sd<2&&!dead;sd++){cur[sd]={S[sd].add(sd?G:X,-1,'s')};for(int m=sd?ms:c0;m!=mid;m+=sd?-1:1){ // spread, then change size
      vector<int>&A=cur[sd];vector<int>nx;for(size_t h=0;h<A.size()&&h<SM;h++){V w=S[sd].w[A[h]];auto g=[&](const V&y){int k=S[sd].add(y,A[h],'i');if(k>=0)nx.push_back(k);};if(sd)rem(w,g);else ins(w,g);if(nx.size()>=60)break;moves(w,[&](const V&y){if(A.size()<SM*3){int k=S[sd].add(y,A[h],'3');if(k>=0)A.push_back(k);}});}
      if(nx.empty()){dead=true;break;}shuffle(nx.begin(),nx.end(),rg);A=nx;}}
  if(dead)continue;
  // meet
  int a=-1,b=-1;size_t h[2]={0,0};for(int q:cur[1])if(S[0].id.count(S[1].w[q])){a=S[0].id[S[1].w[q]];b=q;}
  while(a<0&&cur[0].size()+cur[1].size()<CAP){int sd=(cur[0].size()-h[0]<=cur[1].size()-h[1])?0:1;if(h[sd]>=cur[sd].size())break;size_t e=min(cur[sd].size(),h[sd]+256);vector<vector<V>>o(e-h[sd]);
    #pragma omp parallel for schedule(dynamic,4)
    for(size_t k=h[sd];k<e;k++)moves(S[sd].w[cur[sd][k]],[&](const V&y){o[k-h[sd]].push_back(y);});
    for(size_t k=h[sd];k<e&&a<0;k++)for(auto&y:o[k-h[sd]]){int z=S[sd].add(y,cur[sd][k],'3');if(z>=0){cur[sd].push_back(z);auto it=S[1-sd].id.find(y);if(it!=S[1-sd].id.end()){a=sd?it->second:z;b=sd?z:it->second;break;}}}h[sd]=e;}
  fprintf(stderr,"t=%d c=%d try %d: seen %zu + %zu %s\n",t,c0,tr,cur[0].size(),cur[1].size(),a<0?"no":"MEET");
  if(a<0)continue;
  vector<pair<char,V>>T;for(int x=a;x>=0;x=S[0].par[x])T.push_back({S[0].op[x],S[0].w[x]});reverse(T.begin(),T.end());for(int x=b;S[1].par[x]>=0;x=S[1].par[x])T.push_back({S[1].op[x],S[1].w[S[1].par[x]]});
  int n3=0;for(auto&p:T)n3+=p.first=='3';printf("CYCLE t %d core %d ring %d J %d : %d steps, %d leaves\n",t,c0,2*t+1+ty,J,n3,2*t+1+ty);for(auto&p:T){printf("%c",p.first);for(int z:p.second)printf(" %d",z);puts("");}return 0;}
 puts("none");}
