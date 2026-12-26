// Cross-check of the negative at length 5: all rows on the substrings (length <= 5) of a word, by the older program's search
// (../work_younso/rows.cpp: nodes one by one from e, no step limit), then every parse of the word.
#define main old_main
#include "../work_younso/rows.cpp"
#undef main
int main(int c,char**v){ string w=v[1]; int K=atoi(v[2]); string A="0LPC"; int m=w.size(); map<string,array<unsigned,5>> R; vector<string> s;
  for(int i=0;i<m;i++) for(int l=1;l<=K&&i+l<=m;l++){string x=w.substr(i,l); if(!R.count(x)){R[x]={};s.push_back(x);}}
  #pragma omp parallel for schedule(dynamic)
  for(int i=(int)s.size()-1;i>=0;i--){vector<int> x; for(char ch:s[i]) x.push_back(A.find(ch)); T a=build(x,0,0),b=build(x,0,1),d=build(x,1,0),e=build(x,1,1); array<unsigned,5> r{};
    for(int q=0;q<4;q++){Ext g(a,0);r[q]=g.run(q);Ext h(b,1);r[q]|=h.run(q);} St g(d,0);r[4]=g.run();St h(e,1);r[4]|=h.run(); 
    #pragma omp critical
    R[s[i]]=r;}
  vector<unsigned> P{16}; unsigned U=0; long tr=0; for(auto&q:R) for(auto z:q.second) tr+=__builtin_popcount(z);
  for(int j=1;j<=m;j++){U=0; for(int l=1;l<=min(K,j);l++) for(int p=0;p<5;p++) if(P[j-l]>>p&1) U|=R[w.substr(j-l,l)][p]; P.push_back(U&15); printf("%s: ports {",w.substr(0,j).c_str()); for(int p=0;p<4;p++) if(U>>p&1) printf(" %d",p); printf(" }%s\n",U&16?" F":"");}
  printf("%s with blocks <= %d: %s (substrings %zu, transitions on them %ld)\n",w.c_str(),K,(U&17)?"accepted":"REJECTED",s.size(),tr); }
