// Theorems 2 (ii), 3 and 6 of new_trees_B_26dec.md: whole trees, joined by Lemma 1 of the text, tested from the
// definition (numbers 0..N-1 once, lengths 1..N-1 once; alpha: one threshold separates the ends of every edge).
// Usage: builds what seed count      what = t2 | t3 | t6opp | t6same | damage
#include "lab.h"
#include <numeric>
#include <set>
struct G{int n=0;vector<pair<int,int>> e;vector<int> f;};           // a tree with numbers
static bool graceful(const G&g){if((int)g.f.size()!=g.n||(int)g.e.size()!=g.n-1)return false;vector<char>a(g.n),b(g.n);for(int x:g.f){if(x<0||x>=g.n||a[x])return false;a[x]=1;}for(auto&p:g.e){int l=abs(g.f[p.first]-g.f[p.second]);if(l<1||b[l])return false;b[l]=1;}
 vector<int>q(g.n);iota(q.begin(),q.end(),0);function<int(int)>r=[&](int x){return q[x]==x?x:q[x]=r(q[x]);};for(auto&p:g.e){int x=r(p.first),y=r(p.second);if(x==y)return false;q[x]=y;}return true;}
static bool alpha(const G&g){int lo=-1,hi=g.n;for(auto&p:g.e){int x=g.f[p.first],y=g.f[p.second];lo=max(lo,min(x,y));hi=min(hi,max(x,y));}return lo<hi;}
// random graceful tree on b nodes, node = its number
static G rgrace(int b){for(;;){G g;g.n=b;g.f.resize(b);iota(g.f.begin(),g.f.end(),0);vector<int>q(b);iota(q.begin(),q.end(),0);function<int(int)>r=[&](int x){return q[x]==x?x:q[x]=r(q[x]);};bool ok=true;
  for(int k=b-1;k>=1&&ok;k--){vector<int>c;for(int i=0;i+k<b;i++)if(r(i)!=r(i+k))c.push_back(i);if(c.empty()){ok=false;break;}int i=c[rnd(0,c.size()-1)];q[r(i)]=r(i+k);g.e.push_back({i,i+k});}if(ok)return g;}}
static G ralpha(int s,int h){int b=s+h;G g;g.n=b;g.f.resize(b);iota(g.f.begin(),g.f.end(),0); // a random staircase (caterpillar), then random slides of single edges
 int i=0,j=b-1;g.e.push_back({i,j});while(i<s-1||j>s){if(i==s-1||(j>s&&rnd(0,1)))j--;else i++;g.e.push_back({i,j});}
 for(int z=0;z<6*b;z++){int x=rnd(0,g.e.size()-1),k=g.e[x].second-g.e[x].first;vector<int>q(b);iota(q.begin(),q.end(),0);function<int(int)>r=[&](int x){return q[x]==x?x:q[x]=r(q[x]);};for(size_t y=0;y<g.e.size();y++)if((int)y!=x)q[r(g.e[y].first)]=r(g.e[y].second);vector<int>c;for(int i=max(0,s-k);i<s&&i+k<b;i++)if(r(i)!=r(i+k))c.push_back(i);int i=c[rnd(0,c.size()-1)];g.e[x]={i,i+k};}return g;}
static ll joins=0,refused=0;static int damage=0;static ll wrong=0;
// Lemma 1: outer A (places), x at depth d; inner B with y at distance d from an end. If balpha: y's side is turned high.
// returns the joined tree; nodes of B keep their names, nodes of A come after them
static G join(const Tree&t,const vector<int>&pl,int x,const G&B,int y,bool balpha){int sd=t.side[x],s=t.sz[sd],d=s-1-pl[x],b=B.n;d+=damage;G R;R.n=b+t.n;R.e=B.e;R.f=B.f;joins++;
 bool low=false;if(balpha&&b>1)for(auto&p:B.e)if((p.first==y&&B.f[p.second]>B.f[y])||(p.second==y&&B.f[p.first]>B.f[y]))low=true; // clause 2: y's side is to be high
 if(R.f[y]!=b-1-d||low){for(int&v:R.f)v=b-1-v;if(R.f[y]!=b-1-d&&!damage){printf("JOIN NOT APPLICABLE\n");refused++;}}
 if(balpha){for(auto&p:B.e){if((p.first==y&&R.f[p.second]>R.f[y])||(p.second==y&&R.f[p.first]>R.f[y])){puts("SIDE");wrong++;}}}
 for(int&v:R.f)v+=s;for(int v=0;v<t.n;v++)R.f.push_back(t.side[v]==sd?pl[v]:R.n-1-pl[v]);for(int v=0;v<t.n;v++)for(int u:t.ad[v])if(u>v)R.e.push_back({b+v,b+u});R.e.push_back({y,b+x});return R;}
