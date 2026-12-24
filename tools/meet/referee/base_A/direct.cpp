// The reduction tested directly. all n0 n1: every word of n nodes, every allowed demand: is there a cut (tested on the full word)?
// The ones without must be exactly those small.cpp lists. rnd n0 n1 N: random full words, with short, middle and leafed-heavy endings.
#include "walk.h"
int main(int c,char**v){string m=v[1];int n0=atoi(v[2]),n1=atoi(v[3]);ll N=c>4?atoll(v[4]):0;load();
  if(m=="all")for(int n=n0;n<=n1;n++){vector<string>P;string w;function<void(int)>g=[&](int r){if(!r||n-r>=14){P.push_back(w);return;}if(r>=2){w+='1';g(r-2);w.pop_back();}if(!(w.size()>1&&w.substr(w.size()-2)=="00")){w+='0';g(r-1);w.pop_back();}};g(n);
    ll W=0,D=0,X=0,L=0;
    #pragma omp parallel for schedule(dynamic,1) reduction(+:W,D,X,L)
    for(size_t i=0;i<P.size();i++){string u=P[i];function<void(int)>h=[&](int r){if(!r){W++;int A,B;sides(u,A,B);int g=(u.size()-1)&1,T=g?B:A;
          vector<pair<Pc,Pc>>C;for(size_t k=1;k<u.size();k++)C.push_back({mk(u.substr(0,k)),mk(u.substr(k))});
          for(int p:{0,1})for(int q=mu(n);q<T;q++){if(!allowed(u,p,q)){X++;continue;}D++;bool o=false;for(auto&z:C)if(cutWorks(z.first,&z.second,A,B,g,p,q)){o=true;break;}
            if(!o){L++;
              #pragma omp critical
              printf("LEFT %s %d %d\n",u.c_str(),p,q);}}return;}
        if(r>=2){u+='1';h(r-2);u.pop_back();}if(!(u.size()>1&&u.substr(u.size()-2)=="00")){u+='0';h(r-1);u.pop_back();}};h(n-nodes(u));}
    fprintf(stderr,"n=%d words=%lld allowed demands=%lld excluded=%lld without a cut=%lld\n",n,W,D,X,L);}
  else{ll D=0,L=0;
    #pragma omp parallel for schedule(dynamic,16) reduction(+:D,L)
    for(ll i=0;i<N;i++){mt19937 g(i*7+3);int n=n0+i%(n1-n0+1);string u;
      for(;;){u.clear();int r=n;double a=(g()%100)/100.,b=(g()%100)/100.;int seg=0;double z=a;while(r>0){if(seg--<=0){seg=g()%30;int k=g()%4;z=k==0?0:k==1?a:k==2?b:-1;}int s=u.size();bool o=z<0?(s&1):(g()%1000<z*1000);if(o&&s>1&&u[s-1]=='0'&&u[s-2]=='0')o=false;u+=o?'0':'1';r-=o?1:2;}if(!r)break;}
      int A,B;sides(u,A,B);int G=(u.size()-1)&1,T=G?B:A;if(mu(n)>=T)continue;
      for(int t=0;t<12;t++){int p=g()%2,q=t<3?mu(n)+t:t<6?T-1-(t-3):mu(n)+g()%(T-mu(n));if(q<mu(n)||q>=T||!allowed(u,p,q))continue;D++;if(!anyCut(u,p,q)){L++;
        #pragma omp critical
        printf("LEFT %s %d %d\n",u.c_str(),p,q);}}}
    fprintf(stderr,"random %lld words, %d..%d nodes: demands %lld without a cut %lld\n",N,n0,n1,D,L);}}
