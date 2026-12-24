// Own lead. "The last spine node takes every place q, everything else free", from A' and the same statement for smaller words: which q does no single cut give?
#include "walk.h"
static bool endOK(const string&w,int q){int A,B;sides(w,A,B);int L=w.size(),g=(L-1)&1,G=g?B:A,n=A+B;
  if(n>=18)for(int k:{0,1})for(int p:{k,A-1-k})if(form(p,q,A,G,n)&&allowed(w,p,q))return true;
  for(int c=1;c<L;c++){Pc x=mk(w.substr(0,c)),y=mk(w.substr(c));int P=x.S[x.last],U=y.S[0],e=q-x.S[g];if(x.n<18)continue; // x: its last node takes every place (assumed for smaller words)
    for(int d=0;d<min(P,U);d++){if(ok(y,d,e))return true;if(ok(y,U-1-d,q))return true;}}
  return false;}
int main(int c,char**v){int n0=atoi(v[1]),n1=atoi(v[2]);ll N=atoll(v[3]);TN=18;load();
  for(int kind=0;kind<3;kind++){ll D=0,M=0,ex=0;string e;int eq=0;
  #pragma omp parallel for schedule(dynamic,4) reduction(+:D,M,ex)
  for(ll i=0;i<N;i++){mt19937 g(i*11+kind);int n=n0+i%(n1-n0+1);string u;double a=(g()%100)/100.;int cut1=g()%n,cut2=g()%n,s0=g()%2;
    for(;;){u.clear();int r=n;while(r>0){int s=u.size(),m=n-r;bool o;if(kind==0)o=g()%1000<a*1000;else if(kind==1)o=((s&1)==((m<cut1)^s0));else o=((s&1)==((m<min(cut1,cut2)||m>max(cut1,cut2))^s0));if(kind&&g()%50==0)o=!o;if(r==1)o=true;if(o&&s>1&&u[s-1]=='0'&&u[s-2]=='0')o=false;u+=o?'0':'1';r-=o?1:2;}if(!r)break;}
    int A,B;sides(u,A,B);int G=((u.size()-1)&1)?B:A;int in=0;for(size_t j=1;j+1<u.size();j++)in+=u[j]=='0';
    for(int q=0;q<G;q++){if(!in&&u.back()=='1'&&u[0]=='0'){ex++;continue;}D++;if(!endOK(u,q)){M++;
      #pragma omp critical
      if(e.empty()){e=u;eq=q;}}}}
  const char*nm[]={"random","sides switch once","sides switch twice"};printf("%s: words %lld, %d..%d nodes, pairs %lld, not given by one cut %lld  e.g. %s q=%d\n",nm[kind],N,n0,n1,D,M,e.c_str(),eq);}}
