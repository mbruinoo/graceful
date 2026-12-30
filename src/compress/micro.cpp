// Micro models for growing a tree leaf by leaf (the author's idea, 30 Dec 2026). g++ -O2 -fopenmp -o micro micro.cpp
// ./micro data TREES SIZE STATES SEED OUT [NET]  : states of the growing game with every move's 14 features and whether an exact solver can still finish after it
// ./micro play TREES NET                         : trees labelled per size, best move always, never undone, every start tried.   NET file: H then weights (H=0: 14; else H*(14+1), then H)
#define main breed_main
#include "breed.cpp"
#undef main
static float net(const P&p,const float*f){int H=p[1];const float*w=&p[2];float s=0;if(!H){for(int i=0;i<NF;i++)s+=w[i]*f[i];return s;}
  for(int h=0;h<H;h++){float a=w[h*(NF+1)+NF];for(int i=0;i<NF;i++)a+=w[h*(NF+1)+i]*f[i];s+=w[H*(NF+1)+h]*tanhf(a);}return s;}
struct St{const T*t;vector<int>x,dep;uint64_t un=1,ul=0;int k=1,last=-1,r;};
struct Mv{int q,v,y,l;float f[NF];};
static vector<Mv> moves(const St&s){const T&t=*s.t;int n=t.n,N=n-1,ml=N;while(s.ul>>ml&1)ml--;vector<Mv>M;for(int q=0;q<n;q++)if(s.x[q]>=0){int left=0;for(int v:t.g[q])left+=s.x[v]<0;if(left)for(int v:t.g[q])if(s.x[v]<0)for(int y=0;y<=N;y++)if(!(s.un>>y&1)){int l=abs(y-s.x[q]);if(s.ul>>l&1)continue;
  M.push_back({q,v,y,l,{float(l)/N,float(y)/N,abs(2*y-N)/float(N),float(t.g[v].size()),float(t.g[v].size()==1),float(t.sub[s.r][v])/n,float(s.dep[q]+1)/n,float(s.k)/n,t.cen[v],float(l==ml),float(q==s.last),float(y>s.x[q]),float(left),abs(2*s.x[q]-N)/float(N)}});}}return M;}
static St go(St s,const Mv&m){s.x[m.v]=m.y;s.un|=1ull<<m.y;s.ul|=1ull<<m.l;s.dep[m.v]=s.dep[m.q]+1;s.last=m.q;s.k++;return s;}
static bool win(vector<int>&x,const T&t,uint64_t un,uint64_t ul,int k,long&b){int n=t.n;if(k==n)return 1;if(--b<0)return 0;int bq=-1,bv=-1,c=1e9; // the free node with fewest numbers left
  for(int q=0;q<n;q++)if(x[q]>=0)for(int v:t.g[q])if(x[v]<0){int o=0;for(int y=0;y<n;y++)o+=!(un>>y&1)&&!(ul>>abs(y-x[q])&1);if(o<c){c=o;bq=q;bv=v;}}
  if(!c)return 0;for(int y=0;y<n;y++){int l=abs(y-x[bq]);if((un>>y&1)||(ul>>l&1))continue;x[bv]=y;bool w=win(x,t,un|1ull<<y,ul|1ull<<l,k+1,b);x[bv]=-1;if(w)return 1;}return 0;}
#ifndef MICRO_LIB
int main(int c,char**v){string mode=v[1];ifstream in(v[2]);string l;map<int,vector<T>>A;while(getline(in,l)){stringstream s(l);T t;s>>t.n;t.g.resize(t.n);int a,b;while(s>>a>>b){t.g[a].push_back(b);t.g[b].push_back(a);}
    t.sub.assign(t.n,vector<int>(t.n));for(int r=0;r<t.n;r++)subf(t,r,r,-1);for(int r=0;r<t.n;r++){int d=0;for(int w=0;w<t.n;w++)if(w!=r)d+=t.sub[r][w];t.cen.push_back(float(t.n-1)/d);}A[t.n].push_back(t);}
  auto load=[&](const char*f){P p{-1};ifstream g(f);float z;while(g>>z)p.push_back(z);return p;};
  if(mode=="play"){P p=load(v[3]);for(auto&[n,q]:A){int k=0;
    #pragma omp parallel for reduction(+:k) schedule(dynamic)
    for(size_t i=0;i<q.size();i++){bool ok=0;for(int r=0;r<n&&!ok;r++){St s;s.t=&q[i];s.x.assign(n,-1);s.dep.assign(n,0);s.r=r;s.x[r]=0;while(s.k<n){auto M=moves(s);if(M.empty())break;int b=0;float bs=-1e30;for(size_t j=0;j<M.size();j++){float e=net(p,M[j].f);if(e>bs)bs=e,b=j;}s=go(s,M[b]);}ok=s.k==n;}k+=ok;}
    printf(" %d:%d/%zu",n,k,q.size());}puts("");return 0;}
  int n=atoi(v[3]),S=atoi(v[4]);auto&q=A[n];P p;if(c>7)p=load(v[7]);ofstream o(v[6]);atomic<int>done{0},cut{0};
  #pragma omp parallel
  {R g(atoi(v[5])*100+omp_get_thread_num());while(done<S){St s;s.t=&q[g()%q.size()];s.r=g()%n;s.x.assign(n,-1);s.dep.assign(n,0);s.x[s.r]=0;
    while(s.k<n-1&&done<S){auto M=moves(s);vector<int>W;int bad=0;string buf;for(size_t j=0;j<M.size();j++){St z=go(s,M[j]);long b=200000;bool w=win(z.x,*z.t,z.un,z.ul,z.k,b);if(b<0){bad=1;break;}if(w)W.push_back(j);}
      if(bad){cut++;break;}if(W.empty())break;
      if(W.size()<M.size()){stringstream u;u<<M.size();for(size_t j=0,h=0;j<M.size();j++){bool w=h<W.size()&&W[h]==(int)j;h+=w;u<<' '<<w;for(float f:M[j].f)u<<' '<<f;}
        #pragma omp critical
        o<<u.str()<<'\n';
        done++;}
      int pick=W[g()%W.size()];if(p.size()&&g()%4){float bs=-1e30;for(int j:W){float e=net(p,M[j].f);if(e>bs)bs=e,pick=j;}}s=go(s,M[pick]);}}}
  fprintf(stderr,"states %d, given up %d\n",(int)done,(int)cut);}
#endif
