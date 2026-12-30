// independent check: alpha-labelling = places 0.. on each colour side with all edge sums distinct. Min-conflict local search.
#include <bits/stdc++.h>
using namespace std;
// letters -> branch at a spine node, as parent lists (-1 = spine node)
static vector<int> br(char c){ switch(c){case 'd':return{-1,0,1};case 'g':return{-1,0,0,2};case 'i':return{-1,0,1,0,3};case 'j':return{-1,0,1,0,3,3};
 case 'a':return{-1};case 'c':return{-1,0,0};} exit(9);}
struct T{int n=0;vector<pair<int,int>>E;vector<int>col;int first,last;
 T(const string&w){int prev=-1;for(char c:w){int s=n++;col.push_back(prev<0?0:!col[prev]);if(prev>=0)E.push_back({prev,s});else first=s;prev=s;auto b=br(c);vector<int>id;for(int p:b){int par=p<0?s:id[p];id.push_back(n);col.push_back(!col[par]);E.push_back({par,n});n++;}}last=prev;}};
static mt19937 R(12345);
static bool solve(const T&t,int p,int q,long iters,int restarts){int N[2]={0,0};for(int c:t.col)N[c]++;int cf=t.col[t.first],cl=t.col[t.last];
 if(p>=N[cf]||q>=N[cl]||p<0||q<0)return false;if(cf==cl&&p==q&&t.first!=t.last)return false;
 vector<vector<int>>adj(t.n);for(auto&e:t.E){adj[e.first].push_back(e.second);adj[e.second].push_back(e.first);}
 vector<int>side[2];for(int v=0;v<t.n;v++)if(v!=t.first&&v!=t.last)side[t.col[v]].push_back(v);
 for(int rs=0;rs<restarts;rs++){vector<int>f(t.n),cnt(2*t.n,0);
  for(int c=0;c<2;c++){vector<int>pl;for(int z=0;z<N[c];z++)if(!(c==cf&&z==p)&&!(c==cl&&z==q))pl.push_back(z);shuffle(pl.begin(),pl.end(),R);for(size_t i=0;i<pl.size();i++)f[side[c][i]]=pl[i];}
  f[t.first]=p;f[t.last]=q;int bad=0;for(auto&e:t.E){if(cnt[f[e.first]+f[e.second]]++)bad++;}
  vector<long>tabu(t.n,0);vector<int>w(2*t.n,1);
  auto swapd=[&](int a,int b,bool keep){double d=0;int touched[16],nt=0;
    auto rem=[&](int s){if(--cnt[s]>0)d-=w[s];};auto add=[&](int s){if(cnt[s]++>0)d+=w[s];};
    int fa=f[a],fb=f[b];for(int u:adj[a])rem(fa+f[u]);for(int u:adj[b])rem(fb+f[u]);swap(f[a],f[b]);for(int u:adj[a])add(f[a]+f[u]);for(int u:adj[b])add(f[b]+f[u]);
    if(!keep){for(int u:adj[a])cnt[f[a]+f[u]]--;for(int u:adj[b])cnt[f[b]+f[u]]--;swap(f[a],f[b]);for(int u:adj[a])cnt[f[a]+f[u]]++;for(int u:adj[b])cnt[f[b]+f[u]]++;}return d;};
  for(long it=0;it<iters;it++){
    bad=0;for(int s=0;s<2*t.n;s++)if(cnt[s]>1)bad+=cnt[s]-1;if(!bad){ // verify from definition
      vector<int>seen(t.n,0);set<pair<int,int>>used;for(int v=0;v<t.n;v++)assert(used.insert({t.col[v],f[v]}).second&&f[v]<N[t.col[v]]);
      set<int>S;for(auto&e:t.E){assert(t.col[e.first]!=t.col[e.second]);S.insert(f[e.first]+f[e.second]);}assert((int)S.size()==t.n-1&&*S.begin()==0&&*S.rbegin()==t.n-2);assert(f[t.first]==p&&f[t.last]==q);return true;}
    double best=1e18;int ba=-1,bb=-1,nb=0;
    for(int c=0;c<2;c++){auto&V=side[c];for(size_t i=0;i<V.size();i++)for(size_t j=i+1;j<V.size();j++){int a=V[i],b=V[j];if(tabu[a]>it&&tabu[b]>it)continue;double d=swapd(a,b,false);
        if(d<best){best=d;ba=a;bb=b;nb=1;}else if(d==best&&R()%++nb==0){ba=a;bb=b;}}}
    if(ba<0)continue;if(best>=0)for(int s=0;s<2*t.n;s++)if(cnt[s]>1)w[s]++;
    swapd(ba,bb,true);tabu[ba]=it+2+R()%6;tabu[bb]=it+2+R()%6;}
 }
 return false;}
