// beam [-w WIDTH] [-sec S] [-t THREADS] [-seed K] : look for a line with the root on slot 0 that serves every leaf class (rest graceful), for large trees.
// Take leaves off T at random down to the star of v; put them back one at a time (one leaf into a sorted gap, or two at once), keeping a random pool of
// WIDTH graceful lines per step, half of them those that serve most classes of the current tree. Proves nothing when it stops. A hit is re-checked
// from scratch: lengths 1..n-1 once each, and each removal tested on the closed-up line.
#include <bits/stdc++.h>
#include <thread>
#include <mutex>
#include <atomic>
using namespace std; typedef unsigned long long U;typedef signed char C8;int WD=300;double SEC=20;
struct Tr{int n;vector<int>par;vector<vector<int>>ch;
 void init(const string&s){vector<int>st;for(char c:s){if(c=='('){par.push_back(st.empty()?-1:st.back());st.push_back(par.size()-1);}else st.pop_back();}n=par.size();ch.resize(n);for(int v=1;v<n;v++)ch[par[v]].push_back(v);}
 int classes(const vector<char>&in,vector<int>&lf,vector<int>&cl)const{vector<string>cd(n);for(int v=n-1;v>=0;v--)if(in[v]){vector<string>c;for(int u:ch[v])if(in[u])c.push_back(cd[u]);sort(c.begin(),c.end());cd[v]="(";for(auto&x:c)cd[v]+=x;cd[v]+=")";}
  map<pair<int,string>,int>id;vector<int>o(n,0);map<int,int>r;lf.clear();cl.clear();for(int v=1;v<n;v++)if(in[v]){auto k=make_pair(o[par[v]],cd[v]);if(!id.count(k)){int z=id.size()+1;id[k]=z;}o[v]=id[k];if(cd[v]=="()"){if(!r.count(o[v])){int z=r.size();r[o[v]]=z;}lf.push_back(v);cl.push_back(r[o[v]]);}}return r.size();}};
typedef vector<C8> L; // slot of each dot, -1 absent
typedef bitset<128> B;
bool gr(const Tr&T,const L&l,int x,int y){B m;for(int v=1;v<T.n;v++){if(l[v]<0||v==x||v==y)continue;int a=l[v],b=l[T.par[v]];if(a>b)swap(a,b);int d=b-a;if(x>=0&&a<l[x]&&l[x]<b)d--;if(y>=0&&a<l[y]&&l[y]<b)d--;if(m[d])return 0;m[d]=1;}return 1;}
int serve(const Tr&T,const L&l,const vector<int>&lf,const vector<int>&cl,int nc){vector<char>al(lf.size()),sv(nc,0);for(size_t i=0;i<lf.size();i++)if((al[i]=gr(T,l,lf[i],-1)))sv[cl[i]]=1;
 for(size_t i=0;i<lf.size();i++)if(!al[i])for(size_t j=i+1;j<lf.size();j++)if(!al[j]&&!(sv[cl[i]]&&sv[cl[j]])&&gr(T,l,lf[i],lf[j]))sv[cl[i]]=sv[cl[j]]=1;int k=0;for(char c:sv)k+=c;return k;}
