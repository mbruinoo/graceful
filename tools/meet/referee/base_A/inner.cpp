// Own lead. An inner SPINE node v on every place t: layout X | M | Y with v the last node of M (M by A' or table), X and Y asked for one end only; and the mirror image.
#include "walk.h"
static bool endE(const Pc&x,bool atLast,int r){ // the cut-side end node on r, rest free
  if(x.n<=TN){if(atLast){for(int p=0;p<x.S[0];p++)if((*x.t)[p]>>r&1)return true;return false;}return (*x.t)[r]!=0;}
  if(x.fr)return true;const string&w=x.w;int L=w.size();for(int p=0;p<(atLast?x.S[0]:x.S[x.last]);p++)if(atLast?allowed(w,p,r):allowed(w,r,p))return true;(void)L;return false;}
static void half(const string&w,vector<vector<char>>&R){int L=w.size(),T[2];sides(w,T[0],T[1]);
  vector<int>c0(L+1),c1(L+1);for(int i=0;i<L;i++){c0[i+1]=c0[i]+((i&1)?0:1)+((i&1)&&w[i]=='1');c1[i+1]=c1[i]+((i&1)?1:0)+(!(i&1)&&w[i]=='1');}
  for(int s=0;s<L;s++){int sd=s&1;Pc Y;bool hy=s<L-1;if(hy)Y=mk(w.substr(s+1));int YR=hy?Y.S[1]:0; // Y starts on the other side: v's side is its side 1
    int NR=(sd?c1:c0)[s+1];
    auto close=[&](int r){ // v on r in N = steps 0..s
      if(!hy){R[s][r]=1;return;}int d=NR-1-r;if(!R[s][r]&&d<Y.S[0]&&endE(Y,false,d))R[s][r]=1;if(!R[s][r+YR]&&r<Y.S[0]&&endE(Y,false,Y.S[0]-1-r))R[s][r+YR]=1;};
    {Pc N=mk(w.substr(0,s+1));for(int r=0;r<NR;r++)if(endE(N,true,r))close(r);}
    for(int a=1;a<=s;a++){Pc M=mk(w.substr(a,s-a+1));Pc X=mk(w.substr(0,a));int Mv=M.S[M.last],Xv=(sd?X.S[1]:X.S[0]),Z=X.S[X.last];
      auto tr=[&](int f,int r){if(!ok(M,f,r))return;if(f<Z&&endE(X,true,Z-1-f))close(r+Xv);int q=M.S[0]-1-f;if(q<Z&&endE(X,true,q))close(r);};
      if(a==s){if(M.w.size()==1)tr(0,0);continue;}
      for(int r=0;r<Mv;r++)for(int f=0;f<M.S[0];f++)tr(f,r);}}}
int main(int c,char**v){int n0=atoi(v[1]),n1=atoi(v[2]);ll N=atoll(v[3]);load();const char*nm[]={"random","sides switch once","sides switch twice"};
  for(int kind=0;kind<3;kind++){ll D=0,M=0,near=0;string e;int es=0,et=0;
  #pragma omp parallel for schedule(dynamic,1) reduction(+:D,M,near)
  for(ll i=0;i<N;i++){mt19937 g(i*13+kind);int n=n0+i%(n1-n0+1);string u;double a=(g()%90)/100.+.05;int c1=g()%n,c2=g()%n,s0=g()%2;
    for(;;){u.clear();int r=n;while(r>0){int s=u.size(),m=n-r;bool o=kind==0?g()%1000<a*1000:((s&1)==((kind==1?m<c1:(m<min(c1,c2)||m>max(c1,c2)))^s0));if(kind&&g()%50==0)o=!o;if(r==1)o=true;if(o&&s>1&&u[s-1]=='0'&&u[s-2]=='0')o=false;u+=o?'0':'1';r-=o?1:2;}if(!r)break;}
    int L=u.size(),S[2];sides(u,S[0],S[1]);vector<vector<char>>R(L),Q(L);string b(u.rbegin(),u.rend());for(int s=0;s<L;s++){R[s].assign(S[s&1],0);Q[L-1-s].assign(S[s&1],0);}half(u,R);half(b,Q);
    for(int s=0;s<L;s++){int m=S[s&1];for(int t=0;t<m;t++){D++;if(R[s][t]||R[s][m-1-t]||Q[L-1-s][t]||Q[L-1-s][m-1-t])continue;M++;if(min(s,L-1-s)<4)near++;
      #pragma omp critical
      if(e.empty()){e=u;es=s+1;et=t;}}}}
  printf("%s: words %lld, %d..%d nodes, pairs (spine node, place) %lld, not reached %lld (within 4 steps of an end %lld) e.g. %s step %d place %d\n",nm[kind],N,n0,n1,D,M,near,e.c_str(),es,et);fflush(stdout);}}
