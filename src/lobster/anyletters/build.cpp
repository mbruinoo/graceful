// End-to-end test of the statement, sharing no code with the other programs: for given long words it BUILDS an alpha-labelling for every promised pair (p,q) and tests it from the definition.
// It uses only the way of the argument: a first piece cut off, or a block at both ends, and the promise for the rest; pieces are found by its own search.  Pairs that parity excludes are counted.
// usage: build seed seconds lo hi kind   (or: build one WORD p q, prints the places)     kind 0: random letters; 1: words with 1..1 or 2 0 2 0.. between ends of at most 3 letters (where parity matters)
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <string>
#include <set>
#include <map>
#include <random>
#include <functional>
#include <algorithm>
#include <chrono>
#include <array>
using namespace std;typedef vector<int> V;
struct Lob{V par,col,deg,sp;int c[2]={0,0};void add(int p,int k){par.push_back(p);col.push_back(k);deg.push_back(0);c[k]++;if(p>=0){deg[p]++;deg.back()++;}}
 Lob(const string&w,int k0=0){int pr=-1;for(size_t i=0;i<w.size();i++){int k=(k0+i)%2;add(pr,k);pr=par.size()-1;sp.push_back(pr);if(w[i]>'0')add(pr,1-k);if(w[i]>'1')add(par.size()-1,k);}}int n()const{return par.size();}};
int cnt(const string&w){int n=0;for(char c:w)n+=c-'0'+1;return n;}
bool promised(int p,int q){int a=min(p,q),b=max(p,q);return a<=4&&(a>0||b>4);}
// parity: the sum over all edges of (place+place) counts a node of degree d with weight d; modulo 2 only odd degrees count.  Sum of 0..n-2 must match.  Nodes whose place is known: the ends, and what an end leaf on an extreme place forces.
bool ruledout(const string&w,int p,int q){Lob T(w);int n=T.n();V at(n,-1);int f=T.sp[0],l=T.sp.back();at[f]=p;at[l]=q;for(int e=0;e<2;e++){int dir=e?-1:1,i=e?w.size()-1:0;for(int top=0;top<2;top++){int x=at[T.sp[i]],S=T.c[T.col[T.sp[i]]];if(w[i]!='0'||(top?S-1-x:x)!=0)continue;for(int j=1;j<(int)w.size();j++){int v=T.sp[i+dir*j],d=(j+1)/2;d=j/2;int y=top?T.c[T.col[v]]-1-d:d;if(at[v]>=0&&at[v]!=y)return true;at[v]=y;if(w[i+dir*j]!='0')break;}}}
 long odd=0;for(int k=0;k<2;k++){int fo=0,fe=0;long all=(long)T.c[k]*(T.c[k]-1)/2,kn=0;for(int v=0;v<n;v++)if(T.col[v]==k){if(at[v]>=0){kn+=at[v];if(T.deg[v]&1)odd+=at[v];}else (T.deg[v]&1?fo:fe)++;}if(fo&&fe)return false;if(fo)odd+=all-kn;}long want=(long)(n-1)*(n-2)/2;return ((odd-want)&1)!=0;}
mt19937 g;
// search on a forest: given places for some nodes, edge sums 0..m-1 once each
struct Srch{V par,col;int c[2],m;vector<V> nb,who;V at;vector<char> us;long left;bool put(int v,int x){if(x<0||x>=c[col[v]]||who[col[v]][x]>=0||at[v]>=0)return false;V z;for(int u:nb[v])if(at[u]>=0){int s=x+at[u];if(s>=m||us[s]||count(z.begin(),z.end(),s))return false;z.push_back(s);}for(int s:z)us[s]=1;at[v]=x;who[col[v]][x]=v;return true;}
 void rem(int v){for(int u:nb[v])if(at[u]>=0)us[at[u]+at[v]]=0;who[col[v]][at[v]]=-1;at[v]=-1;}
 bool rec(int s){while(s<m&&us[s])s++;if(s==m)return count(at.begin(),at.end(),-1)==0;if(--left<0)return false;vector<array<int,4>> o;for(int x=0;x<=s&&x<c[0];x++){int y=s-x;if(y>=c[1])continue;int a=who[0][x],b=who[1][y];if(a>=0&&b>=0)continue;if(a>=0){for(int u:nb[a])if(at[u]<0)o.push_back({u,y,-1,0});}else if(b>=0){for(int u:nb[b])if(at[u]<0)o.push_back({u,x,-1,0});}else for(size_t v=0;v<par.size();v++){int u=par[v];if(u>=0&&at[u]<0&&at[v]<0){if(col[v])o.push_back({u,x,(int)v,y});else o.push_back({(int)v,x,u,y});}}}
  shuffle(o.begin(),o.end(),g);for(auto&k:o){if(!put(k[0],k[1]))continue;if(k[2]<0){if(rec(s+1))return true;}else if(put(k[2],k[3])){if(rec(s+1))return true;rem(k[2]);}rem(k[0]);if(left<0)return false;}return false;}
 bool run(const vector<array<int,2>>&fix,long L,int tries){int n=par.size();nb.assign(n,{});for(int v=0;v<n;v++)if(par[v]>=0){nb[v].push_back(par[v]);nb[par[v]].push_back(v);}while(tries--){at.assign(n,-1);who.assign(2,V());who[0].assign(c[0],-1);who[1].assign(c[1],-1);us.assign(m+1,0);left=L;for(auto&f:fix){if(f[1]<0)return false;if(at[f[0]]==f[1])continue;if(!put(f[0],f[1]))return false;}if(rec(0))return true;}return false;}};
