// for every line of every (T',v), node p ready, node q: can a bare leg of k nodes be hung on q with the old order kept (new slots anywhere), p staying ready?
// also SWAP (only leaves of v move, to the top).  ./ins n k
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef unsigned long long U;
int n,N,K;
static U mix(U x){x^=x>>30;x*=0xbf58476d1ce4e5b9ULL;x^=x>>27;x*=0x94d049bb133111ebULL;return x^(x>>31);}
// ready slots of a line given brackets lo/hi by length, M = longest
static unsigned ready(const int*lo,const int*hi,int M){unsigned r=0;for(int g=1;g<=M;g++){int k=0;while(k<M&&lo[M-k]<g&&hi[M-k]>=g)k++;bool s=true;for(int l=M-k-1;l>=1&&s;l--)if(lo[l]<g&&hi[l]>=g)s=false;if(!s)continue;int x=g-(M-k+1);if(x>=0)r|=1u<<x;x=g+M-k;if(x<=M)r|=1u<<x;}return r;}
struct St{int dv=0,vl=0;long lines=0,ins=0,swp=0;string nm;};
map<array<U,3>,St> G; 
struct Ins{vector<int> ns;}; vector<vector<int>> P; // new slots in leg order
int main(int c,char**v){n=atoi(v[1]);K=atoi(v[2]);N=n-1;int M=N+K;
 {vector<int>q;function<void()>r=[&]{if((int)q.size()==K){P.push_back(q);return;}for(int s=1;s<=M;s++)if(!count(q.begin(),q.end(),s)){q.push_back(s);r();q.pop_back();}};r();}
 vector<vector<array<int,2>>> L; {vector<array<int,2>>e;vector<int>u(n);iota(u.begin(),u.end(),0);function<void(int,vector<int>)>r=[&](int l,vector<int>u){if(!l){L.push_back(e);return;}for(int i=0;i+l<=N;i++)if(u[i]!=u[i+l]){auto w=u;int a=u[i],b=u[i+l];for(int&z:w)if(z==a)z=b;e.push_back({i,i+l});r(l-1,w);e.pop_back();}};r(N,u);}
 #pragma omp parallel for schedule(dynamic,16)
 for(size_t z=0;z<L.size();z++){auto&E=L[z];vector<vector<int>>a(n);int lo[20],hi[20];for(auto&e:E){a[e[0]].push_back(e[1]);a[e[1]].push_back(e[0]);lo[e[1]-e[0]]=e[0];hi[e[1]-e[0]]=e[1];}
  unsigned R=ready(lo,hi,N);if(!(R&~1u))continue;
  vector<int>par(n,-1),ord{0};for(int i=0;i<(int)ord.size();i++)for(int w:a[ord[i]])if(w!=par[ord[i]])par[w]=ord[i],ord.push_back(w);
  function<string(int,int,int)>code=[&](int u,int p,int q){vector<string>s;for(int w:a[u])if(w!=par[u])s.push_back(code(w,p,q));if(u==q)s.push_back("Q");sort(s.begin(),s.end());string t=u==p?"[":"(";for(auto&x:s)t+=x;return t+(u==p?"]":")");};
  vector<unsigned> I(n,0),S(n,0);int vl=0;for(int w:a[0])vl+=a[w].size()==1;
  // insert
  for(auto&q:P){unsigned mk=0;for(int s:q)mk|=1u<<s;int pos[20],j=0;for(int s=0;s<=M;s++)if(!(mk>>s&1))pos[j++]=s;unsigned used=0;bool ok=true;int l2[20],h2[20];for(auto&e:E){int x=pos[e[0]],y=pos[e[1]],l=y-x;if(used>>l&1){ok=false;break;}used|=1u<<l;l2[l]=x;h2[l]=y;}if(!ok)continue;
   for(int i=0;i+1<K&&ok;i++){int x=q[i],y=q[i+1],l=abs(x-y);if(used>>l&1)ok=false;used|=1u<<l;l2[l]=min(x,y);h2[l]=max(x,y);}if(!ok)continue;
   for(int i=0;i<n;i++){int x=pos[i],y=q[0],l=abs(x-y);if(used>>l&1)continue;l2[l]=min(x,y);h2[l]=max(x,y);unsigned r=ready(l2,h2,M);for(int p=1;p<n;p++)if((R>>p&1)&&(r>>pos[p]&1))I[i]|=1u<<p;}}
  // swap: v-leaves on the leg's slots go to the free top slots
  unsigned lf=0;for(int w:a[0])if(a[w].size()==1)lf|=1u<<w;unsigned top=0;for(int s=N+1;s<=M;s++)top|=1u<<s;
  for(auto&q:P){unsigned mk=0;for(int s:q)mk|=1u<<s;if(mk&~(lf|top))continue;unsigned used=0;bool ok=true;int l2[20],h2[20];
   auto put=[&](int x,int y){int l=abs(x-y);if(used>>l&1)ok=false;used|=1u<<l;l2[l]=min(x,y);h2[l]=max(x,y);};
   for(auto&e:E)if(!(e[0]==0&&(mk>>e[1]&1)&&(lf>>e[1]&1)))put(e[0],e[1]);for(int s=N+1;s<=M;s++)if(!(mk>>s&1))put(0,s);for(int i=0;i+1<K;i++)put(q[i],q[i+1]);if(!ok)continue;
   for(int i=0;i<n;i++){if(mk>>i&1)continue;int l=abs(i-q[0]);if(used>>l&1)continue;l2[l]=min(i,q[0]);h2[l]=max(i,q[0]);unsigned r=ready(l2,h2,M);for(int p=1;p<n;p++)if((R>>p&1)&&!(mk>>p&1)&&(r>>p&1))S[i]|=1u<<p;}}
  map<string,array<int,2>> loc;for(int p=1;p<n;p++)if(R>>p&1)for(int q=0;q<n;q++){auto&t=loc[code(0,p,q)];t[0]|=I[q]>>p&1;t[1]|=S[q]>>p&1;}
  #pragma omp critical
  for(auto&t:loc){static map<string,int> dummy;U h=hash<string>()(t.first);St&s=G[{h,0,0}];if(s.nm.empty())s.nm=t.first,s.dv=a[0].size(),s.vl=vl;s.lines++;s.ins+=t.second[0];s.swp+=t.second[1];}
 }
 for(int d=1;d<=4;d++)for(int f=0;f<2;f++){long c=0,no=0,nos=0;double sh=0,ss=0,l=0;vector<pair<long,string>>ex;for(auto&e:G){St&s=e.second;if(min(s.dv,4)!=d||(s.vl>0)!=f)continue;c++;no+=!s.ins;nos+=!s.swp;sh+=1.*s.ins/s.lines;ss+=1.*s.swp/s.lines;l+=s.lines;if(!s.ins)ex.push_back({s.lines,s.nm});}
  sort(ex.rbegin(),ex.rend());if(c){printf("T' %d leg %d deg v %d%s %s | cases %ld | INSERT: mean share %.2f, no line works %ld | SWAP: mean share %.2f, no line works %ld |",n,K,d,d==4?"+":"",f?"leaf on v":"no leaf ",c,sh/c,no,ss/c,nos);for(size_t i=0;i<ex.size()&&i<3;i++)printf(" %ld %s",ex[i].first,ex[i].second.c_str());puts("");}}
}
