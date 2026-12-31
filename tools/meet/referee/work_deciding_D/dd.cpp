// Deciding read of Statement D (README 43.4): builds or refutes, written from the statement alone.
// Sum form: places 0.. on each side, the n-1 edge sums are 0..n-2 once each.
// Search: take the smallest and the largest missing sum, branch on the one with fewer ways to make it.
//   ./dd all N part parts            every word of N nodes, every normal pair (p<=4, q>=p, p=0 -> q>=5)
//   ./dd one WORD p q                complete search for one pair (no limit)
//   ./dd exact WORD                  complete search for every normal pair, against the prediction
//   ./dd refute N part parts [sec]  complete search for the excluded pairs of words of N nodes, in shuffled order
//   ./dd twoend N part parts sec     the first spine node carries TWO branches (a..f = 11 12 13 22 23 33): not covered by the letters of D
//   ./dd rand LO HI count seed kind  random words, every normal pair; kind 0 free, 1 inner letters 1/3, 2 inner 0 2 in turn
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
#include <random>
#include <algorithm>
#include <chrono>
using namespace std; typedef unsigned long long U;
struct Tree{int n,sz[2],first,last;vector<int> side,twin;vector<vector<int>> ad;vector<pair<int,int>> ed;
 int add(int s){side.push_back(s);twin.push_back(-1);ad.push_back({});sz[s]++;return n++;}
 void join(int a,int b){ad[a].push_back(b);ad[b].push_back(a);if(side[a]==side[b])abort();ed.push_back(side[a]?make_pair(b,a):make_pair(a,b));}
 Tree(const string&w){n=0;sz[0]=sz[1]=0;int prev=-1;for(size_t i=0;i<w.size();i++){int s=i&1,v=add(s);if(prev>=0)join(prev,v);else first=v;prev=last=v;
   if(w[i]>='a'){const char*z[6]={"11","12","13","22","23","33"};int first1=-1;for(const char*c=z[w[i]-'a'];*c;c++){int a=add(!s);join(v,a);if(*c=='1'){if(first1>=0)twin[a]=first1;first1=a;}if(*c=='2')join(a,add(s));if(*c=='3'){int b=add(s);join(a,b);int d=add(s);join(a,d);twin[d]=b;}}}
   if(w[i]=='1')join(v,add(!s));
   if(w[i]=='2'){int a=add(!s);join(v,a);join(a,add(s));}
   if(w[i]=='3'){int a=add(!s);join(v,a);int b=add(s);join(a,b);int c=add(s);join(a,c);twin[c]=b;}}}};
// the count mod 2 with forcing, on the whole tree, straight from the text
bool excluded(const Tree&t,int p,int q){vector<int> pl(t.n,-1);pl[t.first]=p;pl[t.last]=q;
 for(int e:{t.first,t.last})if(t.ad[e].size()==1){int S=t.side[e],P=pl[e];bool lo=P==0,hi=P==t.sz[S]-1;if(!lo&&!hi)continue;
  int v=t.ad[e][0];pl[v]=lo?0:t.sz[!S]-1;if(t.ad[v].size()==2){int u=t.ad[v][0]==e?t.ad[v][1]:t.ad[v][0];pl[u]=lo?1:t.sz[S]-2;}}
 int tot=0;for(int s=0;s<2;s++){bool two=true,odd=true;long a=0,b=0;for(int v=0;v<t.n;v++)if(t.side[v]==s){bool d2=t.ad[v].size()==2;
   if(pl[v]<0){(d2?two:odd)=false;}else (d2?a:b)+=pl[v];}
  long all=(long)t.sz[s]*(t.sz[s]-1)/2;if(two)tot+=a&1;else if(odd)tot+=(all-b)&1;else return false;}
 return ((tot^((t.sz[0]-1)*(t.sz[1]-1)))&1)!=0;}