map<string,V> memo;V whole(const string&w,int p,int q,long L,int tr){string k=w+","+to_string(p)+","+to_string(q);auto it=memo.find(k);if(it!=memo.end())return it->second;Lob T(w);Srch s;s.par=T.par;s.col=T.col;s.c[0]=T.c[0];s.c[1]=T.c[1];s.m=T.n()-1;V r;if(s.run({{T.sp[0],p},{T.sp.back(),q}},L,tr))r=s.at;if(r.size()){if(memo.size()>300000)memo.clear();memo[k]=r;}return r;}
bool okpair(const string&w,int p,int q){Lob T(w);int k=(w.size()-1)%2;return p>=0&&q>=0&&p<T.c[0]&&q<T.c[k]&&(k||p!=q)&&promised(p,q)&&!ruledout(w,p,q);}
long blocksused=0,cutsused=0,direct=0;
// places in the order of Lob(w)
V label(const string&w,int p,int q){int n=cnt(w),L=w.size(),kq=(L-1)%2;if(n<=30){for(long l=300;l<=300000;l*=10){V r=whole(w,p,q,l,20);if(r.size()){direct++;return r;}}}
 auto join=[&](const string&x,const V&px,const string&y,const V&py){Lob X(x);V r=px;Lob Y(y,x.size()%2);for(int v=0;v<Y.n();v++)r.push_back(py[v]+X.c[Y.col[v]]);return r;};
 for(int pass=0;pass<3;pass++){ // cuts
  if(!(p<=4&&q<=4))for(int l=1;l<L;l++){string x=w.substr(0,l),y=w.substr(l);int nx=cnt(x);if(nx>20||n-nx<19)break;Lob X(x);int kx=(l-1)%2,r=q-X.c[kq];if(r<0)break;for(int d=0;d<X.c[kx]&&d<14;d++){if(!okpair(y,d,r))continue;V px=whole(x,p,X.c[kx]-1-d,pass?20000:500,4);if(px.empty())continue;V py=label(y,d,r);if(py.empty())continue;cutsused++;return join(x,px,y,py);}}
  if(p>4&&q<=4){string rw(w.rbegin(),w.rend());V r=label(rw,q,p);if(r.empty())return r;Lob A(rw),B(w);V o(n);V a(A.sp),b(B.sp);for(int i=0;i<L;i++)for(int z=0;z<=w[i]-'0';z++)o[b[i]+z]=r[a[L-1-i]+z];return o;}
  // blocks
  vector<array<int,2>> xy;for(int i=1;i<L;i++)for(int j=1;i+j<L;j++){int k=cnt(w.substr(0,i))+cnt(w.substr(L-j));if(k<=(pass?20:16)&&k>=4&&n-k>=19)xy.push_back({i,j});}shuffle(xy.begin(),xy.end(),g);for(auto&z:xy){string x=w.substr(0,z[0]),y=w.substr(L-z[1]),R=w.substr(z[0],L-z[0]-z[1]);Lob X(x),Y(y,(L-z[1])%2);int kr=(z[0])%2;Srch s;s.par=X.par;s.col=X.col;for(int v=0;v<Y.n();v++){s.par.push_back(Y.par[v]<0?-1:Y.par[v]+X.n());s.col.push_back(Y.col[v]);}s.c[0]=X.c[0]+Y.c[0];s.c[1]=X.c[1]+Y.c[1];int k=X.n()+Y.n();s.m=k-2;int e1=X.sp.back(),e2=X.n()+Y.sp[0],qn=X.n()+Y.sp.back();if(q>=s.c[kq]||p>=s.c[0])continue;
   vector<array<int,2>> st;for(int a=0;a<7;a++)for(int b=0;b<7;b++)if(okpair(R,a-1,b)||okpair(R,a,b-1))st.push_back({a,b});shuffle(st.begin(),st.end(),g);for(auto&t:st){if(!s.run({{0,p},{qn,q},{e1,s.c[s.col[e1]]-1-t[0]},{e2,s.c[s.col[e2]]-1-t[1]}},pass?5000:300,2))continue;for(int o=0;o<2;o++){int a=t[0]-1+o,b=t[1]-o;if(!okpair(R,a,b))continue;V pr=label(R,a,b);if(pr.empty())continue;blocksused++;V res(s.at.begin(),s.at.begin()+X.n());Lob RR(R,kr);for(int v=0;v<RR.n();v++)res.push_back(pr[v]+s.c[RR.col[v]]);for(int v=X.n();v<k;v++)res.push_back(s.at[v]);return res;}}}}
 return V();}