static bool irregular(const string&w){return w.find("111111")==string::npos&&w.find("202020")==string::npos&&w.find("020202")==string::npos;}
// condition (M) from the text
static bool condM(const Tree&t){int L=t.sp.size();set<int>nf{t.sp[0],t.sp[L-1]};if(t.ad[t.sp[0]].size()==1){nf.insert(t.sp[1]);nf.insert(t.sp[2]);}if(t.ad[t.sp[L-1]].size()==1){nf.insert(t.sp[L-2]);nf.insert(t.sp[L-3]);}bool k[2][2]={};for(int v=0;v<t.n;v++)if(!nf.count(v))k[t.side[v]][t.ad[v].size()!=2]=1;return(k[0][0]&&k[0][1])||(k[1][0]&&k[1][1]);}
// class C from the text (n>=16, colour condition); exc = exceptional node or -1
static bool classC(const Tree&t,int&exc){if(t.n<16)return false;vector<int> path;for(int v=0;v<t.n;v++)if(t.ad[v].size()>3)return false;
 vector<int>in;for(int u:t.sp)if(t.ad[u].size()>1)in.push_back(u);int c=0,best[2]={0,0},cur[2]={0,0};for(size_t i=1;i+1<in.size();i++){int u=in[i];if(t.ad[u].size()==2){if(++c==3)return false;}else c=0;if(t.ad[u].size()==2)for(int s=0;s<2;s++){cur[s]+=t.side[u]==s?1:-1;if(cur[s]<0)cur[s]=0;best[s]=max(best[s],cur[s]);}}
 int two=0;exc=-1;for(int v=0;v<t.n;v++)if(t.ad[v].size()==2){two++;exc=v;}if(two!=1)exc=-1;return min(best[0],best[1])<=2;}
static ll big=0;
static bool pairlab(const string&w,Word*W,int p,int q,vector<int>&o){string v(w.rbegin(),w.rend());for(int k=0;k<12;k++){if(solve(w,p,q,o,0,W))return true;vector<int>r;if(solve(v,q,p,r)){ // read backwards
   vector<int> st;int c=0;for(char x:v){st.push_back(c);c+=x-'0'+1;}o.clear();int L=w.size();for(int i=0;i<L;i++)for(int z=0;z<w[i]-'0'+1;z++)o.push_back(r[st[L-1-i]+z]);return true;}}KMAX=17;bool z=false;for(int k=0;k<5&&!z;k++)z=solve(w,p,q,o,0,W);KMAX=12;return z;}
struct Pc{Tree t;string w;};
// a piece O of class C with a node x that can be on depth p; mode 0 any non-exceptional, 1 exceptional, 2 exactly 6 nodes in x's colour, 3 smallest colour
static bool pieceC(int mode,int p,Tree&t,int&x,vector<int>&pl){for(int tr=0;tr<200000;tr++){string w;if(mode==1){w=string(rnd(7,11),'1');int k=rnd(0,2),i=rnd(1,w.size()-2);if(k==0){w[0]='0';}else {w[0]='0';w.back()='0';w[i]='0';}}else w=rword(rnd(16,mode==3||mode==2?17:22),true);
  t=wtree(w);int e;if(!classC(t,e))continue;if(mode==1){if(e<0)continue;x=e;}else{x=rnd(0,t.n-1);if(x==e)continue;}int s=t.sz[t.side[x]];if(p>s-1)continue;if(mode==2&&s!=6)continue;if(mode==3&&s!=5)continue;if(mode==1&&((s-1-p)%2||s%2==0)){printf("EXC PARITY\n");return false;}
  if(find_lab(t,{{x,s-1-p}},pl,60,3000))return true;printf("PLACE NOT FOUND %s x=%d depth %d\n",w.c_str(),x,p);return false;}return false;}
