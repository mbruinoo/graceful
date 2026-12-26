// alpha-labelling of the whole lobster for each word on stdin: whole limit restarts
#include "solver.hpp"
int main(int c,char**v){ long lim=atol(v[1]);int rs=atoi(v[2]); vector<string> ws;string s;while(cin>>s)ws.push_back(s); int N=ws.size();
 #pragma omp parallel for schedule(dynamic,1)
 for(int i=0;i<N;i++){int e,t;Tree T=wordTree(ws[i],true,true,e,t);Solver S(T);int r=S.solve({},lim,rs); string o=ws[i]+" W - - "+to_string(r); if(r==1)for(int x:S.f)o+=" "+to_string(x);
  #pragma omp critical
  puts(o.c_str());} }
