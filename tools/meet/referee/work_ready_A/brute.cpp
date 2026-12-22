// brute s nmax secs : every T' with s inner nodes and nmin..nmax nodes (every v of degree >= 3, every inner p, ALL leaf numbers, v's and p's too, no lemma used):
#include <sys/wait.h>
#include <unistd.h>
// look for a line of T = T'+y with v on 0 and y clean. Skeletons on stdin: "s p par1 .. par(s-1)". Random order of the inner slots; what is left gets a full search.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U; typedef vector<int> V;
int s,p,par[8],lo[8]; int n; // n = nodes of T = slots 0..n-1
struct Dfs{ int X[8],cnt[8],y,ye; U used,lens; int cap[8]; bool lim; long nodes,maxn; int own[64]; map<V,int>*want; long hit=0,lines=0; bool stop=false; 
 bool passok(int a,int b,int len){ if(a>b)swap(a,b); bool ov=a<y&&y<b; return len==ye? true : (len>ye)==ov; }
 void check(){ // from scratch
   lines++; V c(cnt,cnt+s); auto it=want->find(c); if(it==want->end()||it->second) return;
   vector<pair<int,int>>E; for(int u=1;u<s;u++)E.push_back({X[par[u]],X[u]}); for(int q=0;q<n;q++) if(own[q]>=0)E.push_back({X[own[q]],q}); E.push_back({X[p],y});
   for(int r=0;r<2;r++){ int m=n-r; vector<char>L(m,0),S(m,0); int k=0; for(auto e:E){ int a=e.first,b=e.second; if(r&&(a==y||b==y))continue; if(r){a-=a>y;b-=b>y;} int d=abs(a-b); if(L[d]){puts("BAD");exit(1);} L[d]=1;S[a]=S[b]=1;k++; } if(k!=m-1||count(S.begin(),S.end(),1)!=m){puts("BAD");exit(1);} }
   if(X[0]!=0){puts("BAD");exit(1);} it->second=1; hit++; if(lim) stop=true; }
 void go(int d){ if(stop||nodes++>maxn) return; while(d>0&&(lens>>d&1))d--; if(!d){check();return;}
   int o[16],k=0; for(int u=0;u<s;u++)for(int g=-1;g<=1;g+=2){ int q=X[u]+g*d; if(q<0||q>=n||(used>>q&1)||!passok(X[u],q,d)) continue; if(lim&&cnt[u]>=cap[u])continue; o[k++]=u*2+(g>0);} 
   if(!lim) for(int i=k-1;i>0;i--) swap(o[i],o[rand()%(i+1)]);
   for(int i=0;i<k;i++){ int u=o[i]/2,q=X[u]+(o[i]&1?d:-d); used|=1ull<<q; lens|=1ull<<d; cnt[u]++; own[q]=u; go(d-1); own[q]=-1; cnt[u]--; used&=~(1ull<<q); lens&=~(1ull<<d); if(stop)return; } }
 bool start(const V&pos,int yy){ // pos = slots of inner 1..s-1
   memset(own,-1,sizeof own); memset(cnt,0,sizeof cnt); X[0]=0; used=1;lens=0; for(int u=1;u<s;u++){X[u]=pos[u-1]; if(used>>X[u]&1)return false; used|=1ull<<X[u];}
   if(used>>yy&1)return false; y=yy; used|=1ull<<y; ye=abs(X[p]-y); lens|=1ull<<ye;
   for(int u=1;u<s;u++){int d=abs(X[u]-X[par[u]]); if(lens>>d&1)return false; lens|=1ull<<d; if(!passok(X[u],X[par[u]],d))return false;} return true; } };
int main(int c,char**a){ int S=atoi(a[1]),N=atoi(a[2]); double secs=atof(a[3]); long tot=0,lost=0,full=0; vector<V>sk; { int x,q; while(cin>>x>>q){V r{x,q};for(int i=1;i<x;i++){int z;cin>>z;r.push_back(z);} if(x==S)sk.push_back(r);} }
 map<int,array<long,3>>T;
 #pragma omp parallel for collapse(2) schedule(dynamic)
 for(int N1=N;N1>=S;N1--) for(int k=0;k<(int)sk.size();k++){ static thread_local int dummy=0;(void)dummy;
   #pragma omp critical
   {}
   // globals are per process in the search below, so each job is run in its own child
   int fd[2]; if(pipe(fd))abort(); pid_t ch=fork(); if(!ch){ close(fd[0]); s=S;p=sk[k][1]; par[0]=-1; for(int i=1;i<s;i++)par[i]=sk[k][1+i]; n=N1+1; srand(7+k);
     int ds=0; for(int u=0;u<s;u++)lo[u]=0; for(int u=1;u<s;u++){bool leaf=true; for(int w=1;w<s;w++)leaf&=par[w]!=u; lo[u]=leaf; ds+=par[u]==0;} lo[0]=max(0,3-ds);
     map<V,int>want; V r(s,0); function<void(int,int)>f=[&](int u,int m){ if(u==s-1){ if(m>=lo[u]){r[u]=m;want[r]=0;} return;} for(int x=lo[u];x<=m;x++){r[u]=x;f(u+1,m-x);} }; f(0,N1-s);
     long left=want.size(); long out[3]={(long)want.size(),0,0}; if(left){ Dfs D; D.want=&want; D.lim=false; auto t0=chrono::steady_clock::now(); long it=0;
       while(D.hit<left){ if((++it&1023)==0&&chrono::duration<double>(chrono::steady_clock::now()-t0).count()>secs)break; V q(s-1); for(auto&x:q)x=1+rand()%(n-1); if(!D.start(q,1+rand()%(n-1)))continue; D.nodes=0;D.maxn=3000; D.go(n-1); }
       for(auto&w:want) if(!w.second){ out[2]++; Dfs F; F.want=&want; F.lim=true; for(int u=0;u<s;u++)F.cap[u]=w.first[u]; F.maxn=LONG_MAX; long all=1; for(int i=0;i<s;i++)all*=n-1; for(long z=0;z<all&&!w.second;z++){ long x=z; V q(s-1); for(auto&e:q){e=1+x%(n-1);x/=n-1;} if(F.start(q,1+x)){F.nodes=0;F.stop=false;F.go(n-1);} }
         if(!w.second){ out[1]++; fprintf(stderr,"NO LINE: n=%d sk=%d leaves",N1,k); for(int x:w.first)fprintf(stderr," %d",x); fprintf(stderr,"\n"); } } }
     if(write(fd[1],out,sizeof out)<0)abort(); _exit(0); }
   close(fd[1]); long out[3]={0,-1,0}; if(read(fd[0],out,sizeof out)!=sizeof out) out[1]=-1000000; close(fd[0]); int st; waitpid(ch,&st,0);
   #pragma omp critical
   { T[N1][0]+=out[0];T[N1][1]+=out[1];T[N1][2]+=out[2]; } }
 for(auto&t:T) if(t.second[0]) printf("inner %d nodes of T' %d: leaf-number choices %ld, without a line %ld, needed the full search %ld\n",S,t.first,t.second[0],t.second[1],t.second[2]); }