static int wt(char c){return 1+br(c).size();}
int main(int argc,char**argv){string mode=argv[1];
 if(mode=="one"){T t(argv[2]);bool ok=solve(t,atoi(argv[3]),atoi(argv[4]),argc>5?atol(argv[5]):20000,argc>6?atoi(argv[6]):20);printf("%s %s %s n=%d: %s\n",argv[2],argv[3],argv[4],t.n,ok?"FOUND":"none found");return 0;}
 if(mode=="sides"){int lo=1e9;function<void(string,int)>go=[&](string w,int n){if(n>=22){T t(w);int N[2]={0,0};for(int c:t.col)N[c]++;lo=min(lo,min(N[0],N[1]));return;}for(char c:string("dgij"))go(w+c,n+wt(c));};go("",0);printf("smallest side over minimal words n>=22: %d\n",lo);return 0;}
 if(mode=="all"){int lo=atoi(argv[2]),hi=atoi(argv[3]),P=atoi(argv[4]),K=atoi(argv[5]);vector<string>W;function<void(string,int)>go=[&](string w,int n){if(n>=lo&&n<=hi)W.push_back(w);for(char c:string("dgij"))if(n+wt(c)<=hi)go(w+c,n+wt(c));};go("",0);
   long ok=0,miss=0;time_t t0=time(0);for(size_t i=K;i<W.size();i+=P){string w=W[i];string r(w.rbegin(),w.rend());T t(w);int N[2]={0,0};for(int c:t.col)N[c]++;int A=N[t.col[t.first]],B=N[t.col[t.last]];
     for(int p=0;p<A;p++)for(int q=0;q<B;q++){if(min(p,q)>4)continue;if(min(p,q)==0&&max(p,q)<5)continue;if(t.col[t.first]==t.col[t.last]&&p==q)continue;
       if(solve(t,p,q,3000,3)||solve(t,p,q,20000,30))ok++;else{miss++;printf("MISS %s %d %d n=%d\n",w.c_str(),p,q,t.n);fflush(stdout);}}
     if(i%(P*20)==K){fprintf(stderr,"%zu/%zu ok %ld miss %ld %lds\n",i,W.size(),ok,miss,(long)(time(0)-t0));}}
   printf("done %d..%d: %zu words, built %ld missed %ld %lds\n",lo,hi,W.size(),ok,miss,(long)(time(0)-t0));return 0;}
 if(mode=="rand"){int cnt=atoi(argv[2]),lo=atoi(argv[3]),hi=atoi(argv[4]);R.seed(atoi(argv[5]));long ok=0,miss=0;for(int k=0;k<cnt;k++){int target=lo+R()%(hi-lo+1);string w;int n=0;string al="dgij";int style=R()%4;char a=al[R()%4],b=al[R()%4];
     while(n<target){char c=style==0?al[R()%4]:style==1?a:style==2?((w.size()&1)?a:b):(R()%5?a:b);w+=c;n+=wt(c);}
     T t(w);int N[2]={0,0};for(int c:t.col)N[c]++;int A=N[t.col[t.first]],B=N[t.col[t.last]];int p,q;while(1){p=R()%5;int m=R()%3;q=m==0?R()%10:m==1?B-1-R()%3:R()%B;if(R()&1)swap(p,q);if(p<A&&q<B&&min(p,q)<=4&&!(min(p,q)==0&&max(p,q)<5)&&!(t.col[t.first]==t.col[t.last]&&p==q))break;}
     if(solve(t,p,q,30000,30))ok++;else{miss++;printf("MISS %s %d %d n=%d\n",w.c_str(),p,q,t.n);}fflush(stdout);}
   printf("rand %d..%d: found %ld missed %ld\n",lo,hi,ok,miss);}
}
