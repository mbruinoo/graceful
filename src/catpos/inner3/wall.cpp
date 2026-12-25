// SUPERSEDED by ../inner4/sizes.py. The L0 line below is false: it leaves out the nodes of X on side R (referee A, inner3_A.md, finding 3). Kept as the record of what INNER3.md printed.
// Limit problem for a short left end X, slope MU. Scale t = 1, R - t = 1 (the worst case). X = (b on R, a on O), a+b<=1.
// The word right of v is a path in the plane (r,o) from (0,0), slopes 1/2..2. For fixed (a,b,H), H = o(1-b), every layout with one
// free cut gives a value g(r,o) = its least slack; the adversary looks for the path minimising the largest g it meets (exact DP on a grid).
#define main main_limB
#include "../three/limB.cpp"
#undef main
struct Q{ Lay l; int zs[4],op[5]; int type; string nm; }; // type 0: r2=h, both low; type 1: M2 high, M3 low, r2=r1+h ; 2: r2=1 ; 3: r2=r1+1
int main(int ac,char**av){ MU=getenv("MU")?atof(getenv("MU")):0.26; int p[5]={0,1,2,3,4}; vector<Q> all; do{ Lay l; l.k=3; copy(p,p+5,l.h); if(!sepm(p,0,4,l)) continue; bool x=p[0]<p[1],A=p[2]<p[1],E=p[3]<p[1],F=p[4]<p[1]; if(F||!E||!x) continue; if(getenv("ORD")){ string s; for(int j=0;j<5;j++) s+=char(48+p[j]); if(!strstr(getenv("ORD"),s.c_str())) continue; } for(int z=0;z<16;z++) for(int o=0;o<16;o++){ Q q; q.l=l; for(int i=0;i<4;i++)q.zs[i]=z>>i&1; q.op[0]=q.op[1]=q.op[4]=0;q.op[2]=o&3;q.op[3]=o>>2; q.type=A?0:1; const char*on[4]={"L0","Lt","R0","Rt"}; q.nm=""; for(int j=0;j<5;j++)q.nm+=char('0'+p[j]); q.nm+=" z="; for(int i=0;i<4;i++)q.nm+=q.zs[i]?'O':'R'; q.nm+=string(" ")+on[q.op[2]]+" "+on[q.op[3]]; all.push_back(q);} }while(next_permutation(p,p+5));
 int N=atoi(av[1]),seed=1; double XM=ac>2?atof(av[2]):0.95; printf("signatures %zu\n",all.size());
 auto val=[&](const Q&q,D a,D b,D H,D r,D o)->D{ D h=1-b; D sz[5][2]={{b,a},{0,0},{r,o},{0,0},{1,.5}}; if(q.type==0){ sz[3][0]=h-r; sz[3][1]=H-o; if(r>=h-1e-9) return -1; } else { sz[3][0]=h; sz[3][1]=min(2*h,H+2*r-o); sz[4][0]=1-r; sz[4][1]=(1-r)/2; if(r>=1) return -1; } return ev(q.l,5,q.zs,q.op,sz); };
 // which signatures matter: sample
 map<int,long> use; mt19937_64 g(seed); uniform_real_distribution<D> U(0,1); for(int it=0;it<40000;it++){ D b=U(g)*.67,a=b*(.5+1.5*U(g)); if(a+b>1) continue; D h=1-b,H=h*(.5+1.5*U(g)); D r=U(g)*h,o=r*(.5+1.5*U(g)); if(H-o<.5*(h-r)||H-o>2*(h-r)) continue; D bv=0;int bi=-1; for(size_t i=0;i<all.size();i++){ D v=val(all[i],a,b,H,r,o); if(v>bv+1e-9){bv=v;bi=i;} } if(bi>=0) use[bi]++; }
 vector<pair<long,int>> o; for(auto&p:use) o.push_back({p.second,p.first}); sort(o.rbegin(),o.rend()); int K=ac>3?atoi(av[3]):30; printf("used %zu\n",o.size()); vector<Q> S; if(getenv("SIG")){ for(auto&q:all) if(strstr(getenv("SIG"),q.nm.c_str())) S.push_back(q); for(auto&q:S) printf("%s; ",q.nm.c_str()); } else for(int i=0;i<(int)o.size()&&i<K;i++){ S.push_back(all[o[i].second]); printf("%s %ld t%d; ",S.back().nm.c_str(),o[i].first,S.back().type);} puts("");
 struct Rr{D v,a,b,H;}; vector<Rr> res; auto run=[&](){ res.clear();
 #pragma omp parallel for collapse(2) schedule(dynamic)
 for(int ia=0;ia<N;ia++) for(int ib=0;ib<N;ib++){ D a=.2+.6*(ia+.5)/N,b=.05+.62*(ib+.5)/N; if(a+b>XM||a<b/2||a>2*b) continue; D h=1-b; for(int iH=0;iH<=N;iH++){ D H=h*(.5+1.5*iH/N); D L1=min(a-MU*(h+H),h-a),L0=(1-a-MU*(1+H+2*b)); D base=max(L1,L0); if(base>0.03) continue;
   static const int m=getenv("GM")?atoi(getenv("GM")):24; // steps (1,2)e and (2,1)e; i steps of the first kind, j of the second: r=(i+2j)e,o=(2i+j)e ; end: i+2j=h/e, 2i+j=H/e
   D I=(2*H-h)/3,J=(2*h-H)/3; /* r+..: i e= I , j e = J */ int ni=max(1,(int)ceil(I/h*2*m)),nj=max(1,(int)ceil(J/h*2*m)); if(I<1e-9)ni=0; if(J<1e-9)nj=0; vector<D> V((ni+1)*(nj+1)); for(int i=0;i<=ni;i++) for(int j=0;j<=nj;j++){ D ii=ni?I*i/ni:0,jj=nj?J*j/nj:0; D r=ii+2*jj,oo=2*ii+jj; D gv=-1; if(i+j) for(auto&q:S) gv=max(gv,val(q,a,b,H,r,oo)); D pr=1e9; if(i)pr=min(pr,V[(i-1)*(nj+1)+j]); if(j)pr=min(pr,V[i*(nj+1)+j-1]); if(!i&&!j)pr=-1; V[i*(nj+1)+j]=max(gv,pr); }
   D v=max(base,V.back()); 
   #pragma omp critical
   res.push_back({v,a,b,H}); } }
 };
 if(getenv("ELIM")){ D thr=atof(getenv("ELIM")); for(int i=(int)S.size()-1;i>=0;i--){ Q q=S[i]; S.erase(S.begin()+i); run(); D m=1; for(auto&r:res)m=min(m,r.v); if(m<thr) S.insert(S.begin()+i,q); } puts("kept:"); for(auto&q:S) puts(q.nm.c_str()); }
 run();
 sort(res.begin(),res.end(),[](auto&x,auto&y){return x.v<y.v;}); printf("cases %zu\n",res.size()); for(size_t i=0;i<res.size()&&i<15;i++) printf("%.4f a %.3f b %.3f a+b %.3f H %.3f H/h %.2f\n",res[i].v,res[i].a,res[i].b,res[i].a+res[i].b,res[i].H,res[i].H/(1-res[i].b)); }
