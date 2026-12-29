// rough.cpp: search for "rough labellings" of a skeleton (LONG_ARMS_3.md section 1).
// Skeleton: junctions 0..J-1 joined by J-1 stretches, every junction filled up to 3 with arms. Each stretch is cut into k
// segments, each arm into ka. Blocks = junction points (length 0) and segments, put in an order on a line. Each of the B-1
// boundaries takes one cut edge; an edge fits when its two ends can be mirror images in that boundary. A segment keeps one
// end pinned to the bottom or top of its block; the other may be anywhere in it (away from the rim by the margin).
// usage: rough shape J k ka tries iters seed [len-spread]   shape: path, comb (all arms), bin (balanced), rand
#include <bits/stdc++.h>
using namespace std;
static double TAU=-1;static const bool getenv_free=getenv("FREEROOT")!=nullptr;static int ROOTB=-1;static vector<double>LENS;
struct Sk{int J;vector<pair<int,int>>E;}; 
static mt19937 rng;static double U01(){return (rng()+0.5)/4294967296.0;}
struct Model{int B=0;vector<int>isJ,stretch;vector<double>tot;vector<vector<int>>segs;// per stretch: block ids in order
  struct Ed{int x,xe,y,ye;};vector<Ed>E;};
static Model build(const Sk&s,int k,int ka,double spread){Model m;auto add=[&](int j,int st){m.isJ.push_back(j);m.stretch.push_back(st);return m.B++;};
  for(int j=0;j<s.J;j++)add(1,-1);
  auto chain=[&](int from,int to,int n){int st=m.segs.size();m.segs.push_back({});m.tot.push_back(st<(int)LENS.size()?LENS[st]:1+spread*U01());int prev=from,pe=0;for(int i=0;i<n;i++){int b=add(0,st);m.segs[st].push_back(b);m.E.push_back({prev,pe,b,0});prev=b;pe=1;}if(to>=0)m.E.push_back({prev,pe,to,0});};
  vector<int>deg(s.J);for(auto&e:s.E){deg[e.first]++;deg[e.second]++;chain(e.first,e.second,k);}
  for(int j=0;j<s.J;j++)for(int i=deg[j];i<3;i++)chain(j,-1,ka);
  return m;}
struct State{vector<int>ord,lev;/* lev[edge]=boundary index */ vector<double>fr;/*weight per block*/ vector<int>rig,top;};
static double MARGIN=0.08;static vector<double>WT;
static double cost(const Model&m,const State&s,vector<double>&lo,vector<double>&hi,vector<double>*per){
  vector<double>len(m.B,0);for(auto&c:m.segs){double t=0;for(int b:c)t+=s.fr[b];double T=m.tot[m.stretch[c[0]]];for(int b:c)len[b]=T*s.fr[b]/t;}
  vector<int>pos(m.B);double x=0;for(int i=0;i<m.B;i++){int b=s.ord[i];pos[b]=i;lo[b]=x;x+=len[b];hi[b]=x;}
  double C=0;for(size_t e=0;e<m.E.size();e++){auto&ed=m.E[e];int a=ed.x,ae=ed.xe,b=ed.y,be=ed.ye;if(pos[a]>pos[b]){swap(a,b);swap(ae,be);}
    int L=s.lev[e];double l=hi[s.ord[L]];int free_=0;
    auto iv=[&](int c,int end,double&p,double&q){if(m.isJ[c]){p=q=lo[c];return;}if(s.rig[c]==end){p=q=s.top[c]?hi[c]:lo[c];}else{double d=MARGIN*(hi[c]-lo[c]);p=lo[c]+d;q=hi[c]-d;free_++;}};
    double p,q,r,t;iv(a,ae,p,q);iv(b,be,r,t);
    double g=max(0.0,max(l-q,r-l)-min(l-p,t-l));
    if(L<pos[a]||L>=pos[b])g+=0.3+0.02*(L<pos[a]?pos[a]-L:L-pos[b]+1);
    if(!free_&&max(fabs(l-p),fabs(r-l))>1e-9)g+=0.2;
    if(per)(*per)[e]=g;C+=g*(WT.empty()?1:WT[e]);}
  if(TAU>=0){int b=ROOTB;double N=0;for(double v:m.tot)N+=v;double t=TAU*N,g;double d=MARGIN*(hi[b]-lo[b]);
    if(s.rig[b]==0)g=max(0.0,max(lo[b]+d-t,t-(hi[b]-d)));else{if(getenv_free)g=1;else{double r=s.top[b]?hi[b]:lo[b];g=max(0.0,fabs(r-t)-0.02*N);}}C+=2*g;}
  return C;}
