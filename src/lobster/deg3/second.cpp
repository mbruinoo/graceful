// Second program for the step of DEG3.md (every n >= the printed depth). Shares no code with drive.cpp.
// Input: a certificate, one piece per line, with places:
//   B x y s p q a b : places...   block: first node of x on p, last node of y on q (s: is it on the other side from the first node?), inner ends a and b below the top; edge sums 0..k-3 once each
//   C x p e : places...           cut piece: alpha-labelling of x with ends on p and e
// Nodes are numbered along the spine, each spine node followed by what hangs on it.
// Every line is tested from the definition. Then all ways of reading letters are run through, for one pair (s,p,q) at a time.
// Parity of a bound word is a short formula here (DEG3.md section 3), not a computation on filler words.
// usage: second threads < certificate
#include <cstdio>
#include <cstdlib>
#include <string>
#include <vector>
#include <map>
#include <unordered_map>
#include <iostream>
#include <sstream>
#include <thread>
#include <atomic>
#include <mutex>
#include <array>
#include <cmath>
#include <algorithm>
using namespace std;
typedef unsigned long long U;
static bool promised(int same,int p,int q){int lo=min(p,q),hi=max(p,q);if(same&&p==q)return false;if(lo>4)return false;return !(lo==0&&hi<=4);}
struct Shape{vector<int> col;vector<pair<int,int>> e;int first,last,cnt[2];
 Shape(){cnt[0]=cnt[1]=0;}
 void strand(const string&w,int c0){int prev=-1;for(size_t i=0;i<w.size();i++){int c=(c0+i)%2,v=node(c);if(prev>=0)e.push_back({prev,v});if(i==0)first=v;last=prev=v;int l=w[i]-'0';if(l){int m=node(1-c);e.push_back({v,m});for(int j=1;j<l;j++){int f=node(c);e.push_back({m,f});}}}}
 int node(int c){col.push_back(c);cnt[c]++;return col.size()-1;}};
static void die(const string&l,const char*w){fprintf(stderr,"bad line (%s): %s\n",w,l.c_str());exit(1);}
static bool sums(const Shape&h,const vector<int>&pl,int upto){int n=h.col.size();if((int)pl.size()!=n)return false;vector<char> use[2]={vector<char>(h.cnt[0],0),vector<char>(h.cnt[1],0)};for(int v=0;v<n;v++){int c=h.col[v];if(pl[v]<0||pl[v]>=h.cnt[c]||use[c][pl[v]])return false;use[c][pl[v]]=1;}
 vector<char> s(upto+1,0);if((int)h.e.size()!=upto+1)return false;for(auto&k:h.e){int z=pl[k.first]+pl[k.second];if(z>upto||s[z])return false;s[z]=1;}return true;}
