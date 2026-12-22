// exact [budget] [count] < NAMES : for each tree (parentheses, root = v; [ ] = leaf y that must come off alone) a complete search.  Prints NAME LINE slots | NAME NONE | NAME OPEN ; with count: NAME COUNT c
#include "solve.h"
#include <omp.h>
bool chkLine(const signed char*,const int*,int,int);
int main(int c,char**v){long bud=c>1?atol(v[1]):2000000000L;bool ct=c>2;std::vector<std::string>T;std::string s;while(std::getline(std::cin,s)){s=s.substr(0,s.find(' '));if(s.size())T.push_back(s);}
 #pragma omp parallel for schedule(dynamic,1)
 for(size_t i=0;i<T.size();i++){signed char L[34];int n=0,d=0,y=-1;for(char h:T[i]){if(h=='('||h=='['){if(h=='[')y=n;L[n++]=++d;}else d--;}
  Solver S;S.load(L,n,y);S.rng=i+77;int r=0;std::string o;if(ct){r=S.complete(bud,true);o=r<0?"OPEN":"COUNT "+std::to_string(S.cnt);}
  else{r=S.complete(bud);o=r<0?"OPEN":r?"LINE":"NONE "+std::to_string(bud-S.nodes);if(r==1){if(!chkLine(L,S.lab,n,y))o="WRONG";else for(int j=0;j<n;j++)o+=" "+std::to_string(S.lab[j]);}}
  #pragma omp critical
  {printf("%s %s\n",T[i].c_str(),o.c_str());fflush(stdout);}}
}
