// Referee growth_C: every step of cycle_B section 2 and cycle_A section 2, tested line by line from the definition.
//   lines all n | lines rnd N count seed | lines thin N count seed (annealed towards few leaves) | lines zig N
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef __int128 L; typedef long double D;
int N; vector<int> A; // A[d] = left foot of the bracket of length d
ll cnt=0,bad[12]; map<int,int> minleaf; D rat=0,slackA=1e9; int Kmin=1<<30,Kmax=0;
ll Qk(int k){static vector<ll> q; if(q.empty()){ // number of points with |2x-1|-orbit of length <=k: Moebius count of 2^j fixed points
   vector<ll> ex(41); ll s=0; q.push_back(0); for(int j=1;j<=40;j++){ex[j]=1ll<<j; for(int i=1;i<j;i++)if(j%i==0)ex[j]-=ex[i]; s+=ex[j]; q.push_back(s);} } return q[min(k,28)];}
D H(int m){D h=0;for(int i=1;i<=m;i++)h+=1.L/i;return h;}
void check(){ cnt++; vector<vector<int>> g(N+1); for(int d=1;d<=N;d++){g[A[d]].push_back(A[d]+d);g[A[d]+d].push_back(A[d]);}
 vector<int> p(N+1,-2),st{0}; p[0]=-1; int seen=0; while(st.size()){int x=st.back();st.pop_back();seen++;for(int y:g[x])if(y!=p[x]){p[y]=x;st.push_back(y);}} if(seen!=N+1)abort();
 int lv=0;for(auto&v:g)lv+=v.size()==1;
 // identity, times 2
 L l=0,r=(L)N*(N+1); for(int d=1;d<=N;d++){L t=2*A[d]+d-N;l+=2*t*t;} for(int u=0;u<=N;u++)r+=((L)g[u].size()-2)*(2*u-N)*(2*u-N); bad[0]+=l!=r;
 bad[1]+= l>(L)N*(N+1)+(L)(lv-2)*N*N;
 vector<int> pi(N+1),e(N+1),sg(N+1); for(int c=1;c<=N;c++){pi[c]=abs(c-p[c]);e[c]=c+p[c]-N;sg[c]=c>p[c]?1:-1; bad[2]+= pi[c]!=abs(2*c-N-e[c]) || pi[c]!=sg[c]*(2*c-N-e[c]) || abs(pi[c]-abs(2*c-N))>abs(e[c]);}
 vector<char> s(N+1); int K=0; vector<D> X; D S=0,E=0; set<pair<ll,ll>> pts; bool ex=true;
 for(int c=1;c<=N;c++)if(!s[c]){vector<int> z;for(int x=c;!s[x];x=pi[x]){s[x]=1;z.push_back(x);} int j=z.size();K=max(K,j); D ss=0,ee=0; for(int x:z)ee+=(D)e[x]*e[x];
   if(j<=20){ L a=1,b=0; for(int x:z){a=2*a*sg[x];b=sg[x]*(2*b-N);} L q=1-a; if(q<0){q=-q;b=-b;} L y=b,sum=0; for(int x:z){ // y/q = perfect orbit
       bad[3]+= y<=0||y>q*N; L t=x*q-y; sum+=t*t; D dv=(D)y/q; ss+=(x-dv)*(x-dv); ll G=__gcd((ll)y,(ll)q); pts.insert({(ll)y/G,(ll)q/G}); y=sg[x]*(2*y-N*q);} 
     bad[3]+= y!=b; bad[4]+= sum>(L)ee*q*q; }
   else { ex=false; D y=N/3.L; for(int t=0;t<3*j+200;t++){int x=z[((-1-t)%j+j)%j]; y=(sg[x]*y+N)/2;} // contraction backwards; ends at index (-t) mod j
     int t=(3*j+200)%j; int i0=(j-t)%j; for(int i=0;i<j;i++){int x=z[(i0+i)%j]; ss+=(x-y)*(x-y); y=z.size()?y:0; int nx=(i0+i+1)%j; (void)nx; // recompute next point by going round backwards for stability
         D w=N/3.L; for(int h=80;h>=1;h--){int xx=z[(i0+i+h)%j]; w=(sg[xx]*w+N)/2;} y=w;} bad[4]+= ss>ee*(1+1e-12L)+1e-6L; }
   S+=ss;E+=ee;}
 if(E>0)rat=max(rat,S/E); Kmin=min(Kmin,K);Kmax=max(Kmax,K);
 if(ex){ bad[5]+= (ll)pts.size()>Qk(K); D Q=pts.size(); bad[6]+= S+1e-6L<((D)N*N*N/(Q*Q)-N)/12; }
 {L Q=Qk(K); bad[7]+= (L)N*N>Q*Q*(6*(L)(lv-1)*N+7); bad[7]+= K< .5*log2((N+1.)/(lv-1))-2.3;}
 auto it=minleaf.find(K); if(it==minleaf.end()||it->second>lv)minleaf[K]=lv;
 // ---- cycle_A section 2
 if(N<3)return; int J=(N-1)/2; vector<int> lo(N+1),hi(N+1),F(J+1); vector<D> ej(J+1); D sum=0,m=0; for(int u=1;u<=N;u++)m+=max(0,(int)g[u].size()-2);
 D C=3*H(g[0].size()-1)+3*H(g[N].size()-1)+m,miss=0;
 for(int j=1;j<=J;j++){int x=A[N-j],y=j-x;lo[x]++;hi[y]++; if(x&&y){ej[j]=1.L/x+1.L/y-4.L/j;sum+=ej[j]; if(ej[j]<-1e-15L)bad[8]++;}}
 for(int i=1;i<=J;i++){D a=max<int>(2,g[i].size())-lo[i],b=max<int>(2,g[N-i].size())-hi[i]; if(a<0||b<0)bad[8]++; miss+=(a+b)/i;}
 bad[8]+= miss+sum>C+1e-9L; slackA=min(slackA,C-miss-sum);
 vector<char> B(J+1); D wB=0; for(int i=1;i<=J;i++){int c=N-i; bool b=p[c]==0||g[c].size()<2; for(int y:g[c])if(abs(c-y)<N-J)b=true; B[i]=b; if(b)wB+=1.L/i; else {F[i]=N-pi[c]; if(F[i]<=i||F[i]>J)bad[9]++;}}
 bad[9]+= wB>4*C/3+1e-9L; {set<int> f;int q=0;for(int i=1;i<=J;i++)if(!B[i]){q++;f.insert(F[i]);if(1.L/i>ej[F[i]]+4.L/F[i]+1e-12L)bad[9]++;} bad[9]+= (int)f.size()!=q;}
 vector<char> U=B; D lim=0; int best=0; for(int k=1;k<=K+2;k++){ // U = fails to make k steps
   D w=0;for(int i=1;i<=J;i++)if(U[i])w+=1.L/i; lim=k<20?19.L/36*powl(4,k)*C-7*C/9:1e18; bad[10]+= w>lim+1e-9L; bool any=false;for(int i=1;i<=J;i++)any|=!U[i]; if(any)best=k; if(any&&K<k+1)bad[10]++; if(H(J)>5.L/9*powl(4,k)*C&&K<=k)bad[10]++;
   vector<char> V=B; for(int i=1;i<=J;i++)if(!B[i]&&U[F[i]])V[i]=1; U=V;}
 }
