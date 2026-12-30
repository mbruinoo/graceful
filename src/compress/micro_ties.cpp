// Play a micro model with ties settled at random. g++ -O2 -fopenmp -o micro_ties micro_ties.cpp ; ./micro_ties TREES NET TRIES
// One try = random start node, always a best-scoring move (ties: scores within 1e-5, drawn at random), never undone. Prints per size the chance of one try and trees labelled.
#define MICRO_LIB
#include "micro.cpp"
int main(int c,char**v){ifstream in(v[1]);string l;vector<T>A;while(getline(in,l)){stringstream s(l);T t;s>>t.n;t.g.resize(t.n);int a,b;while(s>>a>>b){t.g[a].push_back(b);t.g[b].push_back(a);}
    t.sub.assign(t.n,vector<int>(t.n));for(int r=0;r<t.n;r++)subf(t,r,r,-1);for(int r=0;r<t.n;r++){int d=0;for(int w=0;w<t.n;w++)if(w!=r)d+=t.sub[r][w];t.cen.push_back(float(t.n-1)/d);}A.push_back(t);}
  P p{-1};ifstream g(v[2]);float z;while(g>>z)p.push_back(z);int K=atoi(v[3]);double pr=0;int lab=0;
  #pragma omp parallel for reduction(+:pr,lab) schedule(dynamic)
  for(size_t i=0;i<A.size();i++){R r(i*7+1);int n=A[i].n,w=0;for(int k=0;k<K;k++){St s;s.t=&A[i];s.x.assign(n,-1);s.dep.assign(n,0);s.r=r()%n;s.x[s.r]=0;
        while(s.k<n){auto M=moves(s);if(M.empty())break;float bs=-1e30;int cnt=0,b=0;for(size_t j=0;j<M.size();j++){float e=net(p,M[j].f);if(e>bs+1e-5)bs=e,b=j,cnt=1;else if(e>bs-1e-5&&r()%++cnt==0)b=j;}s=go(s,M[b]);}w+=s.k==n;}
    pr+=double(w)/K;lab+=w>0;}
  printf("%d %.4f %d %zu\n",A[0].n,pr/A.size(),lab,A.size());}
