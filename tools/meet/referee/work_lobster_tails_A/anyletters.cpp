// Own lead: can both strands read ANY letters 0,1,2? Clean states only: the used places are 0..a-1 and 0..b-1, the used sums 0..a+b-3 (two pieces, one per strand),
// each strand has one open spine node, at depth dL, dR below the lowest empty place of its side. A transition reads a word x on the left and y on the right (both non-empty),
// k nodes in all, and ends in a clean state. Relative to (a,b): the sums a+b-2, a+b-1 must be the two edges leaving the open nodes, so the first new spine nodes
// stand on (dL-1, dR) or (dL, dR-1), and the k-2 inner edges of x, y have sums 0..k-3.
// Game: the adversary writes the letters (no 000 inside what it writes since the last state), we choose where to cut. W = largest set of states from which we can always go on inside W.
// usage: anyletters K D threads
#include "common.h"
#include <thread>
#include <atomic>
#include <mutex>
int K,D,B; int st(int s,int l,int r){return (s*D+l)*D+r;}
struct Two{ int n; vector<int> side; vector<array<int,2>> ed; vector<vector<int>> nb; int S[2]={0,0}; int fL,lL,fR,lR; };
Two mk(const string&x,const string&y,int s){ Two T; T.n=0; auto add=[&](int sd,int par){int v=T.n++; T.side.push_back(sd); T.S[sd]++; T.nb.push_back({}); if(par>=0){T.ed.push_back({par,v});T.nb[v].push_back(par);T.nb[par].push_back(v);} return v;}; auto str=[&](const string&w,int s0,int&f,int&l){ int p=-1; for(size_t i=0;i<w.size();i++){ int sd=(s0+i)&1; int v=add(sd,p); if(!i)f=v; l=v;p=v; if(w[i]=='1')add(1-sd,v); if(w[i]=='2'){int m=add(1-sd,v);add(sd,m);} } }; str(x,0,T.fL,T.lL); str(y,s,T.fR,T.lR); return T; }
// all (jL,jR) -> set of (dL',dR')
struct En{ Two T; vector<int> pl; unsigned occ[2]; vector<char> used; vector<bitset<256>> R; int left; void init(){ pl.assign(T.n,-1); occ[0]=occ[1]=0; used.assign(T.n+2,0); left=T.n; R.assign(D*D+0,{}); }
 bool put(int v,int x,int t,vector<int>&m){ pl[v]=x;occ[T.side[v]]|=1u<<x;left--; for(int u:T.nb[v]) if(pl[u]>=0){int s=x+pl[u]; if(s<t||s>T.n-3||used[s]) return false; used[s]=1;m.push_back(s);} return true;} void un(int v,vector<int>&m){occ[T.side[v]]&=~(1u<<pl[v]);pl[v]=-1;left++;for(int s:m)used[s]=0;}
 void fin(){ int v=-1; for(int i=0;i<T.n;i++) if(pl[i]<0){v=i;break;} if(v>=0){ for(int x=0;x<T.S[T.side[v]];x++) if(!(occ[T.side[v]]>>x&1)){ vector<int> m; if(put(v,x,0,m)) fin(); un(v,m);} return; }
  int a=pl[T.fL],b=pl[T.fR],c=T.S[T.side[T.lL]]-1-pl[T.lL],d=T.S[T.side[T.lR]]-1-pl[T.lR]; if(a<D&&b<D&&c<D&&d<D) R[a*D+b][c*D+d]=1; }
 void rec(int t){ while(t<=T.n-3&&used[t])t++; if(t>T.n-3){fin();return;} for(auto&e:T.ed){ int u=e[0],v=e[1]; if(pl[u]>=0&&pl[v]>=0) continue; if(pl[u]>=0||pl[v]>=0){ if(pl[u]<0)swap(u,v); int z=t-pl[u]; if(z<0||z>=T.S[T.side[v]]||(occ[T.side[v]]>>z&1)) continue; vector<int> m; if(put(v,z,t,m)) rec(t+1); un(v,m);} else for(int i=0;i<=t&&i<T.S[T.side[u]];i++){ if((occ[T.side[u]]>>i&1)||t-i>=T.S[T.side[v]]||(occ[T.side[v]]>>(t-i)&1)) continue; vector<int> m,m2; if(put(u,i,t,m)){ if(put(v,t-i,t,m2)) rec(t+1); un(v,m2);} un(u,m);} } }
};
unordered_map<string,array<vector<bitset<256>>,2>> TR; // "x|y" -> [s][jL*D+jR] -> (dL',dR')
int main(int c,char**v){ K=atoi(v[1]);D=atoi(v[2]);int th=atoi(v[3]);B=c>4?atoi(v[4]):K; assert(D*D<=256); vector<vector<string>> W(K+1); W[0]={""}; for(int n=1;n<=K;n++) for(int l=0;l<3;l++) if(n>l) for(auto&w:W[n-1-l]){ string u=w+char('0'+l); if(u.find("000")==string::npos) W[n].push_back(u);} vector<pair<string,string>> js; for(int k=2;k<=K;k++) for(int a=1;a<k;a++) for(auto&x:W[a]) for(auto&y:W[k-a]) if(x<=y) {js.push_back({x,y}); TR[x+"|"+y]; TR[y+"|"+x];}
 atomic<int> nx{0}; vector<thread> ts; for(int t=0;t<th;t++) ts.emplace_back([&]{ while(true){int i=nx++; if(i>=(int)js.size())break; auto&x=js[i].first,&y=js[i].second; for(int s=0;s<2;s++){ En e; e.T=mk(x,y,s); e.init(); e.rec(0); vector<bitset<256>> f(D*D); for(int a=0;a<D*D;a++) for(int b=0;b<D*D;b++) if(e.R[a][b]) f[(a%D)*D+a/D][(b%D)*D+b/D]=1; TR.at(y+"|"+x)[s]=f; TR.at(x+"|"+y)[s]=e.R; } }}); for(auto&t:ts)t.join();
 printf("K=%d D=%d pairs of words %zu\n",K,D,TR.size()); fflush(stdout);
 vector<bitset<256>> In(2); for(int s=0;s<2;s++) for(int a=0;a<D*D;a++) In[s][a]=1;
 string fU,fV; for(int it=0;it<200;it++){ int ch=0; long sz=0; auto I2=In; for(int s=0;s<2;s++) for(int l=0;l<D;l++) for(int r=0;r<D;r++) if(In[s][l*D+r]){
   // reach[i][j] = clean states reachable after reading the first i letters left, j letters right
   typedef vector<vector<bitset<256>>> G; 
   auto calc=[&](const string&U,const string&V,G&g,int i,int j){ bitset<256> r; if(i&&j) for(int x=1;x<=i;x++) for(int y=1;y<=j;y++){ auto&src=g[i-x][j-y]; if(src.none()) continue; string A=U.substr(i-x,x),Bb=V.substr(j-y,y); if(nodes(A)+nodes(Bb)>K) break; auto&T=TR.at(A+"|"+Bb)[(s+i-x+j-y)&1]; for(int q=src._Find_first();q<256;q=src._Find_next(q)){ int dl=q/D,dr=q%D; if(dl>=1) r|=T[(dl-1)*D+dr]; if(dr>=1) r|=T[dl*D+dr-1]; } } return r; };
   function<bool(string,string,G&)> win=[&](string U,string V,G&g){ int a=nodes(U),b=nodes(V); if(a+b>=B){fU=U;fV=V;return false;} bool left=a<=b; for(int q=0;q<3;q++){ string X=left?U:V; X+=char('0'+q); if(X.size()>=3&&X.substr(X.size()-3)=="000") continue; G h=g; bool gd=false; int i=U.size(),j=V.size(); string A=left?X:U,C=left?V:X; if(left){ h.push_back(vector<bitset<256>>(j+1)); for(int y=0;y<=j;y++){ h[i+1][y]=calc(A,C,h,i+1,y); if((h[i+1][y]&In[(s+i+1+y)&1]).any()) gd=true; } } else for(int x=0;x<=i;x++){ h[x].push_back({}); h[x][j+1]=calc(A,C,h,x,j+1); if((h[x][j+1]&In[(s+x+j+1)&1]).any()) gd=true; }
     if(!gd&&!win(A,C,h)) return false; } return true; };
   G g0(1,vector<bitset<256>>(1)); g0[0][0][l*D+r]=1;
   if(!win("","",g0)){ I2[s][l*D+r]=0; ch++; if(it<1&&ch<4) printf(" lost at once: s%d d(%d,%d) words %s / %s\n",s,l,r,fU.c_str(),fV.c_str()); } }
  In=I2; sz=In[0].count()+In[1].count(); printf("round %d: removed %d, left %ld%s\n",it,ch,sz,ch?(" last loser "+fU+" / "+fV).c_str():""); fflush(stdout); if(!ch||!sz) break; }
 for(int s=0;s<2;s++) for(int a=0;a<D*D;a++) if(In[s][a]) printf("W s%d (%d,%d)\n",s,a/D,a%D); }
