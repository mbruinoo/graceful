// Base: every word of class K with n nodes (26..38), every pair p <= 4, q >= 5 (q any place of its side; q <= 4, p >= 5 follows by reading the word backwards):
// is it met by one cut w = x|y with both pieces of at most 25 nodes (exact tables),
// or by one block of at most 16 nodes (q <= 11) into a state that the rest (6..25 nodes, exact table) closes, or by a cut or block whose rest has 26 or more nodes and is met by induction?  Pairs not met and not excluded by parity are written to a file "word p q".
// usage: base TABDIR n threads leftovers.txt blocktable states
#include "tabs.h"
#include <thread>
#include <atomic>
#include <mutex>
typedef unsigned u32; struct R{int off,A,P,g0,g1;}; // off into rows
struct Map{vector<u64> k;vector<R> v;u64 m;void init(size_t n){m=1;while(m<2*n)m<<=1;k.assign(m,0);v.resize(m);m--;}size_t h(u64 z)const{z*=0x9E3779B97F4A7C15ull;return (z>>31)&m;}void put(u64 z,R r){size_t i=h(z);while(k[i])i=(i+1)&m;k[i]=z;v[i]=r;}const R*get(u64 z)const{size_t i=h(z);while(k[i]){if(k[i]==z)return &v[i];i=(i+1)&m;}return 0;}};
Map M;vector<u32> rows,rev; // rev: 5 rows per word, bit d = P-1-q ; stored at off*? separately
inline u32 br(u32 x,int P){u32 r=0;while(x){int b=__builtin_ctz(x);x&=x-1;r|=1u<<(P-1-b);}return r;}
int main(int c,char**v){string dir=v[1];Tabs T;T.states(v[6]);T.load(v[5]);T.exact(dir,6,25);int n=atoi(v[2]),th=atoi(v[3]);vector<pair<u64,R>> tmp;
 for(int k=1;k<=25;k++){ifstream f(dir+"/L"+to_string(k),ios::binary);u64 z;int A;while(f.read((char*)&z,8)){f.read((char*)&A,4);R r;r.off=rows.size();r.A=A;int L=(63-__builtin_clzll(z))/2;int g[2]={0,0};for(int i=0;i<L;i++){int l=z>>(2*(L-1-i))&3;g[i&1]+=1+(l==2);g[1-(i&1)]+=l>0;}r.g0=g[0];r.g1=g[1];r.P=g[(L-1)&1];if(A!=g[0])abort();rows.resize(rows.size()+A+5);f.read((char*)&rows[r.off],4*A);for(int p=0;p<5;p++)rows[r.off+A+p]=p<A?br(rows[r.off+p],r.P):0;tmp.push_back({z,r});}}
 M.init(tmp.size());for(auto&k:tmp)M.put(k.first,k.second);tmp.clear();tmp.shrink_to_fit();
 u64 T1[2][5];for(int s=0;s<2;s++)for(int p=0;p<5;p++){T1[s][p]=~31ull;if(!s)T1[s][p]&=~(1ull<<p);}
 vector<string> pre;{vector<string> q={""};while(q.size()){string w=q.back();q.pop_back();if(nodes(w)>=10){pre.push_back(w);continue;}for(int l=0;l<3;l++){string u=w+char('0'+l);if(u.find("000")==string::npos)q.push_back(u);}}}
 atomic<size_t> nx{0};atomic<long> words{0},left{0},excl{0},cuts{0},blk{0},ind{0};mutex mu;FILE*out=fopen(v[4],"w");vector<thread> ts;
 for(int t=0;t<th;t++)ts.emplace_back([&]{long lw=0,lc=0,lb=0,li=0;int w[64],G[65][2],N[65];
  auto eval=[&](int L,u64 full){lw++;int s=(L-1)&1;u64 all=(1ull<<G[L][s])-1,need[5],met[5]={0,0,0,0,0};for(int p=0;p<5;p++)need[p]=p<G[L][0]?all&T1[s][p]:0;
   int c0=1;while(N[c0]*2<n)c0++;for(int z=0;z<2*L;z++){int l=c0+((z&1)?-(z+1)/2:z/2);if(l<1||l>=L||N[l]>25||n-N[l]>25)continue;lc++;const R*x=M.get(full>>(2*(L-l))),*y=M.get((full&((1ull<<(2*(L-l)))-1))|1ull<<(2*(L-l)));if(!x||!y)abort();int g=G[l][s];bool ok=true;for(int p=0;p<5;p++){if(need[p]&~met[p]){u32 d=rows[x->off+x->A+p];while(d){int b=__builtin_ctz(d);if(b>=y->A)break;d&=d-1;met[p]|=(u64)rows[y->off+b]<<g;}if(need[p]&~met[p])ok=false;}}if(ok)return;}
   lb++;{int pi[16],pn[16],si[16],sn[16],a=0,b=0;u64 z=1;int k=0;for(int i=0;i<L;i++){z=z<<2|w[i];k+=1+w[i];if(k>15)break;pi[a]=T.wid.find(z)->second;pn[a++]=k;}z=1;k=0;for(int i=L-1;i>=0;i--){z=z<<2|w[i];k+=1+w[i];if(k>15)break;si[b]=T.wid.find(z)->second;sn[b++]=k;}
    bool ok=false;for(int i=0;i<a&&!ok;i++)for(int j=0;j<b&&!ok;j++){int k=pn[i]+sn[j];if(k>16)break;int m=n-k;if(m>25||m<6)continue;int len=L-i-j-2;const u64*e=T.get(pi[i],si[j],s);if(!e)continue;u64 mc=((full>>(2*(j+1)))&((1ull<<(2*len))-1))|1ull<<(2*len),cl=T.cm.find(mc)->second;ok=true;for(int p=0;p<5;p++){u64 o=need[p]&~met[p]&0xFFF;while(o){int q=__builtin_ctzll(o);o&=o-1;if(e[p*J+q]&cl)met[p]|=1ull<<q;}if(need[p]&~met[p])ok=false;}}if(ok)return;}
   string W;for(int i=0;i<L;i++)W+=char('0'+w[i]);
   // induction: a rest of 26 nodes or more is met at every pair of T that parity allows (sizes below n are done before n)
   {li++;auto prom=[&](const Tree&Y,int d,int r){int g=Y.side[Y.sp.back()];return d>=0&&r>=0&&d<Y.S[0]&&r<Y.S[g]&&min(d,r)<=4&&!(min(d,r)==0&&max(d,r)<=4)&&!(g==0&&d==r)&&!excluded(Y,d,r);};auto todo=[&]{for(int p=0;p<5;p++)if(need[p]&~met[p])return true;return false;};
    for(int l=1;l<L&&n-N[l]>25&&todo();l++){Tree Y(W.substr(l));const R*x=M.get(full>>(2*(L-l)));int g=G[l][s];for(int p=0;p<5;p++){u64 o=need[p]&~met[p];while(o){int q=__builtin_ctzll(o);o&=o-1;if(q<g)continue;u32 d=rows[x->off+x->A+p];while(d){int b=__builtin_ctz(d);d&=d-1;if(prom(Y,b,q-g)){met[p]|=1ull<<q;break;}}}}}
    string A;for(int i=0;i<L-2&&todo();i++){A+=W[i];int a=T.id(A);if(a<0)break;string B;for(int j=0;i+j<L-2;j++){B+=W[L-1-j];int b=T.id(B);if(b<0||T.wn[a]+T.wn[b]>16)break;if(n-T.wn[a]-T.wn[b]<=25)continue;const u64*e=T.get(a,b,s);if(!e)continue;unique_ptr<Tree> Y;for(int p=0;p<5;p++){u64 o=need[p]&~met[p]&0xFFF;while(o){int q=__builtin_ctzll(o);o&=o-1;u64 m=e[p*J+q];while(m){int k=__builtin_ctzll(m);m&=m-1;if(!Y)Y.reset(new Tree(W.substr(i+1,L-i-j-2)));int sa=T.W[k][1],sb=T.W[k][2];if(prom(*Y,sa-1,sb)||prom(*Y,sa,sb-1)){met[p]|=1ull<<q;break;}}}}}}
    if(!todo())return;}Tree X(W);for(int p=0;p<5;p++)for(int q=0;q<G[L][s];q++)if((need[p]&~met[p])>>q&1){if(excluded(X,p,q)){excl++;continue;}left++;lock_guard<mutex> g(mu);fprintf(out,"%s %d %d\n",W.c_str(),p,q);}};
  function<void(int,u64)> go=[&](int L,u64 z){if(N[L]==n){eval(L,z);return;}for(int l=0;l<3&&N[L]+1+l<=n;l++){if(!l&&L>=2&&!w[L-1]&&!w[L-2])continue;w[L]=l;N[L+1]=N[L]+1+l;G[L+1][0]=G[L][0];G[L+1][1]=G[L][1];G[L+1][L&1]+=1+(l==2);G[L+1][1-(L&1)]+=l>0;go(L+1,z<<2|l);}};
  while(true){size_t i=nx++;if(i>=pre.size())break;N[0]=G[0][0]=G[0][1]=0;u64 z=1;int L=0;for(char ch:pre[i]){int l=ch-'0';w[L]=l;N[L+1]=N[L]+1+l;G[L+1][0]=G[L][0];G[L+1][1]=G[L][1];G[L+1][L&1]+=1+(l==2);G[L+1][1-(L&1)]+=l>0;z=z<<2|l;L++;}go(L,z);}words+=lw;cuts+=lc;blk+=lb;ind+=li;});
 for(auto&t:ts)t.join();fclose(out);printf("n=%d words %ld cuts used %ld, words that needed blocks %ld, words that needed a rest above 25 %ld; pairs excluded %ld, OPEN %ld\n",n,(long)words,(long)cuts,(long)blk,(long)ind,(long)excl,(long)left);}
