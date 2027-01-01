// cover N Q: every tree T with n<=N nodes, every node v that is not a leaf: is there a node w and a union T' of branches at w, not holding v,
// with at least Q percent of the edges (t edges), such that the rest P has a hole for T' (v on 0, w on c; numbers c+e*k*x and lengths k*x, x=1..t, free)?
// T' is required to have a graceful labelling with w on 0.  Counted apart: k=1 (shift) enough; only k>=2; none. Also trees with at least one v served.
#include <bits/stdc++.h>
using namespace std; typedef vector<vector<int>> G;
string enc(const G&a,int v,int p){vector<string>c;for(int w:a[v])if(w!=p)c.push_back(enc(a,w,v));sort(c.rbegin(),c.rend());string s="(";for(auto&x:c)s+=x;return s+")";}
string canon(const G&a){string r;int n=a.size();for(int i=0;i<n;i++)r=max(r,enc(a,i,-1));return r;}
G dec(const string&s){G a;vector<int>st;for(char ch:s){if(ch=='('){int v=a.size();a.push_back({});if(st.size()){a[v].push_back(st.back());a[st.back()].push_back(v);}st.push_back(v);}else st.pop_back();}return a;}
int cnt_,par[32],ordr[32],lab[32],W;
bool go(int i,unsigned num,unsigned len){if(i==cnt_)return true;int u=ordr[i],q=lab[par[u]];
 if(u==W){int d=abs(lab[W]-q);return (len>>d&1)&&go(i+1,num,len&~(1u<<d));}
 for(unsigned t=num;t;t&=t-1){int x=__builtin_ctz(t),d=abs(x-q);if(!(len>>d&1))continue;lab[u]=x;if(go(i+1,num&~(1u<<x),len&~(1u<<d)))return true;}return false;}
bool hole(int N,int v,int w,int t,int k){unsigned hl=0;for(int x=1;x<=t;x++)hl|=1u<<(k*x);
 for(int c=0;c<N;c++){if((c==0)!=(w==v))continue;for(int e=1;e>=-1;e-=2){int end=c+e*k*t;if(end<0||end>=N||(c&&e<0&&end<=0&&c%k==0))continue;unsigned hn=0;for(int x=1;x<=t;x++)hn|=1u<<(c+e*k*x);if(hn&1)continue;
  W=w;lab[v]=0;lab[w]=c;if(go(1,((1u<<N)-1)&~hn&~1u&~(1u<<c),((1u<<N)-2)&~hl))return true;}}return false;}
int main(int ac,char**av){int M=atoi(av[1]),Q=atoi(av[2]);bool list=getenv("LIST");set<string>cur={canon(G(1))};
 for(int n=2;n<=M;n++){set<string>nx;for(auto&s:cur){G a=dec(s);for(int u=0;u<n-1;u++){G b=a;b.push_back({u});b[u].push_back(n-1);nx.insert(canon(b));}}cur=nx;if(n<5)continue;
  long long tot=0,k1=0,k2=0,tt=0,any=0;int lp=0;
  for(auto&s:cur){G a=dec(s);set<string>seen;tt++;bool got=false;for(int v=0;v<n;v++){if(a[v].size()<2||!seen.insert(enc(a,v,-1)).second)continue;tot++;
    vector<int>pa(n,-1),o={v},sz(n,1);for(size_t i=0;i<o.size();i++)for(int w:a[o[i]])if(w!=pa[o[i]]){pa[w]=o[i];o.push_back(w);}for(int i=n-1;i>0;i--)sz[pa[o[i]]]+=sz[o[i]];
    struct C{int t,w,mask;};vector<C>cs;set<string>dd;
    for(int w=0;w<n;w++){vector<int>ch;for(int x:a[w])if(x!=pa[w])ch.push_back(x);int K=ch.size();for(int b=1;b<1<<K;b++){int t=0;string id=to_string(w)+":";vector<string>z;for(int i=0;i<K;i++)if(b>>i&1){t+=sz[ch[i]];z.push_back(enc(a,ch[i],w));}if(100*t<Q*(n-1)||t==n-1)continue;sort(z.begin(),z.end());for(auto&q:z)id+=q;if(dd.insert(id).second)cs.push_back({t,w,b});}}
    sort(cs.begin(),cs.end(),[](const C&x,const C&y){return x.t<y.t;});int res=0;
    for(int pass=1;pass<=2&&!res;pass++)for(auto&q:cs){vector<int>ch;for(int x:a[q.w])if(x!=pa[q.w])ch.push_back(x);set<int>cut;for(size_t i=0;i<ch.size();i++)if(q.mask>>i&1)cut.insert(ch[i]);
      cnt_=0;function<void(int)>f=[&](int x){ordr[cnt_++]=x;par[x]=pa[x];for(int y:a[x])if(y!=pa[x]&&!(x==q.w&&cut.count(y)))f(y);};f(v);
      // T' itself must be able to carry 0 on w
      {int c0=cnt_;int sv[32],sp[32];copy(ordr,ordr+32,sv);copy(par,par+32,sp);cnt_=0;ordr[cnt_++]=q.w;par[q.w]=-1;function<void(int)>h=[&](int x){ordr[cnt_++]=x;par[x]=pa[x];for(int y:a[x])if(y!=pa[x])h(y);};for(int x:cut)h(x);
       bool z=hole(q.t+1,q.w,q.w,0,1);cnt_=c0;copy(sv,sv+32,ordr);copy(sp,sp+32,par);if(!z)continue;}
      if(pass==1){if(hole(n,v,q.w,q.t,1)){res=1;break;}}else for(int k=2;k*q.t<n&&!res;k++)if(hole(n,v,q.w,q.t,k))res=2;if(res)break;}
    if(res==1)k1++;if(res==2)k2++;if(res)got=true;else if(list){printf("NONE n=%d %s\n",n,enc(a,v,-1).c_str());}}
   if(got)any++;}
  printf("n=%d rooted trees (v not a leaf) %lld: shift %.1f%%, only large rule %.1f%%, none %.1f%% | trees %lld with some v: %.1f%%\n",n,tot,100.*k1/tot,100.*k2/tot,100.*(tot-k1-k2)/tot,tt,100.*any/tt);fflush(stdout);}}
