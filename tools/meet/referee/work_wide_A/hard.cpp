// long search for single demands: stdin "D word node place k1 k2 ..."; prints a labelling (places of all nodes) for each one met
#include "core.h"
int main(int c,char**a){int secs=atoi(a[1]);struct Q{Word w;int v,t,k1,k2;};vector<Q> q;string line;while(getline(cin,line)){istringstream is(line);string d,s;int v,t,k,l;is>>d>>s>>v>>t>>k>>l;if(d=="D")q.push_back({parse(s),v,t,k,l});}int open=0;long mx=c>2?atol(a[2]):100000;
 #pragma omp parallel for schedule(dynamic,1)
 for(size_t i=0;i<q.size();i++){Tree T(q[i].w);Rng r(i*77+5);Search S(T,r);int S0=T.sz[0],SL=T.sz[(T.L-1)&1];S.allow[0]&=wishmask(S0,q[i].k1);S.allow[T.L-1]&=wishmask(SL,q[i].k2);auto t0=time(0);int res=-1;string out;long l=1000;int j=0;long tr=0;
  vector<int> A,B;for(int p=0;p<S0;p++)if(S.allow[0]>>p&1)A.push_back(p);for(int p=0;p<SL;p++)if(S.allow[T.L-1]>>p&1)B.push_back(p);
  while(res<0&&time(0)-t0<secs){tr++;vector<pair<int,int>> f={{q[i].v,q[i].t}};if(j%3==1&&q[i].v!=0)f.push_back({0,A[r.below(A.size())]});if(j%3==2&&q[i].v!=T.L-1)f.push_back({T.L-1,B[r.below(B.size())]});int z=S.run(f,l,true,[&](const int*p){if(!T.check(p))return false;out="";for(int x=0;x<T.n;x++)out+=to_string(p[x])+" ";return true;});if(z==1)res=1;else if(z==0&&f.size()==1)res=0;j++;if(j%64==0&&l<mx)l*=2;}
  #pragma omp critical
  {if(res!=1)open++;printf("%s %s %d %d %d %d tries %ld %s\n",res==1?"MET":res==0?"IMPOSSIBLE":"OPEN",str(q[i].w).c_str(),q[i].v,q[i].t,q[i].k1,q[i].k2,tr,out.c_str());fflush(stdout);}}
 printf("demands %zu not met %d\n",q.size(),open);}