// ---- the pieces, for each (s,p) and q; cuts for each p
static U code(const string&w){U z=1;for(char c:w)z=z<<2|(U)(c-'0');return z;}
struct K2{U a,b;bool operator==(const K2&o)const{return a==o.a&&b==o.b;}};struct H2{size_t operator()(const K2&k)const{return (k.a*0x9E3779B97F4A7C15ULL)^((k.b<<17|k.b>>47)*0xD6E8FEB86659FD93ULL);}};
typedef unordered_map<K2,vector<pair<int,int>>,H2> Blk;
map<int,Blk> blk;unordered_map<U,vector<int>> cut[5];int maxb=0,maxc=0;const int QMAX=32; // q = 30, 31 stand for every larger q of the same parity
struct Kind{int alt;int par;int c0,c1;string m;}; // a class of unread middles; c0,c1: nodes added on the side of the first node of the middle and on the other
vector<Kind> kinds[2];
// parity of a bound word. u: first 3 letters, v: last 3 letters (in reading order of the word), alt: middle 2020.. (st: does letter number 3 (from 0) carry 2?) or letters 1,3 only; L letters; N0,N1 nodes on the side of the first spine node and on the other.
// p,q places of the ends; ptop,qtop: is it the top place. Only the parities of N, and N mod 4 for alt, enter.
static bool forbidden(const string&u,const string&v,bool alt,bool st,int L,int N0,int N1,int p,bool ptop,int q,bool qtop){
 int N[2]={N0,N1};int se=(L-1)&1;      // side of the last spine node
 int two[2]={0,0},odd[2]={0,0};        // nodes of unknown place with an even / odd number of neighbours, per side
 int kt[2]={0,0},ko[2]={0,0};          // sum of known places of even / odd nodes (mod 2 is enough)
 if(alt){int c=st?1:0;/* side of a letter 2 */odd[c]++;two[1-c]++;}else{odd[0]++;odd[1]++;}
 for(int e=0;e<2;e++){const string&w=e?v:u;int side0=e?se:0,pl=e?q:p;bool top=e?qtop:ptop,run=w[e?2:0]=='0'&&(pl==0||top);
  for(int i=0;i<3;i++){int l=(e?w[2-i]:w[i])-'0',c=(side0+i)&1,deg=(i?2:1)+(l>0);bool known=(i==0)||run;int z=0;if(i==0)z=pl;else if(run){int dd=i==1?0:1;/* 0,0,1 along the path */z=top?N[c]-1-dd:dd;}
   if(known){(deg%2?ko:kt)[c]+=z&1;}else (deg%2?odd:two)[c]++;
   if(i>0&&run&&l!=0)run=false;   // the chain stops at the first node that is not bare
   if(l>0){(l%2?odd:two)[1-c]++;/* node next to the spine: 1+(l-1) neighbours */ if(l>1)odd[c]++;}}}
 int tot=(N0-1)*(N1-1);for(int c=0;c<2;c++){if(two[c]&&odd[c])return false;if(two[c])tot+=N[c]*(N[c]-1)/2-ko[c];else tot+=kt[c];}
 return tot&1;}
