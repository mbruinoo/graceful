// control: whole labellings by following the proof. A random word of the class with n0..n1 nodes, a random node, place and wishes (allowed):
// take a cut that meets U1-U5, ask y with v on t-R_x (or everything inside out), read off the place d of the joining node, ask x for depth d.
// Pieces up to 40 nodes by search, and pieces up to 64 nodes too when no cut works out. The result is tested on the whole tree from the definition: every place once, every sum 0..n-2 once
// (counted in arrays, no masks), v on its place, both wishes. usage: build n0 n1 count seed
#include "lem1.h"
struct B{ std::mt19937_64 g; long depthmax=0; B(u64 s):g(s){}
  static Lab revL(const Word&w,const Lab&p){ Lab q(2*w.L); for(int s=0;s<w.L;s++){ q[2*s]=p[2*(w.L-1-s)]; q[2*s+1]=p[2*(w.L-1-s)+1]; } return q; }
  static Lab inv(const Word&w,const Lab&p){ Lab q=p; for(int v=0;v<2*w.L;v++) if(p[v]>=0) q[v]=w.m[sideOf(v)]-1-p[v]; return q; }
  bool solve(const Word&w,int v,int t,int k1,int k2,Lab&out,int dep){ int L=w.L,s=v>>1; if(s==0)k1=4; if(s==L-1)k2=4; if(!allowedD(w,v,t,k1,k2)) return false; int me=w.m[(L-1)&1],m0=w.m[0];
    if(w.n<=40){ Search S(g()); S.init(w); if(S.find(v,t,wishMask(k1,m0),wishMask(k2,me),40,200)||S.find(v,t,wishMask(k1,m0),wishMask(k2,me),400,3000)){ out=S.p; return true; } return false; }
    if(dep>8) return false; Vec ra(w.a.rbegin(),w.a.rend()); std::vector<int> cs; for(int c=1;c<L;c++) cs.push_back(c); std::stable_sort(cs.begin(),cs.end(),[&](int a,int b){ return abs(2*a-L)<abs(2*b-L); }); int tries=0;
    for(int c:cs) if(cutUsable(w.a,ra,v,c)){ Word a=w.sub(0,c),b=w.sub(c,L); if(std::min(a.n,b.n)<24||std::min({a.m[0],a.m[1],b.m[0],b.m[1]})<7) continue; if(tries++>6) break;
        bool mir=(v>>1)<c; Word W=mir?w.rev():w; int V=mir?2*(L-1-s)+(v&1):v,C=mir?L-c:c,K1=mir?k2:k1,K2=mir?k1:k2; Word x=W.sub(0,C),y=W.sub(C,L); int R=sideOf(V),vy=V-2*C; int Rx=x.m[R],Ry=y.m[(R+C)&1];
        for(int in=0;in<2;in++){ int T=in?Rx+Ry-1-t:t; if(T<Rx) continue; int q1=in?flipWish(K1,W.m[0]):K1,q2=in?flipWish(K2,W.m[(L-1)&1]):K2; int fs=(L-1)&1,sh=x.m[fs]; int j2=q2==4?4:(q2&2)+(((q2&1)+sh)&1); // parity in y; half kept
          for(int pi=0;pi<2;pi++){ Lab py,px; if(!solve(y,vy,T-Rx,2+pi,j2,py,dep+1)) continue; int d=py[0],zs=(C-1)&1,P=x.m[zs]; if(d>P-1) continue; if(!solve(x,2*(C-1),P-1-d,q1,4,px,dep+1)) continue;
            Lab p(2*L,-1); for(int u=0;u<2*C;u++) p[u]=px[u]; for(int u=0;u<2*y.L;u++) if(py[u]>=0) p[u+2*C]=py[u]+x.m[(sideOf(u)+C)&1]; if(in) p=inv(W,p); if(mir) p=revL(W,p); 
            REQ(checkLab(w,p)&&p[v]==t); if(!((k1==4||wishOK(k1,p[0],m0))&&(k2==4||wishOK(k2,p[2*(L-1)],me)))) continue; out=p; return true; } } }
    if(w.n<=64){ Search S(g()); S.init(w); if(S.find(v,t,wishMask(k1,m0),wishMask(k2,me),200,1000)||S.find(v,t,wishMask(k1,m0),wishMask(k2,me),200,20000)){ out=S.p; return true; } }
    return false; } };
int main(int c,char**v){ int n0=atoi(v[1]),n1=atoi(v[2]); long N=atol(v[3]); u64 seed=atoll(v[4]); long ok=0,fail=0,tot=0; double t0=omp_get_wtime(); int mx=0;
  #pragma omp parallel for schedule(dynamic,4) reduction(+:ok,fail,tot) reduction(max:mx)
  for(long i=0;i<N;i++){ B b(seed*1000003+i); auto&g=b.g; Vec a; Word w; do{ a.clear(); int n=n0+g()%(n1-n0+1),k=0,o=g()&1,q=2+g()%9,q2=2+g()%9,cur=0; while(k<n){ int l=a.size(); bool O=(l&1)==o; int x=(int)(g()%10)<(O?q:q2)?0:1; if(!x&&l>=2&&!a[l-1]&&!a[l-2]) x=1; if(!x&&l>0){ int nx=std::max(0,cur+(O?1:-1)); if(nx>2) x=1; else cur=nx; } if(k+1+x>n) x=0; a.push_back(x); k+=1+x; } w=Word(a); }while(!inClass(a)||w.L>=80);
      int x; do x=g()%(2*w.L); while(!isNode(w,x)); int t=g()%w.m[sideOf(x)],k1=(x>>1)?(int)(g()%4):4,k2=(x>>1)!=w.L-1?(int)(g()%4):4; if(!allowedD(w,x,t,k1,k2)) continue; tot++; Lab p; if(b.solve(w,x,t,k1,k2,p,0)){ REQ(checkLab(w,p)&&p[x]==t&&wishOK(k1,p[0],w.m[0])&&wishOK(k2,p[2*(w.L-1)],w.m[(w.L-1)&1])); ok++; mx=std::max(mx,w.n); } else { fail++;
        #pragma omp critical
        printf("not built %s %d %d %d %d\n",w.str().c_str(),x,t,k1,k2); } }
  printf("n %d..%d: allowed random demands %ld, whole labellings built and tested %ld (largest %d nodes), not built %ld, %.0fs\n",n0,n1,tot,ok,mx,fail,omp_get_wtime()-t0); }
