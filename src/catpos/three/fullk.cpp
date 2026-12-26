#include "rooms.cpp"
// fullk KM TOP < instances ("x t curve b s b s ..."): best layouts over every signature with KM pieces
int main(int ac,char**av){ int k=atoi(av[1]),top=atoi(av[2]); if(getenv("MU"))MU=atof(getenv("MU")); enumerate(); string ln; while(getline(cin,ln)){ stringstream ss(ln); Inst I; ss>>I.xv>>I.t; I.C.m={0};I.C.r={0}; D b,s; while(ss>>b>>s){ I.C.r.push_back(I.C.r.back()+(b-I.C.m.back())*s); I.C.m.push_back(b);} I.Rt=I.C.r.back();
  vector<D> v(all[k].size()); 
  #pragma omp parallel for schedule(dynamic,256)
  for(size_t i=0;i<v.size();i++){ D c[6]; v[i]=room(all[k][i],I,c,k==3?12:40); if(v[i]>-0.015) v[i]=room(all[k][i],I,c); }
  vector<int> id(v.size()); iota(id.begin(),id.end(),0); partial_sort(id.begin(),id.begin()+top,id.end(),[&](int a,int b){return v[a]>v[b];}); printf("# "); show(I); puts(""); for(int i=0;i<top;i++){ D c[6]; room(all[k][id[i]],I,c); printf("%.4f %d %s cuts",v[id[i]],id[i],name(all[k][id[i]]).c_str()); for(int j=0;j<=k;j++) printf(" %.3f",c[j]); puts(""); } fflush(stdout);} }