static int ptab(int q,bool exc){return q>=5?0:q==4?2:q==3?2:q==2?4:q==1?2:exc?6:5;}
ll built=0,alph=0,open_=0;map<string,ll> K;static int mx=0;
static void check(const G&g,bool a){built++;mx=max(mx,g.n);if(!graceful(g)){wrong++;puts("WRONG");}if(a){alph++;if(!alpha(g)){wrong++;puts("NOT ALPHA");}}}
static void inner(int d,bool al,G&B,int&y,int cap){if(al){int s=d+1+rnd(0,3),h=rnd(max(1,(s+2)/3),s+4);if(rnd(0,1)){B=ralpha(h,s);y=B.n-1-d;}else{B=ralpha(s,h);y=d;}}else{int b=rnd(d+1,max(d+1,min(cap,2*d+6)));B=rgrace(b);y=rnd(0,1)?d:b-1-d;}
 vector<int> pm(B.n);iota(pm.begin(),pm.end(),0);shuffle(pm.begin(),pm.end(),rng);G C;C.n=B.n;C.f.resize(B.n);for(int v=0;v<B.n;v++)C.f[pm[v]]=B.f[v];for(auto&e:B.e)C.e.push_back({pm[e.first],pm[e.second]});y=pm[y];B=C;}
static void t3(int it){int qq=it%6;int mode=(it/6)%3; // qq=0: d=G-1
 string w;Tree t;do{w=rword(it%4<2?rnd(19,20):rnd(21,60));t=wtree(w);}while(!condM(t)||(t.n<21&&((w.size()&1)!=(size_t)(it/2%2))));int L=w.size(),sb=t.side[t.sp[L-1]],g=t.sz[sb];int q=qq<5?qq:rnd(5,g-1),d=g-1-q;bool exc=mode==1;int p=ptab(q,exc);bool al=it%3==0;
 Word W(w);vector<int>pa;if(!pairlab(w,&W,p,q,pa)){open_++;printf("OPEN %s (%d,%d)\n",w.c_str(),p,q);return;}
 G B;int y;inner(d,al,B,y,2*g);G R=join(t,pa,t.sp[L-1],B,y,al);Tree o;int x;vector<int>po;int m=mode==1?1:q==0?2:rnd(0,1)?0:(p<=4?3:0);if(!pieceC(m,p,o,x,po)){open_++;return;}
 G F=join(o,po,x,R,B.n+t.sp[0],al);check(F,al);if(B.n==0)return;K["q="+to_string(qq)+(qq==5?"+":"")]++;K[string("x' ")+(m==1?"exceptional":m==2?"6 of its colour":m==3?"5 of its colour":"any")]++;K[sb?"ends on two sides":"ends on one side"]++;if(o.n+B.n<t.n)K["outer+inner smaller than the middle"]++;}
static void t2(int it){bool al=it%2;G R;int y,d;int steps=it%3==0?1:rnd(2,6);int n=rnd(30,60);R.n=0;int shr=0,prevn=0;
 for(int i=0;i<steps;i++){string w;Tree t;do{w=rword(n);t=wtree(w);}while(!condM(t));int L=w.size(),g=t.sz[t.side[t.sp[L-1]]];if(i==0){d=it%3==0?g-1:rnd(0,g-1);inner(d,al,R,y,2*g);}else d=min(R.f[y],R.n-1-R.f[y]);
  if(d>g-1){printf("D TOO BIG\n");wrong++;return;}int q=g-1-d;bool exc=false;int p=ptab(q,exc);Word W(w);vector<int>pa;if(!pairlab(w,&W,p,q,pa)){open_++;printf("OPEN %s (%d,%d)\n",w.c_str(),p,q);return;}
  int b=R.n;R=join(t,pa,t.sp[L-1],R,y,al);y=b+t.sp[0];int e=min(R.f[y],R.n-1-R.f[y]);if(e!=p){puts("DISTANCE");wrong++;}if(i&&t.n<prevn)shr++;prevn=t.n;n=max(19,rnd(n-14,n+1));}
 d=min(R.f[y],R.n-1-R.f[y]);Tree o;int x;vector<int>po;if(!pieceC(it%2?2:0,d,o,x,po)){open_++;return;}int b=R.n;R=join(o,po,x,R,y,al);
 // one more step by (i): any node of the last piece whose colour is small enough in the whole tree is too rare; take a big caterpillar only when it fits
 (void)b;K["steps to a smaller piece"]+=shr+1;K["last piece has 6 of x's colour, depth "+to_string(d)]+=(o.sz[o.side[x]]==6);check(R,al);}