static bool solve(const Model&m,int iters,State&s){int nE=m.E.size();assert(nE==m.B-1);
  // start: depth first order of the block tree, levels by sorted midpoints
  vector<vector<int>>adj(m.B);for(auto&e:m.E){adj[e.x].push_back(e.y);adj[e.y].push_back(e.x);}
  s.ord.clear();vector<char>seen(m.B);int root=rng()%m.B;function<void(int)>d=[&](int v){seen[v]=1;s.ord.push_back(v);vector<int>a=adj[v];shuffle(a.begin(),a.end(),rng);for(int u:a)if(!seen[u])d(u);};d(root);
  s.fr.assign(m.B,1);s.rig.assign(m.B,1);s.top.assign(m.B,0);for(int b=0;b<m.B;b++){s.rig[b]=rng()%2;s.top[b]=rng()%2;}
  // arm ends have no edge: pin that end
  vector<int>hasEnd1(m.B);for(auto&e:m.E){if(e.xe==1&&!m.isJ[e.x])hasEnd1[e.x]=1;}
  for(int b=0;b<m.B;b++)if(!m.isJ[b]&&!hasEnd1[b])s.rig[b]=1;
  auto relevel=[&](State&z){vector<int>pos(m.B);for(int i=0;i<m.B;i++)pos[z.ord[i]]=i;vector<pair<int,int>>v;for(int e=0;e<nE;e++)v.push_back({pos[m.E[e].x]+pos[m.E[e].y],e});sort(v.begin(),v.end());z.lev.assign(nE,0);for(int i=0;i<nE;i++)z.lev[v[i].second]=i;};
  relevel(s);vector<double>lo(m.B),hi(m.B),per(nE);WT.assign(nE,1);double C=cost(m,s,lo,hi,&per);double T0=0.3;
  for(int it=0;it<iters;it++){if(C<1e-9)return true;
    if(it%1500==1499){double mx=0;for(int e=0;e<nE;e++){if(per[e]>1e-9)WT[e]+=0.3;mx=max(mx,WT[e]);}if(mx>8)for(auto&w:WT)w=1+(w-1)*0.6;C=cost(m,s,lo,hi,&per);}double T=T0*pow(3e-4/T0,(double)it/iters);State z=s;int mv=rng()%100;
    if(mv<8){int i=rng()%m.B,j=rng()%m.B,len=1+rng()%6;if(i+len<=m.B){vector<int>seg(z.ord.begin()+i,z.ord.begin()+i+len);z.ord.erase(z.ord.begin()+i,z.ord.begin()+i+len);if(rng()%3==0)reverse(seg.begin(),seg.end());j%=z.ord.size()+1;z.ord.insert(z.ord.begin()+j,seg.begin(),seg.end());if(rng()%2)relevel(z);}}
    else if(mv<25){int i=rng()%m.B,j=rng()%2?rng()%m.B:min(m.B-1,max(0,i+(int)(rng()%7)-3));int v=z.ord[i];z.ord.erase(z.ord.begin()+i);z.ord.insert(z.ord.begin()+j,v);if(rng()%2)relevel(z);}
    else if(mv<55){ // fix a bad edge: swap its level with another
      int e=rng()%nE;for(int t=0;t<20&&per[e]<1e-9;t++)e=rng()%nE;int f=rng()%nE;if(rng()%2){int want=z.lev[e]+(int)(rng()%5)-2;for(int g=0;g<nE;g++)if(z.lev[g]==want)f=g;}swap(z.lev[e],z.lev[f]);}
    else if(mv<80){int b=rng()%m.B;z.fr[b]=min(6.0,max(0.15,z.fr[b]*exp((U01()-.5)*1.2)));}
    else if(mv<90){int b=rng()%m.B;z.top[b]^=1;}
    else{int b=rng()%m.B;if(rng()%3==0&&ROOTB>=0)b=ROOTB;if(hasEnd1[b]||b==ROOTB)z.rig[b]^=1;}
    double D=cost(m,z,lo,hi,0);if(D<C||U01()<exp((C-D)/T)){s=z;C=cost(m,s,lo,hi,&per);}}
  return C<1e-9;}

