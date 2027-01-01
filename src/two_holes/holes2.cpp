// holes2 P T1[,T2[,T3]] [mode r M]: for every tree with p <= P edges (p >= PMIN), every v (mode 3: v has 3+ neighbours,
// default; mode 1: v a leaf; mode 2: v has 2) and nodes w_i: is there a labelling of the tree, v on 0, w_i on c_i, using
// exactly the numbers 0..p+T (T = sum t_i) except the holes {c_i+e_i*k_i*x} and the lengths 1..p+T except {k_i*x},
// x = 1..t_i, all holes disjoint in numbers and in lengths, for some k_i >= 1, e_i = +-1?
// r M: only trees with index = r mod M. env PMIN; env LIST=1: every failure; env ALL=1: every request with its answer.
// Output: "p P sizes S class C total X fail Y"; class 0: w's all distinct and not v; 1: two w's equal, none is v;
// 2: some w is v. A request is counted once up to isomorphism (holes of equal size are interchangeable).
#include <bits/stdc++.h>
using namespace std; typedef vector<vector<int>> G;
string enc(const G&a,int v,int p,const vector<string>&m){vector<string>c;for(int w:a[v])if(w!=p)c.push_back(enc(a,w,v,m));sort(c.rbegin(),c.rend());string s="("+m[v];for(auto&x:c)s+=x;return s+")";}
string canon(const G&a){string r;int n=a.size();vector<string>m(n);for(int i=0;i<n;i++)r=max(r,enc(a,i,-1,m));return r;}
G dec(const string&s){G a;vector<int>st;for(char ch:s){if(ch=='('){int v=a.size();a.push_back({});if(st.size()){a[v].push_back(st.back());a[st.back()].push_back(v);}st.push_back(v);}else st.pop_back();}return a;}
int nn,nh,N,par[40],ordr[40],lab[40],hw[3],ht[3],hk[3],he[3];
// quick tries: a node budget and a random starting value; only if they all fail, the exhaustive search (rnd = false)
int twin[40]; // previous leaf at the same node with no hole (their numbers may be taken increasing), or -1
long long budget; bool rnd; unsigned seed=12345; static inline int rn(){seed=seed*1103515245u+12345u;return (seed>>16)&32767;}
bool go(int i,uint64_t num,uint64_t len);
// choose the holes sitting at node u (just labelled), then go on with node i
bool place(int h,int u,int i,uint64_t num,uint64_t len){
 while(h<nh&&hw[h]!=u)h++;
 if(h==nh)return go(i,num,len);
 int c=lab[u],t=ht[h];
 for(int k=1;k*t<N;k++){uint64_t hl=0;for(int x=1;x<=t;x++)hl|=1ull<<(k*x);if((len&hl)!=hl)continue;
  for(int e=1;e>=-1;e-=2){int end=c+e*k*t;if(end<0||end>=N)continue;uint64_t hn=0;for(int x=1;x<=t;x++)hn|=1ull<<(c+e*k*x);if((num&hn)!=hn)continue;
   hk[h]=k;he[h]=e;if(place(h+1,u,i,num&~hn,len&~hl))return true;}}
 return false;}
bool go(int i,uint64_t num,uint64_t len){ if(i==nn)return true; if(--budget<0)return false; int u=ordr[i],q=lab[par[u]];
 uint64_t lo=rnd?num&((1ull<<(rn()%N))-1):0;
 for(int half=0;half<2;half++)for(uint64_t m=half?lo:num&~lo;m;m&=m-1){int x=__builtin_ctzll(m),d=abs(x-q);if(!(len>>d&1)||(twin[u]>=0&&x<lab[twin[u]]))continue;lab[u]=x;if(place(0,u,i+1,num&~(1ull<<x),len&~(1ull<<d)))return true;}return false;}