// put y in gap g (new slot number g, 1..m)
L ins(const L&l,int y,int g){L r=l;for(auto&x:r)if(x>=g)x++;r[y]=g;return r;}
int main(int c,char**a){int TH=4;U seed=1;for(int i=1;i+1<c;i+=2){string s=a[i];if(s=="-w")WD=atoi(a[i+1]);if(s=="-sec")SEC=atof(a[i+1]);if(s=="-t")TH=atoi(a[i+1]);if(s=="-seed")seed=atoll(a[i+1]);}
 vector<string>I;string s;while(getline(cin,s))if(s.size())I.push_back(s);atomic<size_t>nx{0};mutex mx;vector<thread>th;
 for(int t=0;t<TH;t++)th.emplace_back([&]{size_t q;while((q=nx++)<I.size()){size_t k=I[q].rfind(' ');string tag=k==string::npos?"-":I[q].substr(0,k),code=k==string::npos?I[q]:I[q].substr(k+1);Tr T;T.init(code);int n=T.n;mt19937_64 R(seed*1000003+q);
  auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};int best=0,nc=0,rounds=0,reach=0;L hit;vector<int>lf,cl;
  while(hit.empty()&&el()<SEC){rounds++;// peel order down to v and its children
   vector<char>in(n,1);vector<int>dg(n),ord;for(int v=1;v<n;v++)dg[v]=T.ch[v].size();int mode=R()%3;
   vector<int>dep(n,0);for(int v=1;v<n;v++)dep[v]=dep[T.par[v]]+1;
   while(1){vector<int>o;for(int v=1;v<n;v++)if(in[v]&&!dg[v]&&T.par[v]!=0)o.push_back(v);if(o.empty())break;int y=o[R()%o.size()];if(mode==1)for(int z:o)if(dep[z]>dep[y])y=z;if(mode==2&&R()%2)for(int z:o)if(dg[T.par[z]]>dg[T.par[y]])y=z;in[y]=0;dg[T.par[y]]--;ord.push_back(y);}
   // base: star of v without its spares that are leaves in T kept in; order of the children random
   vector<L>P;for(int i=0;i<WD;i++){vector<int>c=T.ch[0];shuffle(c.begin(),c.end(),R);L l(n,-1);l[0]=0;for(size_t j=0;j<c.size();j++)l[c[j]]=j+1;P.push_back(l);}
   reverse(ord.begin(),ord.end());int m=T.ch[0].size()+1;vector<vector<L>>lev(ord.size()+3);lev[0]=P;
   bool dead=0;for(size_t s=0;s<ord.size()&&!dead;s++){ // lev[s] -> lev[s+1] singles, lev[s+2] pairs
    auto&Q=lev[s];if(Q.empty()){if(lev[s+1].empty()){dead=1;break;}int y=ord[s];in[y]=1;continue;}
    int y=ord[s],mm=m+s;
    for(auto&l:Q){for(int g=1;g<=mm;g++){L r=ins(l,y,g);if(gr(T,r,-1,-1))lev[s+1].push_back(r);}
     if(s+1<ord.size()){int z=ord[s+1];if(T.par[z]!=y){// two at once; the halfway line must have few repeats: just try a random sample of gaps for y, all for z
       for(int k=0;k<6;k++){L r=ins(l,y,1+R()%mm);for(int g=1;g<=mm+1;g++){L u=ins(r,z,g);if(gr(T,u,-1,-1))lev[s+2].push_back(u);}}}
       else for(int k=0;k<6;k++){L r=ins(l,y,1+R()%mm);for(int g=1;g<=mm+1;g++){L u=ins(r,z,g);if(gr(T,u,-1,-1))lev[s+2].push_back(u);}}}}
    Q.clear();Q.shrink_to_fit();in[y]=1;auto&N=lev[s+1];sort(N.begin(),N.end());N.erase(unique(N.begin(),N.end()),N.end());shuffle(N.begin(),N.end(),R);if((int)N.size()>4*WD)N.resize(4*WD);
    vector<int>f,g;int kc=T.classes(in,f,g);vector<pair<int,int>>sc;for(size_t i=0;i<N.size();i++)sc.push_back({-serve(T,N[i],f,g,kc),(int)i});
    if(s+1==ord.size()){nc=kc;for(auto&p:sc){best=max(best,-p.first);if(-p.first==kc){hit=N[p.second];break;}}if(N.size())reach=1;}
    else if((int)N.size()>WD){sort(sc.begin(),sc.end());vector<L>K;for(int i=0;i<WD/2;i++)K.push_back(N[sc[i].second]);shuffle(sc.begin()+WD/2,sc.end(),R);for(int i=WD/2;i<WD;i++)K.push_back(N[sc[i].second]);N=K;}
    if(el()>SEC)dead=1;}
   if(ord.empty()){vector<char>al(n,1);nc=T.classes(al,lf,cl);if(serve(T,P[0],lf,cl,nc)==nc)hit=P[0];break;}}
  lock_guard<mutex>g(mx);printf("%s n=%d classes=%d best=%d rounds=%d %s %.1fs %s ",tag.c_str(),n,nc,best,rounds,hit.empty()?(reach?"UNDECIDED":"NOLINE"):"FOUND",el(),code.c_str());if(hit.empty())printf("-");else for(int v=0;v<n;v++)printf(v?",%d":"%d",hit[v]);puts("");fflush(stdout);}});for(auto&t:th)t.join();}