static Sk shape(const string&n,int J){Sk s{J,{}};if(n=="path")for(int i=1;i<J;i++)s.E.push_back({i-1,i});
  else if(n=="bin")for(int i=1;i<J;i++)s.E.push_back({(i-1)/2,i});
  else if(n=="tri"){int h=J==4?1:J==10?2:3;s.J=1;function<void(int,int)>g=[&](int p,int d){int v=s.J++;s.E.push_back({p,v});if(d<h){g(v,d+1);g(v,d+1);}};for(int i=0;i<3;i++)g(0,1);}
  else{vector<int>d(J);for(int i=1;i<J;i++){int p;do p=rng()%i;while(d[p]>=3);d[p]++;d[i]++;s.E.push_back({p,i});}}return s;}
// root.cpp: which positions can the root of a rooted skeleton take in a rough labelling (LONG_ARMS_3.md section 1)?
// The root is the free end of stretch J-1 (first arm at junction 0). Stretches: J-1 skeleton edges, then the arms.
// usage: root shape J k tries iters seed lengths(comma list, or -) tau...
int main(int c,char**v){string n=v[1];int J=atoi(v[2]),k=atoi(v[3]),tries=atoi(v[4]),iters=atoi(v[5]),seed=atoi(v[6]);
  if(string(v[7])!="-"){stringstream q(v[7]);string x;while(getline(q,x,','))LENS.push_back(stod(x));}
  if(getenv("MARGIN"))MARGIN=atof(getenv("MARGIN"));
  Sk s=shape(n,J);Model m=build(s,k,k,0);ROOTB=m.segs[J-1].back();
  for(int i=8;i<c;i++){TAU=atof(v[i]);rng.seed(seed+i);int found=0;for(int t=0;t<tries&&!found;t++){State st;if(solve(m,iters,st))found=t+1;if(found&&getenv("TYPE")){printf("TYPE");for(int x:st.ord)printf(" %d",x);printf(" |");for(int x:st.lev)printf(" %d",x);printf(" |");for(int x:st.rig)printf(" %d",x);printf(" |");for(int x:st.top)printf(" %d",x);puts("");}if(found&&getenv("DUMP")){double N=0;for(double x:m.tot)N+=x;vector<double>len(m.B,0);for(auto&c:m.segs){double s_=0;for(int b:c)s_+=st.fr[b];for(int b:c)len[b]=m.tot[m.stretch[c[0]]]*st.fr[b]/s_;}
      for(int b:st.ord){const char*nm3[]={"R","A","B"};const char*nm7[]={"x","y","R","X1","X2","Y1","Y2"};const char**nm=m.segs.size()==3?nm3:nm7;if(m.isJ[b]){int j=0,c_=0;for(int i=0;i<m.B;i++)if(m.isJ[i]){if(i==b)j=c_;c_++;}printf(" %s",j==0?"[u]":j==1?"[v]":"[w]");}else{int k_=0;for(size_t i=0;i<m.segs[m.stretch[b]].size();i++)if(m.segs[m.stretch[b]][i]==b)k_=i;printf(" %s.%d(%.2f)",nm[m.stretch[b]],k_,len[b]);}}puts("");}}
    printf("%s J=%d k=%d tau=%.3f %s\n",n.c_str(),J,k,TAU,found?("yes "+to_string(found)).c_str():"NO");fflush(stdout);}
  return 0;}