void rec(int d,vector<int>&f){ if(!d){check();return;} for(int i=0;i+d<=N;i++)if(f[i]!=f[i+d]){vector<int> h=f;int a=f[i],b=f[i+d];for(int&x:h)if(x==b)x=a;A[d]=i;rec(d-1,h);} }
mt19937 R; void rnd(){vector<int> f(N+1);iota(f.begin(),f.end(),0);for(int d=N;d;d--){vector<int> o;for(int i=0;i+d<=N;i++)if(f[i]!=f[i+d])o.push_back(i);A[d]=o[R()%o.size()];int a=f[A[d]],b=f[A[d]+d];for(int&x:f)if(x==b)x=a;}}
void zig(){int x=0;for(int d=N,s=1;d;d--,s=-s){int y=x+s*d;A[d]=min(x,y);x=y;}}
void thin(int moves,double T){ vector<int> dg(N+1);for(int d=1;d<=N;d++){dg[A[d]]++;dg[A[d]+d]++;} auto E=[&](int k){return k>2?(k-2.)*1.0:0.;};
 for(int t=0;t<moves;t++){int d=1+R()%N; vector<vector<int>> g(N+1);for(int q=1;q<=N;q++)if(q!=d){g[A[q]].push_back(A[q]+q);g[A[q]+q].push_back(A[q]);} vector<char> s(N+1);vector<int> st{0};s[0]=1;while(st.size()){int x=st.back();st.pop_back();for(int y:g[x])if(!s[y]){s[y]=1;st.push_back(y);}}
  vector<int> o;for(int i=0;i+d<=N;i++)if(s[i]!=s[i+d]&&i!=A[d])o.push_back(i); if(o.empty())continue; int i=o[R()%o.size()],a=A[d]; double e0=0,e1=0; for(int x:{i,i+d,a,a+d})dg[x]+=0; set<int> q{i,i+d,a,a+d}; for(int x:q)e0+=E(dg[x]); dg[a]--;dg[a+d]--;dg[i]++;dg[i+d]++; for(int x:q)e1+=E(dg[x]);
  if(e1<=e0||(R()/4294967296.)<exp((e0-e1)/T))A[d]=i; else{dg[a]++;dg[a+d]++;dg[i]--;dg[i+d]--;}} }
int main(int c,char**v){string m=v[1]; if(m=="all"){N=atoi(v[2])-1;A.resize(N+1);vector<int> f(N+1);iota(f.begin(),f.end(),0);rec(N,f);}
 else if(m=="zig"){N=atoi(v[2]);A.resize(N+1);zig();check();}
 else{N=atoi(v[2]);A.resize(N+1);R.seed(atoi(v[4]));int q=atoi(v[3]); for(int i=0;i<q;i++){ if(m=="rnd"){rnd();check();} else {if(i%2)zig();else rnd(); thin(20*N,i%2?.5:.25);check();thin(10*N,.12);check();}}}
 printf("%s nodes %d lines %lld bad:",m.c_str(),N+1,cnt);for(int i=0;i<=10;i++)printf(" %lld",bad[i]);printf("  max Sdelta2/Se2 %.4Lf  least slack in A %.4Lf  longest cycle %d..%d  fewest leaves by longest cycle:",rat,slackA,Kmin,Kmax);int q=0;for(auto&x:minleaf)if(q++<999)printf(" %d:%d",x.first,x.second);puts("");}