int main(int ac,char**av){int P=atoi(av[1]);vector<int>T;{stringstream ss(av[2]);string x;while(getline(ss,x,','))T.push_back(atoi(x.c_str()));}
 nh=T.size();int mode=ac>3?atoi(av[3]):3,R=ac>4?atoi(av[4]):0,M=ac>5?atoi(av[5]):1;int PMIN=getenv("PMIN")?atoi(getenv("PMIN")):1;
 bool list=getenv("LIST"),all=getenv("ALL");int sum=0;for(int i=0;i<nh;i++){ht[i]=T[i];sum+=T[i];}
 set<string>cur={canon(G(1))};
 for(int p=1;p<=P;p++){set<string>nx;for(auto&s:cur){G a=dec(s);int n=a.size();for(int u=0;u<n;u++){G b=a;b.push_back({u});b[u].push_back(n);nx.insert(canon(b));}}cur=nx;
  if(p<PMIN)continue; long long tot[3]={0},fail[3]={0};int idx=-1;
  for(auto&s:cur){if(++idx%M!=R)continue;G a=dec(s);int n=p+1;nn=n;N=p+1+sum;set<string>seen;
   for(int v=0;v<n;v++){int dg=a[v].size();if(mode==3?dg<3:mode==1?dg!=1:dg!=2)continue;
    vector<int>o={v},sz(n,1);par[v]=v;for(size_t i=0;i<o.size();i++)for(int w:a[o[i]])if(w!=par[o[i]]){par[w]=o[i];o.push_back(w);}
    long long comb=1;for(int i=0;i<nh;i++)comb*=n;
    for(long long z=0;z<comb;z++){long long y=z;for(int i=0;i<nh;i++){hw[i]=y%n;y/=n;}
     bool skip=false;for(int i=1;i<nh;i++)if(ht[i]==ht[i-1]&&hw[i]<hw[i-1])skip=true;if(skip)continue;
     vector<string>mk(n);mk[v]="v";for(int i=0;i<nh;i++)mk[hw[i]]+=char('a'+(ht[i]));
     for(auto&m:mk)sort(m.begin(),m.end());
     if(!seen.insert(enc(a,v,-1,mk)).second)continue;
     int cl=0;for(int i=0;i<nh;i++)for(int j=0;j<i;j++)if(hw[i]==hw[j])cl=1;for(int i=0;i<nh;i++)if(hw[i]==v)cl=2;
     tot[cl]++;
     // depth-first order, branches holding hole nodes first
     vector<int>has(n,0);for(int i=0;i<nh;i++)for(int x=hw[i];;x=par[x]){has[x]++;if(x==v)break;}
     int m=0;function<void(int)>f=[&](int x){ordr[m++]=x;vector<int>ch;for(int w:a[x])if(x==v||w!=par[x])ch.push_back(w);
       stable_sort(ch.begin(),ch.end(),[&](int p1,int p2){return has[p1]>has[p2];});for(int w:ch)f(w);};f(v);
     for(int i=0;i<n;i++)twin[i]=-1;{vector<int>last(n,-1);for(int i=1;i<n;i++){int u=ordr[i];if(a[u].size()!=1)continue;bool h=false;for(int j=0;j<nh;j++)h|=hw[j]==u;if(h)continue;twin[u]=last[par[u]];last[par[u]]=u;}}
     lab[v]=0;uint64_t num=((1ull<<N)-1)&~1ull,len=((1ull<<N)-1)&~1ull;
     bool ok=false;rnd=true;for(int a_=0;a_<40&&!ok;a_++){budget=2000;ok=place(0,v,1,num,len);}
     if(!ok){rnd=false;budget=LLONG_MAX;ok=place(0,v,1,num,len);}
     if(!ok)fail[cl]++;
     if(all||(!ok&&list)){printf("%s p=%d tree=",ok?"OK":"FAIL",p);for(int i=0;i<n;i++)for(int w:a[i])if(w>i)printf("%d-%d,",i,w);printf(" v=%d w=",v);for(int i=0;i<nh;i++)printf("%d,",hw[i]);printf(" class=%d",cl);if(ok){printf(" lab=");for(int i=0;i<n;i++)printf("%d,",lab[i]);printf(" holes=");for(int i=0;i<nh;i++)printf("%d:%d,",hk[i],he[i]);}puts("");}
    }}}
  for(int c=0;c<3;c++)printf("SUM p=%d sizes=%s mode=%d class=%d total=%lld fail=%lld\n",p,av[2],mode,c,tot[c],fail[c]);fflush(stdout);}}
