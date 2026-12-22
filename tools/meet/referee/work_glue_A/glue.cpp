// glue.cpp A [R]: referee glue_A, written from scratch.
// Every pair (L, H): L a graceful tree line with a throat (either side w), H a graceful tree line with w on slot 0, dots(L)+dots(H)-1 <= A.
// Checks G graceful and a tree; for EVERY set S of leaves of G (at most K per set, default 4): G-S graceful iff L-S and H-S both are;
// no true pair crosses; no true pair of L or of H contains w (when w is a leaf there). R > 0: R random large pairs as well.
#include <bits/stdc++.h>
using namespace std; typedef vector<pair<int,int>> B; typedef long long ll;
struct Line{B b;int m;};
static int fnd(vector<int>&p,int x){while(p[x]!=x)x=p[x];return x;}
static void gen(int m,int d,B&cur,vector<int>p,vector<Line>&out){
  if(d==0){out.push_back({cur,m});return;}
  for(int a=0;a+d<m;a++){int x=fnd(p,a),y=fnd(p,a+d);if(x==y)continue;auto q=p;q[x]=y;cur.push_back({a,a+d});gen(m,d-1,cur,q,out);cur.pop_back();}}
static int throat(const Line&L){for(auto&e:L.b)if(e.second-e.first==1){int g=e.second;for(auto&f:L.b)if(!(f.first<g&&f.second>=g))return -1;return g;}return -1;}
// graceful after deleting the marked dots (brackets touching them go too); a single dot counts as graceful
static bool good(const B&b,int m,const vector<char>&del){vector<int>s(m);int k=0;for(int i=0;i<m;i++){s[i]=k;if(!del[i])k++;}
  vector<char>seen(m+1,0);int c=0;for(auto&e:b)if(!del[e.first]&&!del[e.second]){int d=abs(s[e.first]-s[e.second]);if(d<1||d>=k||seen[d])return false;seen[d]=1;c++;}return c==k-1;}
static vector<int> leaves(const B&b,int m){vector<int>d(m,0);for(auto&e:b)d[e.first]++,d[e.second]++;vector<int>r;for(int i=0;i<m;i++)if(d[i]==1)r.push_back(i);return r;}
ll npairs=0,nsets=0,nbad=0,ncross=0,nw=0,ntrue=0;int K=4;
static bool check(const Line&L,int g,int side,const Line&H){ // side 0: w=g-1, side 1: w=g
  int a=L.m,r=H.m-1,m=a+r,w=side?g:g-1;auto lm=[&](int s){return s<g?s:s+r;};auto hm=[&](int t){return side?g+r-t:g-1+t;};
  B G;for(auto&e:L.b)G.push_back({lm(e.first),lm(e.second)});for(auto&e:H.b)G.push_back({hm(e.first),hm(e.second)});
  vector<int>fromL(m,-1),fromH(m,-1);for(int i=0;i<a;i++)fromL[lm(i)]=i;for(int t=0;t<=r;t++)fromH[hm(t)]=t;
  bool ok=true;vector<char>D(m,0),DL(a,0),DH(r+1,0);
  {vector<int>p(m);iota(p.begin(),p.end(),0);for(auto&e:G){int x=fnd(p,e.first),y=fnd(p,e.second);if(x==y)ok=false;p[x]=y;}for(int i=0;i<m;i++)if(fromL[i]<0&&fromH[i]<0)ok=false;}
  if(!good(G,m,D))ok=false; auto lf=leaves(G,m);
  vector<int>cur;function<void(int)>rec=[&](int i){
    if(!cur.empty()){nsets++;bool x=good(G,m,D),y=good(L.b,a,DL),z=good(H.b,r+1,DH);if(x!=(y&&z)){ok=false;}
      if(cur.size()==2&&x){auto one=[&](int q){vector<char>E(m,0);E[q]=1;return good(G,m,E);};if(!one(cur[0])&&!one(cur[1])){ntrue++;bool c0=fromL[cur[0]]>=0,c1=fromL[cur[1]]>=0;if(c0!=c1){ncross++;ok=false;}}}}
    if((int)cur.size()==K)return;
    for(int j=i;j<(int)lf.size();j++){int q=lf[j];if(fromL[q]==w||fromH[q]==0){ok=false;continue;}cur.push_back(q);D[q]=1;if(fromL[q]>=0)DL[fromL[q]]=1;else DH[fromH[q]]=1;
      rec(j+1);cur.pop_back();D[q]=0;if(fromL[q]>=0)DL[fromL[q]]=0;else DH[fromH[q]]=0;}};
  rec(0);npairs++;if(!ok&&nbad++<3){printf("BAD g=%d side=%d L:",g,side);for(auto&e:L.b)printf(" %d-%d",e.first,e.second);printf(" H:");for(auto&e:H.b)printf(" %d-%d",e.first,e.second);puts("");}
  return ok;}
// if w is a leaf it comes off alone, so is in no true pair
static void wchk(const Line&L,int w){auto lf=leaves(L.b,L.m);if(find(lf.begin(),lf.end(),w)==lf.end())return;vector<char>D(L.m,0);D[w]=1;if(!good(L.b,L.m,D))nw++;}
mt19937 R(12345);
static bool rnd(int m,bool thr,Line&o,int&g){g=1+R()%(m-1);vector<int>p(m);iota(p.begin(),p.end(),0);o.m=m;o.b.clear();
  for(int d=m-1;d;d--){vector<int>c;for(int a=0;a+d<m;a++)if((!thr||(a<g&&a+d>=g))&&fnd(p,a)!=fnd(p,a+d))c.push_back(a);if(c.empty())return false;int a=c[R()%c.size()];p[fnd(p,a)]=fnd(p,a+d);o.b.push_back({a,a+d});}return true;}
int main(int c,char**v){int A=atoi(v[1]);vector<vector<Line>>all(A+1);
  for(int m=2;m<A;m++){B cur;vector<int>p(m);iota(p.begin(),p.end(),0);gen(m,m-1,cur,p,all[m]);}
  {Line e;e.m=2;e.b={{0,1}};if(all[2].empty())all[2].push_back(e);}
  for(int a=2;a<A;a++){ll t=0;vector<pair<Line,int>>T;for(auto&L:all[a]){int g=throat(L);if(g>0)T.push_back({L,g}),t++;wchk(L,0);if(g>0)wchk(L,g),wchk(L,g-1);}
    printf("%d dots: %zu graceful tree lines, %lld with a throat\n",a,all[a].size(),t);
    for(int b=2;a+b-1<=A;b++)for(auto&x:T)for(auto&H:all[b])for(int s=0;s<2;s++)check(x.first,x.second,s,H);}
  printf("exhaustive to %d dots: pairs (L,w,H) %lld, sets %lld, violations %lld, true pairs %lld, across %lld, w a leaf but not coming off alone %lld\n",A,npairs,nsets,nbad,ntrue,ncross,nw);
  if(c>2){int N=atoi(v[2]);npairs=nsets=nbad=ntrue=ncross=0;K=2;while(npairs<N){Line L,H;int g,h;int a=10+R()%60,b=10+R()%60;while(!rnd(a,true,L,g));while(!rnd(b,false,H,h));check(L,g,R()%2,H);}
   printf("random, parts of 10 to 69 dots: pairs %lld, sets (1 or 2 leaves) %lld, violations %lld, true pairs %lld, across %lld\n",npairs,nsets,nbad,ntrue,ncross);}}