bool test(const string&w,const V&a,int p,int q){Lob T(w);int n=T.n();if((int)a.size()!=n||a[T.sp[0]]!=p||a[T.sp.back()]!=q)return false;set<int> lab,dif;for(int v=0;v<n;v++){if(a[v]<0||a[v]>=T.c[T.col[v]])return false;lab.insert(T.col[v]?n-1-a[v]:a[v]);}for(int v=0;v<n;v++)if(T.par[v]>=0){int u=T.par[v];int x=T.col[u]?n-1-a[u]:a[u],y=T.col[v]?n-1-a[v]:a[v];dif.insert(abs(x-y));}return (int)lab.size()==n&&(int)dif.size()==n-1&&*dif.begin()==1&&*dif.rbegin()==n-1;}
int main(int c,char**v){if(c==5&&string(v[1])=="one"){string w=v[2];int p=atoi(v[3]),q=atoi(v[4]);V a=label(w,p,q);if(!test(w,a,p,q))return 1;for(int x:a)printf("%d ",x);printf("\n");return 0;}g.seed(atoi(v[1]));double lim=atof(v[2]);int lo=atoi(v[3]),hi=atoi(v[4]),kind=atoi(v[5]);auto t0=chrono::steady_clock::now();long words=0,pairs=0,out=0,bad=0;while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<lim){int n=lo+g()%(hi-lo+1);string w;if(kind==0){int m=g()%4;while(cnt(w)<n)w+=char('0'+(m==1?(g()%4?2:g()%3):m==2?(g()%4?0:g()%3):g()%3));}else{for(int i=g()%4;i>0;i--)w+=char('0'+g()%3);bool one=g()%2;int z=g()%2;while(cnt(w)<n-3){w+=one?'1':(z?'2':'0');z^=1;}for(int i=g()%4;i>0;i--)w+=char('0'+g()%3);}if(w.find("000")!=string::npos||cnt(w)<19)continue;words++;Lob T(w);int k=(w.size()-1)%2;
  for(int p=0;p<T.c[0];p++)for(int q=0;q<T.c[k];q++){int P=T.c[0]-1-p,Q=T.c[k]-1-q;if(!k&&p==q)continue;bool lowp=promised(p,q),hi=promised(P,Q);if(!lowp&&!hi)continue;if(kind==0&&g()%8)continue;if(ruledout(w,p,q)){out++;continue;}V a;if(lowp)a=label(w,p,q);else{a=label(w,P,Q);for(int z=0;z<(int)a.size();z++)a[z]=T.c[T.col[z]]-1-a[z];}pairs++;if(!test(w,a,p,q)){bad++;printf("%s %s %d %d\n",a.empty()?"NOT BUILT":"WRONG",w.c_str(),p,q);fflush(stdout);}}}
 printf("words %ld (%d..%d nodes), pairs labelled and tested %ld, excluded by parity %ld, not built %ld; blocks %ld cuts %ld small pieces %ld\n",words,lo,hi,pairs-bad,out,bad,blocksused,cutsused,direct);}
