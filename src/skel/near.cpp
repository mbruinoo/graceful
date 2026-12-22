// near KMAX KEEP CAP : stdin tasks "J KEEPY ADDV TARGETCODE ; line of T below" ; for each task the least k <= KMAX for which J new leaves with exactly k old arcs re-placed give a line of the target ready at p.
// KEEPY=1: y stays as a leaf of p.  ADDV: leaves put on v first (longest arcs).  Output "task k count" and up to KEEP lines "= line"; k=9: none; k=8: search cut off at CAP.
#include "mv.h"
int main(int c,char**v){int KM=atoi(v[1]),KEEP=atoi(v[2]);long CAP=atol(v[3]);bool AK=getenv("ALLK");vector<string> q;string l;while(getline(cin,l))if(l.size())q.push_back(l);vector<string> out(q.size());
 #pragma omp parallel for schedule(dynamic,1)
 for(size_t i=0;i<q.size();i++){stringstream ss(q[i]);int J,ky,av;string tc,t;ss>>J>>ky>>av>>tc>>t;string r;getline(ss,r);r=r.substr(1);Tgt T;string cd;Arr a;int n;if(!T.parse(tc)||!readT(r,a,n,ky,cd)){out[i]=to_string(i)+" bad\n";continue;}while(av--){n++;a.push_back(0);}
  if(n+J!=T.N){out[i]=to_string(i)+" size "+to_string(n)+" "+to_string(T.N)+"\n";continue;}string res;int ans=9,cnt=0,c0=0;G g;set<Arr> seen;
  for(int k=0;k<=KM&&(ans==9||AK);k++){Stepper S(T,[&](const Arr&b,int p){if(!seen.insert(b).second)return false;cnt++;res+="= "+fmt(b,T,p,g)+"\n";return cnt-c0>=KEEP;},CAP);S.step(a,n,J,k);if(cnt>c0){ans=min(ans,k);}else if(S.work>S.cap&&ans==9){ans=8;}c0=cnt;}
  out[i]=to_string(i)+" "+to_string(ans)+" "+to_string(cnt)+"\n"+res;}
 for(auto&o:out)cout<<o;}
