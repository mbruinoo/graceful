// holes P: for every tree with p<=P edges, nodes v,w, and m=2..p+1: is there a labelling of the tree, v on 0, w on c, using exactly the numbers
// 0..N-1 (N=p+m) except c+e*k*x and the lengths 1..N-1 except k*x (x=1..m-1), for some k>=1, e=+-1?   env LIST=1 prints failures.
#include <bits/stdc++.h>
using namespace std; typedef vector<vector<int>> G;
string enc(const G&a,int v,int p){vector<string>c;for(int w:a[v])if(w!=p)c.push_back(enc(a,w,v));sort(c.rbegin(),c.rend());string s="(";for(auto&x:c)s+=x;return s+")";}
string enc2(const G&a,int v,int p,int mk){vector<string>c;for(int w:a[v])if(w!=p)c.push_back(enc2(a,w,v,mk));sort(c.rbegin(),c.rend());string s=v==mk?"[":"(";for(auto&x:c)s+=x;return s+(v==mk?"]":")");}
string canon(const G&a){string r;int n=a.size();for(int i=0;i<n;i++)r=max(r,enc(a,i,-1));return r;}
G dec(const string&s){G a;vector<int>st;for(char ch:s){if(ch=='('){int v=a.size();a.push_back({});if(st.size()){a[v].push_back(st.back());a[st.back()].push_back(v);}st.push_back(v);}else st.pop_back();}return a;}
int p_,par[32],ordr[32],lab[32],W; unsigned long long budget;
bool go(int i,unsigned num,unsigned len){ if(i>p_)return true; int u=ordr[i],q=lab[par[u]];
 if(u==W){int d=abs(lab[W]-q);return (len>>d&1)&&go(i+1,num,len&~(1u<<d));}
 for(unsigned t=num;t;t&=t-1){int x=__builtin_ctz(t),d=abs(x-q);if(!(len>>d&1))continue;lab[u]=x;if(go(i+1,num&~(1u<<x),len&~(1u<<d)))return true;}return false;}
int main(int c_,char**a_){int P=atoi(a_[1]);bool list=getenv("LIST");int MM=getenv("MMAX")?atoi(getenv("MMAX")):99;set<string>cur={canon(G(1))};
 for(int p=1;p<=P;p++){p_=p;set<string>nx;for(auto&s:cur){G a=dec(s);int n=a.size();for(int u=0;u<n;u++){G b=a;b.push_back({u});b[u].push_back(n);nx.insert(canon(b));}}cur=nx;
  vector<long long> yes(p+2),yes2(p+2),yf(p+2);long long tot=0;map<int,string>ex;
  for(auto&s:cur){G a=dec(s);int n=p+1;set<string>seen;for(int v=0;v<n;v++){
    vector<int>o={v};par[v]=-1;for(size_t i=0;i<o.size();i++)for(int w:a[o[i]])if(w!=par[o[i]]){par[w]=o[i];o.push_back(w);}
    // depth-first order
    vector<int>d;function<void(int)>f=[&](int x){d.push_back(x);for(int w:a[x])if(w!=par[x])f(w);};f(v);for(int i=0;i<n;i++)ordr[i]=d[i];
    for(int w=0;w<n;w++){string key=enc2(a,v,-1,w);if(!seen.insert(key).second)continue;tot++;W=w;
     for(int m=2;m<=min(p+1,MM);m++){int N=p+m;bool k1=false,k2=false;
      for(int k=1;k*(m-1)<N&&!(k2);k++){if(k==1&&k1)continue;unsigned hl=0;for(int x=1;x<m;x++)hl|=1u<<(k*x);
       bool found=false;for(int c=0;c<N&&!found;c++){if((c==0)!=(w==v))continue;for(int e=1;e>=-1&&!found;e-=2){int end=c+e*k*(m-1);if(end<0||end>=N)continue;unsigned hn=0;bool bad=false;for(int x=1;x<m;x++){if(c+e*k*x==0)bad=true;hn|=1u<<(c+e*k*x);}if(bad)continue;
         unsigned num=((1u<<N)-1)&~hn&~1u&~(1u<<c),len=((1u<<N)-2)&~hl;lab[v]=0;lab[w]=c;if(go(1,num,len))found=true;}}
       if(found){if(k==1)k1=true;else k2=true;}}
      if(k1)yf[m]++;if(k2)yes2[m]++;if(k1||k2)yes[m]++;else{if(!ex.count(m))ex[m]=key;if(list)printf("FAIL p=%d m=%d %s\n",p,m,key.c_str());}}}}}
  printf("p=%d requests %lld |",p,tot);for(int m=2;m<=min(p+1,MM);m++)printf(" m-1=%d: %.1f%% (k=1 %.0f, k>1 %.0f)",m-1,100.*yes[m]/tot,100.*yf[m]/tot,100.*yes2[m]/tot);puts("");fflush(stdout);}}
