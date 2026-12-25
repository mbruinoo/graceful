// one BN EMPTY : stdin "word v lf t"; is the pair reached, by which layout
#include "lay.h"
int main(int ac,char**av){ TB.build(); completeBlocks(getenv("CBN")?atoi(getenv("CBN")):14); if(getenv("EXN")) EXN=atoi(getenv("EXN")); int BN=atoi(av[1]); bool em=atoi(av[2]); int show=ac>3; vector<tuple<string,int,int,int>> q; string w; int v,lf,t; while(cin>>w>>v>>lf>>t) q.push_back({w,v,lf,t}); map<string,int> h; vector<string> o(q.size());
 #pragma omp parallel
 { Blocks B;
 #pragma omp for schedule(dynamic,1)
 for(size_t i=0;i<q.size();i++){ auto&[w,v,lf,t]=q[i]; Sol s; bool ok=direct(w,v,lf,t,B,BN,s,em); o[i]=ok?string(s.name)+(s.mir?"'":"")+" B="+to_string(s.cut[s.bi+1]-s.cut[s.bi])+" steps":"NONE";
   #pragma omp critical
   h[ok?s.name:"NONE"]++; } }
 if(getenv("NONE")) for(size_t i=0;i<q.size();i++) if(o[i]=="NONE") fprintf(stderr,"%s %d %d %d\n",get<0>(q[i]).c_str(),get<1>(q[i]),get<2>(q[i]),get<3>(q[i]));
 for(size_t i=0;show&&i<q.size();i++){ Word W(get<0>(q[i])); printf("n %d v %d lf %d t %d %s | %.40s\n",W.n(0,W.L),get<1>(q[i]),get<2>(q[i]),get<3>(q[i]),o[i].c_str(),get<0>(q[i]).c_str()); } printf("BN %d empty %d:",BN,em); for(auto&p:h) printf(" %s:%d",p.first.c_str(),p.second); puts(""); }
