// Two arms growing at once inside one shell.  usage: twoarm M T bush1 bush2     M = most nodes in a ring, T = largest depth kept
// Both arms are bare of everything but their bush: every spine node of arm 1 carries bush1, of arm 2 bush2.  State: (side, depth) of the two open ends.
// Ring: i nodes of arm 1 and j of arm 2 with their bushes, m nodes in all, put into the throat: their m brackets (the two joining ones included) have
// lengths 1..m, all pass over a new throat.  Prints the strongly connected sets of states in which BOTH arms grow, with a shortest closed walk.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;int MX,T;string b[2];
struct Ed{int to,i,j;vector<int>lab;int p;};
struct F{int n=0,par[40],col[40],nb[40][40],dg[40],pt[2],rt[2],lab[40],at[80],O,m,p;bool ul[40];long nod,lim;mt19937_64 g;map<int,vector<int>>*out;int sd[2],t[2];int cnt[2];bool cut;
 void addn(int q){par[n]=q;dg[n]=0;if(q>=0){nb[q][dg[q]++]=n;nb[n][dg[n]++]=q;col[n]=!col[q];}n++;}
 // nodes 0,1: the open ends (fixed outside the ring)
 bool build(int i,int j){n=0;addn(-1);addn(-1);col[0]=sd[0];col[1]=sd[1];cnt[0]=i;cnt[1]=j;for(int a=0;a<2;a++){pt[a]=a;for(int k=0;k<cnt[a];k++){vector<int>st;int root=n;for(char c:b[a])if(c=='('){addn(st.empty()?pt[a]:st.back());st.push_back(n-1);}else st.pop_back();pt[a]=root;}}m=n-2;p=0;for(int k=2;k<n;k++)p+=!col[k];O=T+2;return true;}
 int key(){int r=0;for(int a=0;a<2;a++){int x=lab[pt[a]]-O,d=pt[a]<2?t[a]+(sd[a]?m-p:p):x<p?p-1-x:x-p;if(d>T)return -1;r=r*2+col[pt[a]];r=r*(T+1)+d;}return r;}
 void rec(int l){while(l>0&&ul[l])l--;if(++nod>lim){cut=true;return;}if(!l){for(int k=2;k<n;k++)if(lab[k]<0)return;int k=key();if(k>=0&&!out->count(k)){vector<int>L(n+1);for(int q=0;q<n;q++)L[q]=lab[q]-O;L[n]=p;(*out)[k]=L;}return;}
  struct Mv{int u,x,w,y;};vector<Mv>mv;size_t M1;
  for(int u=0;u<n;u++)if(lab[u]>=0){bool lf=false;int x=col[u]?lab[u]-l:lab[u]+l,z=x-O;if(z<0||z>=m||(z<p)==(bool)(!col[u])||at[x]>=0)continue;for(int q=0;q<dg[u];q++){int w=nb[u][q];if(w<2||lab[w]>=0)continue;if(dg[w]==1&&w!=pt[0]&&w!=pt[1]){if(lf)continue;lf=true;}mv.push_back({w,x,-1,0});}}M1=mv.size();
  for(int x=max(0,p-l);x<p&&x+l<m;x++)if(at[x+O]<0&&at[x+l+O]<0)for(int u=2;u<n;u++)if(lab[u]<0&&!col[u])for(int q=0;q<dg[u];q++){int w=nb[u][q];if(w>=2&&lab[w]<0)mv.push_back({u,x+O,w,x+l+O});}
  shuffle(mv.begin(),mv.begin()+M1,g);shuffle(mv.begin()+M1,mv.end(),g);
  for(auto&v:mv){int us[40],k=0;bool ok=true;auto put=[&](int u,int x){lab[u]=x;at[x]=u;for(int q=0;q<dg[u]&&ok;q++){int w=nb[u][q];if(lab[w]>=0){int d=abs(lab[w]-x);if(d>l||ul[d]){ok=false;break;}ul[d]=true;us[k++]=d;}}};put(v.u,v.x);if(ok&&v.w>=0)put(v.w,v.y);if(ok)rec(l);while(k)ul[us[--k]]=false;lab[v.u]=-1;at[v.x]=-1;if(v.w>=0)lab[v.w]=-1,at[v.y]=-1;if(cut)return;}}
 void run(int tries,long L){for(int z=0;z<tries;z++){fill(lab,lab+40,-1);fill(at,at+80,-1);fill(ul,ul+40,false);for(int a=0;a<2;a++)lab[a]=O+(sd[a]?m+t[a]:-1-t[a]);nod=0;lim=L;cut=false;rec(m);if(!cut)return;}}};
int main(int c,char**v){MX=atoi(v[1]);T=atoi(v[2]);b[0]=v[3];b[1]=v[4];int z[2]={(int)count(b[0].begin(),b[0].end(),'('),(int)count(b[1].begin(),b[1].end(),'(')};int S=4*(T+1)*(T+1);vector<vector<Ed>>E(S);vector<array<int,3>>jb;
 for(int s=0;s<S;s++)for(int i=0;i*z[0]<=MX;i++)for(int j=0;i*z[0]+j*z[1]<=MX;j++)if(i+j)jb.push_back({s,i,j});
 #pragma omp parallel for schedule(dynamic,1)
 for(size_t q=0;q<jb.size();q++){int s=jb[q][0];F f;f.g.seed(q);f.t[1]=s%(T+1);f.sd[1]=s/(T+1)%2;f.t[0]=s/(T+1)/2%(T+1);f.sd[0]=s/(T+1)/2/(T+1);if(f.sd[0]==f.sd[1]&&f.t[0]==f.t[1]&&0)continue;map<int,vector<int>>o;f.out=&o;f.build(jb[q][1],jb[q][2]);f.run(6,4000);
  #pragma omp critical
  for(auto&e:o)E[s].push_back({e.first,jb[q][1],jb[q][2],e.second,e.second.back()});}
 long ne=0;for(auto&e:E)ne+=e.size();
 auto nm=[&](int s){string r;r+=(s/(T+1)/2/(T+1)?"H":"L")+to_string(s/(T+1)/2%(T+1))+(s/(T+1)%2?"H":"L")+to_string(s%(T+1));return r;};
 // reachability; closed walk with both arms growing: BFS over (state, grown1, grown2)
 int best=1e9;string bw;set<int>good;for(int s=0;s<S;s++){map<array<int,3>,pair<array<int,3>,string>>pr;deque<array<int,3>>Q;Q.push_back({s,0,0});pr[{s,0,0}]={{-1,0,0},""};while(!Q.empty()){auto x=Q.front();Q.pop_front();if(x[1]&&x[2]&&x[0]==s){good.insert(s);string w;int st=0;auto y=x;while(true){auto&k=pr[y];if(k.first[0]<0)break;w=k.second+w;st++;y=k.first;}if(st<best)best=st,bw=nm(s)+w;break;}for(auto&e:E[x[0]]){array<int,3>y={e.to,x[1]|(e.i>0),x[2]|(e.j>0)};if(!pr.count(y)){string L;pr[y]={x,L+" --"+to_string(e.i)+","+to_string(e.j)+"--> "+nm(e.to)};Q.push_back(y);}}}}
 printf("arms %s %s, rings to %d nodes, depth to %d: %ld ring types; states that come back with both arms grown: %zu of %d%s%s\n",v[3],v[4],MX,T,ne,good.size(),S,good.empty()?"":"; shortest: ",bw.c_str());}
