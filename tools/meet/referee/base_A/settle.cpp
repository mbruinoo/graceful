// "LEFT word p q" on stdin: labelling by plain search, tested here from the definition (own test, not the one inside the search)
#include "../sum_A/word.h"
static bool test(const string&w,int p,int q,const Search&s){int L=w.size(),n=s.n;vector<pair<int,int>>E;int id=L;vector<int>col(n);for(int i=0;i<L;i++){col[i]=i%2;if(i)E.push_back({i-1,i});if(w[i]=='1'){col[id]=1-i%2;E.push_back({i,id++});}}
  if(id!=n||(int)E.size()!=n-1)return false;int A=count(col.begin(),col.end(),0);vector<int>f(n);for(int v=0;v<n;v++)f[v]=col[v]?n-1-s.pl[v]:s.pl[v]; // the usual numbers 0..n-1
  vector<int>g=f;sort(g.begin(),g.end());for(int i=0;i<n;i++)if(g[i]!=i)return false;set<int>D;for(auto&e:E)D.insert(abs(f[e.first]-f[e.second]));if((int)D.size()!=n-1||*D.begin()!=1||*D.rbegin()!=n-1)return false;
  for(int v=0;v<n;v++)if((col[v]==0)!=(f[v]<A))return false;return s.pl[0]==p&&s.pl[L-1]==q;}
int main(int c,char**v){ll lim=c>1?atoll(v[1]):20000;vector<tuple<string,int,int>>J;string m,w;int p,q;while(cin>>m>>w>>p>>q)J.push_back({w,p,q});ll a=0,b=0,o=0,bad=0;
  #pragma omp parallel for schedule(dynamic,1) reduction(+:a,b,o,bad)
  for(size_t i=0;i<J.size();i++){auto[x,P,Q]=J[i];Search s;s.init(x);int r=s.solve(x.size(),P,Q,lim);if(r==1){test(x,P,Q,s)?a++:bad++;}else{r?o++:b++;
    #pragma omp critical
    printf("%s %s %d %d\n",r?"OPEN":"IMPOSSIBLE",x.c_str(),P,Q);}}
  printf("demands %zu labelled and tested %lld, wrong %lld, impossible %lld, open %lld\n",J.size(),a,bad,b,o);}
