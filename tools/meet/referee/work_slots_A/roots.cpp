// roots.cpp LIMIT < branches : for each rooted branch the slots that balance allows; LIMIT 0 = every "no" is a finished search,
// else a slot not settled within LIMIT search steps is listed as open. output: string f slots balance open
#include "slots.hpp"
int main(int c,char**v){ll L=c>1?atoll(v[1]):0;vector<string>B;string s;while(cin>>s)B.push_back(s);ll ex=0,op=0;
 #pragma omp parallel for schedule(dynamic,1) reduction(+:ex,op)
 for(size_t i=0;i<B.size();i++){Tree t=parse(B[i]);u32 b=Bal::masks(t)[0],g=0,o=0;Solver S;S.limit=0;S.init(t,0);int f=S.sz[0];S.onsol=[]{return true;};
  for(int p=0;p<(f+1)/2;p++)if(b>>p&1){bool yes=false,un=true;for(int tr=0;tr<12&&un;tr++){S.init(t,0);S.rng.seed(tr*77+p);S.rnd=tr<11;S.limit=tr<11?300<<tr:L;S.put(0,p);bool r=S.go();if(S.out)continue;un=false;yes=r;}
    if(yes)g|=1u<<p|1u<<(f-1-p);if(un)o|=1u<<p|1u<<(f-1-p);}
  if(g!=b)ex++;if(o)op++;
  if(g!=b){
  #pragma omp critical
  printf("%s %d %u %u %u\n",B[i].c_str(),f,g,b,o);}}
 fprintf(stderr,"branches %zu, not = balance %lld, of these open %lld\n",B.size(),ex,op);}