static bool okA(char c){return c=='1'||c=='3';}
struct Job{int s,p,q;const Blk*b;const unordered_map<U,vector<int>>*c;string X,Y;vector<int> nx{0},ny{0};vector<U> cx{1},cy{1};int side[2]={0,0};vector<array<int,4>> T;/* i,j,first,second place asked of the rest */long seen=0;int deep=0;bool failed=false;string where;
 // could the letters read, from position i on, belong to the middle of kind alt?
 static bool fits(const string&S,int i,int alt){for(size_t k=i+3;k<S.size();k++){if(alt){if(okA(S[k])||(k>(size_t)i+3&&S[k]==S[k-1]))return false;}else if(!okA(S[k]))return false;}return true;}
 bool rest_free(const array<int,4>&t)const{for(int a=0;a<2;a++)if(fits(X,t[0],a)&&fits(Y,t[1],a))return false;return true;}
 // is the word made of X from i, middle k, Y to j excluded for (a,b)?
 bool ex(int i,int j,const Kind&k,int a,int b,bool btop,int N0,int N1)const{ // N0: side of w's first node in this rest
  if(!fits(X,i,k.alt)||!fits(Y,j,k.alt))return false;int lx=X.size()-i,ly=Y.size()-j,L=lx+k.m.size()+ly;
  if(k.alt){ // the middle must join the read letters in turn
   string m=X.substr(i+3)+k.m;string y(Y.rbegin(),Y.rend()-j);m+=y.substr(0,y.size()-3);for(size_t z=1;z<m.size();z++)if(m[z]==m[z-1])return false;
   return forbidden(X.substr(i,3),y.substr(y.size()-3),true,m[0]=='2',L,i%2?N1:N0,i%2?N0:N1,a,false,b,btop);}
  string y(Y.rbegin(),Y.rend()-j);return forbidden(X.substr(i,3),y.substr(y.size()-3),false,false,L,i%2?N1:N0,i%2?N0:N1,a,false,b,btop);}
 bool closed(){if(T.empty())return false;for(auto&t:T)if(rest_free(t))return true;if(X.size()<3||Y.size()<3)return false;
  bool any=false;for(auto&t:T)if((int)X.size()-t[0]>=3&&(int)Y.size()-t[1]>=3)any=true;if(!any)return false; // it also serves every middle that is not a pattern
  for(auto&k:kinds[(s+1+X.size()+Y.size())&1]){int o=X.size()&1,add0=o?k.c1:k.c0,add1=o?k.c0:k.c1;int N[2]={side[0]+add0,side[1]+add1};
   if(k.alt){string w=X.substr(max<int>(0,X.size()-2))+k.m+string(1,Y.back());if(w.find("000")!=string::npos)continue;string z=k.m+string(Y.rbegin(),Y.rend()).substr(0,2);if(z.find("000")!=string::npos)continue;}
   for(int top=0;top<2;top++){ if(top){if(q<5)continue;if(q<30){if(((N[s]-1-q)&3)||side[s]>q+1)continue;}else if((N[s]-1-q)&1)continue;}
    if(ex(0,0,k,p,q,top,N[0],N[1]))continue;bool ok=false;
    for(auto&t:T){if((int)X.size()-t[0]<3||(int)Y.size()-t[1]<3)continue;int M[2]={N[0]-tk(t[0],t[1],0),N[1]-tk(t[0],t[1],1)};if(!ex(t[0],t[1],k,t[2],t[3],top&&t[1]==0,M[0],M[1])){ok=true;break;}}
    if(!ok)return false;}}
  return true;}
 int tk(int i,int j,int c)const{int g[2]={0,0};for(int z=0;z<i;z++){int l=X[z]-'0';g[z&1]+=max(l,1);g[1-(z&1)]+=l>0;}for(int z=0;z<j;z++){int l=Y[z]-'0',d=(s+z)&1;g[d]+=max(l,1);g[1-d]+=l>0;}return g[c];}
 void look(bool left){int I=X.size(),J=Y.size();for(int o=1;o<=(left?J:I);o++){int i=left?I:o,j=left?o:J;if(nx[i]+ny[j]>maxb)break;auto it=b->find({cx[i],cy[j]});if(it==b->end())continue;int same=((s+i+j)&1)==0;for(auto&ab:it->second)for(int h=0;h<2;h++){int a=ab.first-!h,d=ab.second-h;if(a>=0&&d>=0&&a<=5&&d<=5&&promised(same,a,d))T.push_back({i,j,a,d});}}
  if(left&&nx[I]<=maxc){auto it=c->find(cx[I]);if(it!=c->end()){int g=tk(I,0,s),pd=(I-1)&1,Pn=tk(I,0,pd);for(int e:it->second){int d=Pn-1-e,z=q-g;if(d>=0&&d<=7&&z>=0&&promised(((s+I)&1)==0,d,z))T.push_back({I,0,d,z});}}}}
 void put(bool left,char l){string&S=left?X:Y;int c=left?S.size()&1:(s+S.size())&1;S+=l;auto&n=left?nx:ny;auto&z=left?cx:cy;n.push_back(n.back()+1+l-'0');z.push_back(z.back()<<2|(U)(l-'0'));side[c]+=max(l-'0',1);side[1-c]+=l>'0';}
 void un(bool left){string&S=left?X:Y;char l=S.back();S.pop_back();int c=left?S.size()&1:(s+S.size())&1;side[c]-=max(l-'0',1);side[1-c]-=l>'0';(left?nx:ny).pop_back();(left?cx:cy).pop_back();}
 bool turn()const{int a=nx.back(),b_=ny.back();if(q>=12&&Y.size()>=3)return a<=28||a<=b_;return a<=b_;}
 void go(){if(failed)return;seen++;if(closed()){deep=max(deep,nx.back()+ny.back());return;}
  if(nx.back()>60||ny.back()>60||X.size()>30||Y.size()>30){failed=true;where=X+" ... "+string(Y.rbegin(),Y.rend());return;}
  bool l=turn();string&S=l?X:Y;for(char ch='0';ch<'4';ch++){size_t L=S.size();if(ch=='0'&&L>1&&S[L-1]=='0'&&S[L-2]=='0')continue;put(l,ch);size_t keep=T.size();look(l);go();T.resize(keep);un(l);if(failed)return;}}
};
int main(int argc,char**argv){int th=argc>1?atoi(argv[1]):4;string l;long nb=0,nc=0;
 while(getline(cin,l)){istringstream f(l);string t;f>>t;Shape h;vector<int> pl;string x,y,colon;int s,p,q,a,b,z;
  if(t=="B"){if(!(f>>x>>y>>s>>p>>q>>a>>b>>colon)||colon!=":")die(l,"form");while(f>>z)pl.push_back(z);h.strand(x,0);int f1=h.first,l1=h.last;h.strand(y,s);int f2=h.first,l2=h.last;int k=h.col.size();if(!sums(h,pl,k-3))die(l,"sums");if(pl[f1]!=p||pl[f2]!=q||h.cnt[h.col[l1]]-1-pl[l1]!=a||h.cnt[h.col[l2]]-1-pl[l2]!=b)die(l,"ends");blk[s*10000+p*100+q][{code(x),code(y)}].push_back({a,b});maxb=max(maxb,k);nb++;}
  else if(t=="C"){int e;if(!(f>>x>>p>>e>>colon)||colon!=":"||p>4)die(l,"form");while(f>>z)pl.push_back(z);h.strand(x,0);int k=h.col.size();if(!sums(h,pl,k-2))die(l,"sums");if(pl[h.first]!=p||pl[h.last]!=e)die(l,"ends");cut[p][code(x)].push_back(e);maxc=max(maxc,k);nc++;}
  else die(l,"type");}
 printf("%ld blocks to %d nodes and %ld cut pieces to %d nodes tested from the definition\n",nb,maxb,nc,maxc);fflush(stdout);
 // classes of unread middles: letters 1,3 only: both sides get as many nodes as there are letters, mod 2 (and any of the two residues mod 4, which matters only for whether q is the top place)
 for(int par=0;par<2;par++){for(int c0=par;c0<4;c0+=2)for(int c1=par;c1<4;c1+=2)kinds[par].push_back({0,par,c0,c1,par?"1":"11"});for(int st=0;st<2;st++)for(int L=par?1:2;L<=4;L+=2){string m;for(int i=0;i<L;i++)m+=((i+st)&1)?'0':'2';int g[2]={0,0};for(int i=0;i<L;i++){int v=m[i]-'0';g[i&1]+=max(v,1);g[1-(i&1)]+=v>0;}kinds[par].push_back({1,par,g[0]&3,g[1]&3,m});}}
 struct R{int s,p,q;long seen;int deep;bool fail;string where;};vector<R> J;for(int s=0;s<2;s++)for(int p=0;p<5;p++)for(int q=p;q<QMAX;q++)if(promised(s==0,p,q))J.push_back({s,p,q,0,0,false,""});
 atomic<size_t> nx{0};mutex mu;vector<thread> v;for(auto&r:J)blk[r.s*10000+r.p*100+r.q];for(int t=0;t<th;t++)v.emplace_back([&]{size_t i;while((i=nx++)<J.size()){auto&r=J[i];Job j;j.s=r.s;j.p=r.p;j.q=r.q;j.b=&blk.at(r.s*10000+r.p*100+r.q);j.c=&cut[r.p];j.go();r.seen=j.seen;r.deep=j.deep;r.fail=j.failed;r.where=j.where;lock_guard<mutex> l(mu);printf("%s sides, pair (%d,%d): %ld readings, deepest %d%s\n",r.s?"different":"same",r.p,r.q,r.seen,r.deep,r.fail?(", NOT CLOSED at "+r.where).c_str():"");fflush(stdout);}});for(auto&t:v)t.join();
 long tot=0,bad=0;int d=0;for(auto&r:J){tot+=r.seen;bad+=r.fail;d=max(d,r.deep);}printf("pairs %zu, readings %ld, deepest reading %d nodes, pairs not closed %ld\n",J.size(),tot,d,bad);}
