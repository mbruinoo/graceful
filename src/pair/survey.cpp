// survey.cpp : for every tree on stdin and every pair of nodes (r, u), which places t can r take while u stands at the
// outer end (place 0)?  Exact.  By inside-out the other end is the mirror image.
// Out: one line per class (r,u) up to symmetry:  name(rooted at r, u in [ ])  deg(r) f(r)  balance-mask  true-mask (hex)
#include "core.h"
#include <set>
int main(int argc,char**argv){ char buf[8192]; long long cap=argc>1?atoll(argv[1]):-1; while(scanf("%8191s",buf)==1){ Tree T=Tree::parse(buf); int n=T.n; map<string,int> id; vector<vector<int>> cl(n,vector<int>(n,-1)); vector<string> nm; vector<pair<int,int>> rep;
    for(int r=0;r<n;r++)for(int u=0;u<n;u++) if(u!=r){ string s=T.code(r,-1,u); auto it=id.find(s); if(it==id.end()){it=id.emplace(s,(int)nm.size()).first;nm.push_back(s);rep.push_back({r,u});} cl[r][u]=it->second; }
    int K=nm.size(); vector<unsigned long long> tru(K,0),bal(K,0),unk(K,0); Solver S(T,7); S.rnd=true; vector<int> pin(n,-1);
    auto cover=[&](){ for(int m=0;m<2;m++) for(int u=0;u<n;u++) if(S.pos[u]==(m?T.f(u)-1:0)) for(int r=0;r<n;r++) if(r!=u) tru[cl[r][u]]|=1ull<<(m?T.f(r)-1-S.pos[r]:S.pos[r]); };
    for(int rep_=0;rep_<6;rep_++) for(int u=0;u<n;u++){ pin.assign(n,-1); pin[u]=0; if(S.solve(pin,20000)==1) cover(); }
    for(int k=0;k<K;k++){ auto[r,u]=rep[k]; for(int t=0;t<T.f(r);t++){ pin.assign(n,-1); pin[u]=0; pin[r]=t; if(T.side[r]==T.side[u]&&t==0) continue; bool b=Bal::ok(T,pin); if(b) bal[k]|=1ull<<t; if(tru[k]>>t&1){ if(!b){puts("BALANCE WRONG");abort();} continue;} if(!b) continue; int x=S.solve(pin,cap); if(x==1) cover(); else if(x<0) unk[k]|=1ull<<t; } }
    for(int k=0;k<K;k++){ auto[r,u]=rep[k]; printf("%s %d %d %llx %llx",nm[k].c_str(),(int)T.ad[r].size(),T.f(r),bal[k],tru[k]); if(unk[k]) printf(" ?%llx",unk[k]); puts(""); } fflush(stdout); } }