// Theorem 2 by (i) with lobsters of Theorem 4, hung by the last spine node (it takes the place asked: q>=1 with the first on 1..4, or turned over)
static void t2i(int it){bool al=it%2;G R;int y=0;Tree pt;int pb=0;int n=rnd(19,24);for(int i=0;i<4;i++){string w;Tree t;do{w=rword(n);t=wtree(w);}while(!condM(t));int L=w.size(),xb=t.sp[L-1],g=t.sz[t.side[xb]],d;
  if(i==0){d=rnd(0,1)?g-1:rnd(0,g-1);inner(d,al,R,y,2*g);}else{vector<int>c;for(int v=0;v<pt.n;v++){int col=pt.sz[pt.side[v]]+(pt.side[v]==0?pb&0xffff:pb>>16);if(col<=g)c.push_back(v);}if(c.empty()){n+=2;i--;continue;}y=R.n-pt.n+c[rnd(0,c.size()-1)];d=min(R.f[y],R.n-1-R.f[y]);if(d>g-1){puts("TOO DEEP");wrong++;return;}}
  int q=g-1-d;vector<int>o;bool ok=false;Word W(w);bool same=t.side[xb]==0;for(int k=0;k<4&&!ok;k++){int p=1+(k+it)%4;if(p==q&&same)continue;ok=q?pairlab(w,&W,p,q,o):pairlab(w,&W,t.sz[0]-1-p,0,o);}if(!ok){open_++;printf("OPEN %s last on %d\n",w.c_str(),q);return;}
  // sizes of the two colours inside, seen from the new piece: pb = inner nodes with the colour of its side 0 (low half) and side 1
  int inn=R.n;vector<vector<int>>ad(inn);for(auto&e:R.e){ad[e.first].push_back(e.second);ad[e.second].push_back(e.first);}vector<int>cc(inn,-1),st{y};cc[y]=1-t.side[xb];int cn[2]={0,0};while(!st.empty()){int u=st.back();st.pop_back();cn[cc[u]]++;for(int z:ad[u])if(cc[z]<0){cc[z]=1-cc[u];st.push_back(z);}}
  R=join(t,o,xb,R,y,al);pt=t;pb=cn[0]|(cn[1]<<16);n=(int)(n*1.0)+rnd(24,40);if(n>75)break;}
 check(R,al);}
// ---- Theorem 6
static ll byc=0,bys=0;
static bool stack4(Word&W,int p,int q,vector<int>&out){int L=W.L;vector<int>c2(L);iota(c2.begin(),c2.end(),0);
 for(int m=3;m<=4;m++){for(int tr=0;tr<(m==3?40000:400000);tr++){vector<int>cut{0,L};while((int)cut.size()<m+1){int c=rnd(1,L-1);if(find(cut.begin(),cut.end(),c)==cut.end())cut.push_back(c);}sort(cut.begin(),cut.end());vector<int>o(m),sg(m-1);iota(o.begin(),o.end(),0);iota(sg.begin(),sg.end(),0);shuffle(o.begin(),o.end(),rng);shuffle(sg.begin(),sg.end(),rng);
   vector<array<int,2>>off(m);vector<int>miss;int a=0,b=0;for(int k=0;k<m;k++){int P=o[k];if(k)miss.push_back(a+b-1);off[P]={a,b};a+=W.cnt(cut[P],cut[P+1]-1,0);b+=W.cnt(cut[P],cut[P+1]-1,1);}
   int f=p-off[0][0];if(f<0||f>=W.cnt(cut[0],cut[1]-1,0))continue;vector<vector<BS>> dummy;vector<BS> st(m);vector<vector<int>> from(m,vector<int>(96,-1));vector<vector<int>> ff(m,vector<int>(96,-1));st[0]=W.M[cut[0]][cut[1]-1][f];
   bool ok=true;for(int i=0;i+1<m&&ok;i++){int s=(cut[i+1]-1)&1,M=miss[sg[i]]-off[i][s]-off[i+1][s^1];int sz=W.cnt(cut[i+1],cut[i+2]-1,s^1);for(size_t e=st[i]._Find_first();e<96;e=st[i]._Find_next(e)){int fi=M-(int)e;if(fi<0||fi>=sz)continue;BS nw=W.M[cut[i+1]][cut[i+2]-1][fi]&~st[i+1];for(size_t z=nw._Find_first();z<96;z=nw._Find_next(z)){from[i+1][z]=e;ff[i+1][z]=fi;}st[i+1]|=nw;}ok=st[i+1].any();}
   if(!ok)continue;int l=q-off[m-1][(L-1)&1];if(l<0||l>=96||!st[m-1][l])continue;vector<int>la(m),fi(m);for(int i=m-1;i>=0;i--){la[i]=l;fi[i]=i?ff[i][l]:f;l=i?from[i][l]:0;}
   out.clear();for(int i=0;i<m;i++){vector<int>r;if(!W.trace(cut[i],cut[i+1]-1,fi[i],la[i],r))return false;Tree x=wtree(W.w.substr(cut[i],cut[i+1]-cut[i]));for(int v=0;v<x.n;v++)out.push_back(r[v]+off[i][(x.side[v]+cut[i])&1]);}return true;}}return false;}