struct Opt{signed char u,a,v,b;};
struct Srch{const Tree&t;int pl[64],at[2][64];U fre[2],miss;int left;long nodes=0,lim;bool out=false;mt19937_64&r;
 Srch(const Tree&t,mt19937_64&r):t(t),r(r){}
 bool put(int v,int x,U&add){pl[v]=x;at[t.side[v]][x]=v;fre[t.side[v]]&=~(1ull<<x);left--;bool ok=true;
  for(int u:t.ad[v])if(pl[u]>=0){U b=1ull<<(pl[u]+x);if(!(miss&b))ok=false;else{miss&=~b;add|=b;}}return ok;}
 void un(int v){int s=t.side[v];fre[s]|=1ull<<pl[v];at[s][pl[v]]=-1;pl[v]=-1;left++;}
 bool can(int v){return t.twin[v]<0||pl[t.twin[v]]>=0;}
 void opts(int s,vector<Opt>&o,size_t cap){o.clear();
  for(int i=max(0,s-t.sz[1]+1);i<t.sz[0]&&i<=s;i++){int j=s-i;int a=at[0][i],b=at[1][j];
   if(a>=0&&b<0){for(int u:t.ad[a])if(pl[u]<0&&can(u))o.push_back({(signed char)u,(signed char)j,-1,0});}
   else if(a<0&&b>=0){for(int u:t.ad[b])if(pl[u]<0&&can(u))o.push_back({(signed char)u,(signed char)i,-1,0});}
   else if(a<0&&b<0){for(auto&e:t.ed)if(pl[e.first]<0&&pl[e.second]<0&&can(e.first)&&can(e.second))o.push_back({(signed char)e.first,(signed char)i,(signed char)e.second,(signed char)j});}
   if(o.size()>=cap)return;}}
 bool go(){if(!miss)return left==0;if(++nodes>lim){out=true;return false;}
  vector<Opt> o,o2;int lo=__builtin_ctzll(miss),hi=63-__builtin_clzll(miss);opts(lo,o,1<<30);if(o.empty())return false;
  if(hi!=lo&&o.size()>1){opts(hi,o2,o.size());if(o2.size()<o.size())o.swap(o2);}
  for(size_t k=o.size();k>1;k--)swap(o[k-1],o[r()%k]);
  for(auto&c:o){U add=0;bool ok=put(c.u,c.a,add);bool two=false;if(ok&&c.v>=0){two=true;ok=put(c.v,c.b,add);}
   if(ok&&go())return true;if(two)un(c.v);un(c.u);miss|=add;if(out)return false;}
  return false;}
 // 1 found, 0 none (complete), -1 limit
 int run(int p,int q,long L){lim=L;nodes=0;out=false;memset(pl,-1,sizeof pl);memset(at,-1,sizeof at);for(int s=0;s<2;s++)fre[s]=(1ull<<t.sz[s])-1;miss=(1ull<<(t.n-1))-1;left=t.n;U a=0;
  if(!put(t.first,p,a)||!put(t.last,q,a))return 0;if(go())return 1;return out?-1:0;}
 bool test(int p,int q){U s0=0,s1=0,e=0;for(int v=0;v<t.n;v++){if(pl[v]<0||pl[v]>=t.sz[t.side[v]])return false;U b=1ull<<pl[v];U&s=t.side[v]?s1:s0;if(s&b)return false;s|=b;}
  for(auto&x:t.ed){U b=1ull<<(pl[x.first]+pl[x.second]);if(e&b)return false;e|=b;}return e==(1ull<<(t.n-1))-1&&pl[t.first]==p&&pl[t.last]==q;}
};
int solve(const Tree&t,int p,int q,mt19937_64&r,long total,long&spent){Srch s(t,r);long L=t.n*4;spent=0;
 while(true){int k=s.run(p,q,L);spent+=s.nodes;if(k==1){if(!s.test(p,q)){puts("BAD LABELLING");exit(2);}return 1;}if(k==0)return 0;if(total&&spent>total)return -1;L=L*5/4+1;}}
long W,P,X,F,N,Un,worst;
void word(const string&w,mt19937_64&r,long total,double frac=1){Tree t(w);W++;int sl=t.side[t.last];
 for(int p=0;p<=4&&p<t.sz[0];p++)for(int q=p?p:5;q<t.sz[sl];q++){if(sl==0&&p==q)continue;if(frac<1&&(r()%1000000)>=frac*1e6)continue;P++;
  if(excluded(t,p,q)){X++;continue;}long sp;int k=solve(t,p,q,r,total,sp);worst=max(worst,sp);
  if(k==1)F++;else if(k==0){N++;printf("NONE %s n=%d (%d,%d)\n",w.c_str(),t.n,p,q);}else{Un++;printf("LIMIT %s n=%d (%d,%d)\n",w.c_str(),t.n,p,q);}fflush(stdout);}}
void sum(const char*h){printf("%s: words %ld pairs %ld excluded %ld labelled %ld none %ld limit %ld worst %ld\n",h,W,P,X,F,N,Un,worst);}
long idx=0;int part,parts;double tmax;chrono::steady_clock::time_point t0;
void rec(string&w,int left,mt19937_64&r){if(!left){if(idx++%parts==part)word(w,r,0);return;}
 for(char c='0';c<='3';c++){if(c-'0'+1>left)continue;int L=w.size();if(c=='0'&&L>1&&w[L-1]=='0'&&w[L-2]=='0')continue;w+=c;rec(w,left-(c-'0'+1),r);w.pop_back();}}
