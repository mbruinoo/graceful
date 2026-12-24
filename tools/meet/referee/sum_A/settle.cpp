// lines "missing word p q" on stdin: direct search for each
#include "word.h"
int main(){vector<tuple<string,int,int>>v;string m,w;int p,q;while(cin>>m){if(m!="missing"){getline(cin,m);continue;}cin>>w>>p>>q;v.push_back({w,p,q});}
 ll a=0,b=0,o=0;
 #pragma omp parallel for schedule(dynamic,1) reduction(+:a,b,o)
 for(size_t i=0;i<v.size();i++){auto[w,p,q]=v[i];Search s;s.init(w);int r=s.solve(w.size(),p,q,200000);if(r==1&&!s.check())abort();if(r==1)a++;else{(r?o:b)++;
 #pragma omp critical
 printf("%s %s %d %d n=%d\n",r?"open":"impossible",w.c_str(),p,q,nodes(w));}}
 printf("met %lld impossible %lld open %lld\n",a,b,o);}
