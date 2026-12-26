// all rows for the words on stdin. Line: word kind a b result f0 f1 ... ; kind E (both ends open), S (left cap), F (right cap), W (both caps)
#include "solver.hpp"
int main(int c,char**v){ long lim=atol(v[1]); int rs=atoi(v[2]); vector<string> ws; string s; while(cin>>s)ws.push_back(s); int N=ws.size(); vector<string> out(N);
 #pragma omp parallel for schedule(dynamic,1)
 for(int i=0;i<N;i++){ const string&w=ws[i];
  for(char k:string("ESFW")){ bool lc=k=='S'||k=='W',rc=k=='F'||k=='W'; int e,t; Tree T=wordTree(w,lc,rc,e,t); Solver S(T);
   for(int a=0;a<(lc?1:4);a++)for(int b=0;b<(rc?1:4);b++){ vector<pair<int,int>> p; if(!lc)p.push_back({e,a}); if(!rc)p.push_back({t,S.cnt[T.side[t]]-1-b});
     int r=S.solve(p,lim,rs); if(r==0)continue; out[i]+=w+" "+k+" "+(lc?"-":to_string(a))+" "+(rc?"-":to_string(b))+" "+to_string(r); if(r==1)for(int x:S.f)out[i]+=" "+to_string(x); out[i]+="\n"; } } }
 for(auto&o:out)fputs(o.c_str(),stdout); }
