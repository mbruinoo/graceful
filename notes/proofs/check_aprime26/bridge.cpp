// The sizes between the plain listing and the hand part: section 5 again, with "every q >= 4" for the pieces of 17 to 38 nodes.
// bridge N1 T28 LO HI ; tau(m) = 4 for 17..38, mu(m) from 39 on (THR="39:6,40:6" changes single sizes)
#include "tab.h"
#include <set>
#include <mutex>
static int TAU[200]; static int tau(int m){ return m<17?999:TAU[m]; }
int main(int c,char**v){ int N1=atoi(v[1]),lo=atoi(v[3]),hi=atoi(v[4]); Tab T(N1,N1); FILE*in=fopen(v[2],"rb"); for(int n=1;n<=N1;n++){ T.alloc(n); if(fread(T.F[n].data(),4,T.F[n].size(),in)!=T.F[n].size()) return 1; }
  for(int m=17;m<200;m++) TAU[m]=m<=38?4:mu(m); if(getenv("THR")){ string s=getenv("THR"); size_t i=0; while(i<s.size()){ int a,b; sscanf(s.c_str()+i,"%d:%d",&a,&b); TAU[a]=b; i=s.find(',',i); if(i==string::npos) break; i++; } }
  for(int n=lo;n<=hi;n++){ long byhand=0,ex=0,bad=0,fam=0,famop=0; std::set<std::pair<int,int>> sz; std::set<string> badx; vector<std::pair<string,std::pair<int,int>>> todo; std::mutex mx;
    if(n<58) { printf("Case 2 needs 58 nodes\n"); return 1; }
    int qmax=(2*n+1)/3-1; auto put=[&](string w,int p,int q){ if(w.find("000")==string::npos&&nodes(w)==n&&allowed(w,p,q)){ std::lock_guard<std::mutex> g(mx); todo.push_back({w,{p,q}}); } };
    vector<string> tail0{"","0","00"}; auto shape=[&](int r,int u,vector<string>&out){ for(auto&a:tail0) for(auto&b:tail0){ int k=r-a.size()-b.size(); if(k<4||k%2) continue; string y=a+string(k/2,'1')+b; if((y[0]=='1')==(u==1)) out.push_back(y); } }; // the y that can fail to be free
    std::set<std::pair<int,std::pair<int,int>>> need; // (m, q, c): x of m nodes, too few d by the count alone
    for(int q=mu(n);q<=qmax;q++) for(int cc=0;cc<2;cc++) for(int m=1;m<=n-29;m++){ int g=q-cc; if(3*g>2*m+1||3*g<m-1) continue; if(m>=17&&q-cc-tau(m)-tau(n-m)>=2&&tau(n-m)+1<=(n-m-1+2)/3-2) byhand++; else { need.insert({m,{q,cc}}); sz.insert({m,q}); } }
    // the moves T1, F, T3 have x made of leafed steps: the whole word is written out when y is a shape, else y is free and x' is counted
    for(int q=mu(n);q<=qmax;q++){ 
      { int k=q-2,m=2*k+3,r=n-m; if(n-(2*k+1)>=29&&!(m>=17&&r>=17&&q-1-tau(m)-tau(r)>=2)) need.insert({2*k+1,{q,1}}); /* too few by count: this x is listed instead */ }
      { int k=q-1,m=2*k,r=n-m; if(n-(2*k+1)>=29&&!(m>=17&&r>=17&&q-1-tau(m)-tau(r)>=2)) need.insert({2*k+1,{q,0}}); }
      if((n-2*q+1)%2==0){ int j=(n-2*q+1)/2; if(2*j>=29){ put(string(q-1,'1')+"0"+string(j,'1'),1,q); fam++; } }           // F: searched
      for(auto&a:tail0) for(int k=q-2;k<=q;k++){ string x=a+string(k,'1'); int r=n-nodes(x); if(r<29||(r&1)) continue; Tree t(x); if(t.sz[(x.size()-1)&1]!=q) continue; for(int p=0;p<2;p++) put(x+string((r-2)/2,'1')+"00",p,q),fam++; } } // T3: searched
    // explicit x
    std::set<int> ms; for(auto&e:need) ms.insert(e.first); for(int m:ms){ if(m>N1-2){ printf("%d: x of %d nodes is not listed\n",n,m); bad++; continue; } }
    for(int m:ms) if(m<=N1-2) every(T,m,[&](Word&w){ int L=w.L; int zs=(L-1)&1; int Gx=zs?w.s1[L]:w.s0[L], Hx=m-Gx; (void)Hx; string xs;
      for(int cc=0;cc<2;cc++){ int q=Gx+cc; if(!need.count({m,{q,cc}})) continue; for(int u=cc?1:0;u<2;u++){ if(!u&&!w.can0()) continue; for(int p=0;p<2;p++){ int r=n-m; 
          // a cut into a listed piece X (its F) and a rest of R nodes asked for (cq, d): bit d set if d works for every free rest
          auto ds=[&](const u32*X,int P,int R,int cq)->u64{ if(cq<0||cq>1||R<17) return 0; u64 o=0; int Qmin=(R-1+2)/3; for(int d=tau(R);d<=Qmin-2&&d<P;d++) if(X[p]>>(P-1-d)&1) o|=1ull<<d; return o; };
          u64 d0=ds(T.at(m,w.ip[L]),Gx,r,cc); bool ok=d0!=0; 
          if(!ok) for(int k=L-1;k>=1&&!ok;k--){ int s=(k-1)&1,P=s?w.s1[k]:w.s0[k],g=zs?w.s1[k]:w.s0[k]; if(q-g>1) break; ok=ds(T.at(w.m[k],w.ip[k]),P,n-w.m[k],q-g)!=0; }
          if(!ok){ Word w2=w; w2.push(u); int P=(zs?w2.s0[L+1]:w2.s1[L+1]),g=zs?w2.s1[L+1]:w2.s0[L+1]; ok=ds(T.at(w2.n(),w2.ip[L+1]),P,n-w2.n(),q-g)!=0; }
          std::lock_guard<std::mutex> g(mx); ex++; if(!ok){ bad++; if(badx.size()<6) badx.insert(w.str()+"|"+char('0'+u)+" p="+char('0'+p)+" q="+std::to_string(q)); }
          vector<string> Y; shape(r,u,Y); for(auto&y:Y){ bool yes=false; string yr(y.rbegin(),y.rend()); for(int d=0;d<40&&!yes;d++) if(d0>>d&1) yes=allowed(yr,cc,d); // the rests that can fail to be free, one by one
            if(!yes){ string W=w.str()+y; if(W.find("000")==string::npos&&allowed(W,p,q)) todo.push_back({W,{p,q}}); } } } } } });
    // the words that are fully written out
    std::sort(todo.begin(),todo.end()); todo.erase(std::unique(todo.begin(),todo.end()),todo.end());
    #pragma omp parallel for schedule(dynamic) reduction(+:famop)
    for(size_t i=0;i<todo.size();i++){ Search S; S.rng+=i*101; if(!S.find(todo[i].first,todo[i].second.first,todo[i].second.second,3000,300)){ famop++; printf("OPEN %s %d %d\n",todo[i].first.c_str(),todo[i].second.first,todo[i].second.second); } }
    printf("%d nodes: sizes by count %ld; listed x (with p, q, next letter) %ld, OPEN %ld; whole words searched %zu, OPEN %ld\n",n,byhand,ex,bad,todo.size(),famop); for(auto&s:badx) printf("     %s\n",s.c_str()); fflush(stdout); } }
