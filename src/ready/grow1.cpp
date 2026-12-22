// Run 9: growing lines. usage: grow1 nmin nmax (nodes of T')  -> for every row the best kinds of lines: tree T' in brackets, p = [..],
// every leafy node other than v, p carries the size (1..4, or 9 = none) of its smallest clean set of own leaves, y alone all the time. Leaves are not printed, only their number.
// code of a node: ( leaves : clean size  children )
#include "lines.h"
struct Ln{int s[18],e[18];};  // T with N+1 arcs: start,end by length
int main(int c,char**v){int a=atoi(v[1]),b=atoi(v[2]);for(int n=a;n<=b;n++){int N=n-1,T=omp_get_max_threads();vector<unordered_map<u64,pair<string,set<string>>>> P(T);
 #pragma omp parallel for schedule(static,1)
 for(int id=0;id<T;id++){Tree t;Enum e;e.N=N;e.mindeg=3;auto&Q=P[id];unordered_set<u64> seen;e.f=[&](const Line&L){
   int cov[18]={0},mn[18];for(int g=0;g<18;g++)mn[g]=99;for(int l=N;l>=1;l--)for(int g=L.a[l]+1;g<=L.a[l]+l;g++){cov[g]++;mn[g]=l;}
   bool bt=false;int M=N+1;
   for(int g=1;g<=N;g++){int k=cov[g];if(mn[g]!=N-k+1)continue;int d=N+1-k;for(int sd=0;sd<2;sd++){int p=sd?g+N-k:g-d;if(p<=0||p>N)continue;if(!bt){build(L,N,t);bt=true;}if(t.adj[p].size()<2)continue;
     // T: y on slot g, everything from g on moves up
     int st[18];for(int l=1;l<=N;l++){int x=L.a[l],y=x+l;x+=x>=g;y+=y>=g;st[y-x]=x;}int pp=p+(p>=g);st[d]=min(pp,g);auto up=[&](int x){return x+(x>=g);};
     int cs[18]={0},lc[18]={0};
     for(int w=1;w<=N;w++){vector<int> lf;for(int q:t.adj[w])if(t.adj[q].size()==1)lf.push_back(up(q));lc[w]=lf.size();if(lf.empty()||w==p)continue;int W=up(w),m=lf.size(),best=9;
        // clean set D: for each bracket l, number of D passed over = number of D's lengths shorter than l
        for(int msk=1;msk<(1<<m);msk++){int z=__builtin_popcount(msk);if(z>=best||z>4)continue;bool ok=true;for(int l=1;l<=M&&ok;l++){int c1=0,r=0;for(int i=0;i<m;i++)if(msk>>i&1){int x=lf[i];c1+=st[l]<x&&x<st[l]+l;r+=abs(x-W)<l;}ok=c1==r;}if(ok)best=z;}
        cs[w]=best;}
     for(int q:t.adj[0])lc[0]+=t.adj[q].size()==1;
     function<u64(int,int)> H=[&](int x,int par){u64 s=(x==p?77:x==0?55:11)+lc[x]*1000003ULL+cs[x]*7919ULL*65537;for(int q:t.adj[x])if(q!=par&&t.adj[q].size()>1)s+=mix(H(q,x)*3+5);return mix(s);};
     u64 h=H(0,-1);if(!seen.insert(h).second)continue;
     function<string(int,int,bool)> C=[&](int x,int par,bool ann){vector<string> r;for(int q:t.adj[x])if(q!=par&&t.adj[q].size()>1)r.push_back(C(q,x,ann));sort(r.begin(),r.end());string s=x==p?"[":"(";s+=to_string(lc[x]);if(ann&&x&&x!=p&&lc[x])s+=":"+to_string(cs[x]);for(auto&q:r)s+=q;return s+(x==p?"]":")");};
     auto&r=Q[hsh(t,0,-1,p)];if(r.first.empty())r.first=C(0,-1,false);r.second.insert(C(0,-1,true));}}};e.run(0,id,T);}
 unordered_map<u64,pair<string,set<string>>> A;for(auto&Q:P)for(auto&k:Q){auto&r=A[k.first];r.first=k.second.first;r.second.insert(k.second.second.begin(),k.second.second.end());}
 long g1=0,g2=0,g4=0;for(auto&k:A){bool x1=false,x2=false,x4=false;for(auto&s:k.second.second){int m=0;for(size_t i=0;i+1<s.size();i++)if(s[i]==':')m=max(m,s[i+1]-'0');x1|=m<=1;x2|=m<=2;x4|=m<=4;}g1+=x1;g2+=x2;g4+=x4;}
 fprintf(stderr,"n=%d rows %zu: growing with clean sets of size 1: %ld, at most 2: %ld, at most 4: %ld\n",n,A.size(),g1,g2,g4);
 for(auto&k:A)for(auto&s:k.second.second)printf("%s\n",s.c_str());fflush(stdout);}}