static void t6(int it,bool opp){string w;for(;;){w=rword(opp?rnd(94,106):rnd(60,84));if((w.size()%2==0)!=opp||!irregular(w))continue;Tree t=wtree(w);if(opp?(t.sz[0]>=47&&t.sz[1]>=47):t.sz[0]>=37)break;}
 Tree t=wtree(w);Word W(w);int L=w.size(),A=t.sz[0],g=t.sz[t.side[t.sp[L-1]]],c=opp?23:17;
 for(int k=0;k<4;k++){int p=k&1?A-1-c:c,q=k&2?g-1-c:c;if(!opp&&p==q)q=p==c?p+1:p-1;if(k==3&&it%2){(it%4==1?p:q)=rnd(c,(it%4==1?A:g)-1-c);if(!opp&&p==q)continue;}
  vector<int>pl;if(W.M[0][L-1][p][q]){W.trace(0,L-1,p,q,pl);byc++;}else if(stack4(W,p,q,pl))bys++;else{open_++;printf("OPEN %s A=%d G=%d (%d,%d)\n",w.c_str(),A,g,p,q);continue;}
  if(!alphaplaces(t,pl)||pl[t.sp[0]]!=p||pl[t.sp[L-1]]!=q){wrong++;puts("BAD PIECE");}
  int d=g-1-q;bool al=(it+k)%2;G B;int y;inner(d,al,B,y,2*g);G R=join(t,pl,t.sp[L-1],B,y,al);
  // P: any alpha-labelled tree with a node on depth p of its side
  int s=p+1+rnd(0,3),h=rnd(max(1,s/2),s+3);G P=ralpha(s,h);Tree o;for(int v=0;v<P.n;v++)o.add(v<s?0:1);for(auto&e:P.e)o.edge(e.first,e.second);vector<int>po(P.n);for(int v=0;v<P.n;v++)po[v]=v<s?v:P.n-1-v;int x=s-1-p;
  G F=join(o,po,x,R,B.n+t.sp[0],al);check(F,al);K["corner "+to_string(k)]++;}}

int main(int a,char**v){string m=v[1];rng.seed(atoi(v[2])*7919+17);int c=atoi(v[3]);BMAX=m[1]=='6'?12:11;
 if(m=="damage"){int ref=0;for(int i=0;i<c;i++){string w=rword(19);Tree t=wtree(w);Word W(w);int L=w.size(),g=t.sz[t.side[t.sp[L-1]]];vector<int>o;int q=rnd(1,g-2);if(!pairlab(w,&W,q==2?4:2,q,o))continue;built++;G B;int y;inner(g-1-q,false,B,y,2*g);int l=min(B.f[y],B.n-1-B.f[y]);vector<int>c;for(int v=0;v<B.n;v++)if(min(B.f[v],B.n-1-B.f[v])!=l)c.push_back(v);if(c.empty()){built--;continue;}y=c[rnd(0,c.size()-1)];damage=1; // y at another distance: the join must be refused by the test
   G R=join(t,o,t.sp[L-1],B,y,false);damage=0;if(!graceful(R))ref++;}printf("damage: %lld joins at a node of B with another distance, refused %d\n",built,ref);return 0;}
 for(int i=0;i<c;i++){if(m=="t3")t3(i);else if(m=="t2")t2(i);else if(m=="t2i")t2i(i);else t6(i,m=="t6opp");}
 printf("%s: trees built %lld (alpha form %lld), largest %d nodes, joins %lld; open %lld wrong %lld refused %lld",m.c_str(),built,alph,mx,joins,open_,wrong,refused);if(m[1]=='6')printf("; middle by cuts %lld, by stacks of 3 or 4 pieces %lld",byc,bys);puts("");for(auto&k:K)printf("   %s: %lld\n",k.first.c_str(),k.second);}