void collect(string&w,int left,vector<string>&A){if(!left){A.push_back(w);return;}for(char c='0';c<='3';c++){if(c-'0'+1>left)continue;int L=w.size();if(c=='0'&&L>1&&w[L-1]=='0'&&w[L-2]=='0')continue;w+=c;collect(w,left-(c-'0'+1),A);w.pop_back();}}
int main(int c,char**v){string m=v[1];mt19937_64 r(12345);
 if(m=="all"){part=atoi(v[3]);parts=atoi(v[4]);r.seed(part+1);string w;rec(w,atoi(v[2]),r);sum("all");printf("all words of this size: %ld\n",idx);}
 else if(m=="one"){Tree t(v[2]);int p=atoi(v[3]),q=atoi(v[4]);Srch s(t,r);int k=s.run(p,q,1l<<60);printf("%s n=%d sides %d %d (%d,%d) excluded %d result %d nodes %ld\n",v[2],t.n,t.sz[0],t.sz[1],p,q,excluded(t,p,q),k,s.nodes);}
 else if(m=="exact"){Tree t(v[2]);int bad=0,ex=0,no=0,all=0;for(int p=0;p<=4;p++)for(int q=p?p:5;q<t.sz[t.side[t.last]];q++){if(t.side[t.last]==0&&p==q)continue;Srch s(t,r);int k=s.run(p,q,1l<<60);bool e=excluded(t,p,q);all++;ex+=e;no+=!k;if(k&&e)bad++;if(!k&&!e)printf("NONE %s (%d,%d)\n",v[2],p,q);}printf("%s pairs %d excluded %d none %d excluded-but-met %d\n",v[2],all,ex,no,bad);}
 else if(m=="twoend"){int N=atoi(v[2]);part=atoi(v[3]);parts=atoi(v[4]);double sec=atof(v[5]);auto t0=chrono::steady_clock::now();const int sz[6]={3,4,5,5,6,7};vector<string> A;for(int e=0;e<6;e++){vector<string> B;string w;collect(w,N-sz[e],B);for(auto&b:B)A.push_back(string(1,'a'+e)+b);}mt19937_64 z(7);shuffle(A.begin(),A.end(),z);
  for(size_t i=part;i<A.size();i+=parts){if(chrono::duration<double>(chrono::steady_clock::now()-t0).count()>sec)break;word(A[i],r,0);}sum("first spine node with two branches");printf("of %zu words\n",A.size());}
 else if(m=="refute"){part=atoi(v[3]);parts=atoi(v[4]);double sec=c>5?atof(v[5]):50;auto t0=chrono::steady_clock::now();vector<string> A;string w;collect(w,atoi(v[2]),A);mt19937_64 z(7);shuffle(A.begin(),A.end(),z);long pr=0,met=0,ws=0;
  for(size_t i=part;i<A.size();i+=parts){if(chrono::duration<double>(chrono::steady_clock::now()-t0).count()>sec)break;Tree t(A[i]);ws++;for(int p=0;p<=4;p++)for(int q=p?p:5;q<t.sz[t.side[t.last]];q++){if(t.side[t.last]==0&&p==q)continue;if(!excluded(t,p,q))continue;Srch s(t,r);pr++;if(s.run(p,q,1l<<60)){met++;printf("MET %s (%d,%d)\n",A[i].c_str(),p,q);}}}
  printf("refute: words %ld of %zu, excluded pairs %ld, met %ld\n",ws,A.size(),pr,met);}
 else if(m=="rand"){int lo=atoi(v[2]),hi=atoi(v[3]),cnt=atoi(v[4]),kind=atoi(v[6]);r.seed(atoi(v[5])*10+kind);long lim=c>7?atol(v[7]):2000000;double fr=c>8?atof(v[8]):1;
  while(cnt){int n=lo+r()%(hi-lo+1);string w;int s=0;int ph=r()%2;
   auto ok=[&](char ch){int L=w.size();return !(ch=='0'&&L>1&&w[L-1]=='0'&&w[L-2]=='0');};
   auto tail=[&](int k){while(k){char ch='0'+r()%4;if(!ok(ch))continue;w+=ch;s+=ch-'0'+1;k--;}};
   tail(3);while(s<n-7){char ch=kind==0?'0'+r()%4:kind==1?(r()%2?'1':'3'):((w.size()+ph)%2?'0':'2');if(!ok(ch))break;w+=ch;s+=ch-'0'+1;}tail(3);
   if(s<lo||s>hi)continue;cnt--;word(w,r,lim,fr);}
  sum("rand");}
}
