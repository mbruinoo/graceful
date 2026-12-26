// Referee A: follow MIDDLE.md sections 2 to 6 literally on long words, build the whole alpha labelling, test it from the definition.
// Near the end (section 6) the layout comes from endA's reading (letters near the ends of the window only), carried over to the real sizes.
#define main endmain
#include "endA.cpp"
#undef main
static mt19937 R_(1);
typedef vector<int> V; // place of every node, in the order of Tree::word
static V turnV(const string&w,int s,V v){Tree t;t.word(w,s);int z[2];sides(w,s,z);for(int i=0;i<t.n;i++)v[i]=z[t.side[i]]-1-v[i];return v;}
static V rev_(const string&w,const V&v){ // v belongs to the reversed word; return places for w
  string r(w.rbegin(),w.rend());V o;vector<int>st;int k=0;for(char c:r){st.push_back(k);k+=1+(c-'0');}for(int i=(int)w.size()-1;i>=0;i--)for(int j=0;j<=w[w.size()-1-i]-'0';j++)o.push_back(v[st[i]+j]);return o;}
// block: x and y fill the lowest places, sums 0..k-3, first of x on p, last of y on q
struct Blk{Tree t;int z[2],k,lv,fu,p,q;unsigned us,up[2];V pl;long cnt;
  bool go(int v){if(v==k)return true;if(++cnt>3000)return false;int s=t.side[v],lo=0,hi=z[s]-1;if(v==fu)lo=hi=p;if(v==lv)lo=hi=q;for(int x=lo;x<=hi;x++){if(up[s]>>x&1)continue;if(v!=fu&&t.side[fu]==s&&x==p)continue;if(v!=lv&&t.side[lv]==s&&x==q)continue;int g=-1;if(t.par[v]>=0){g=pl[t.par[v]]+x;if(g>k-3)break;if(us>>g&1)continue;us|=1u<<g;}up[s]|=1u<<x;pl[v]=x;if(go(v+1))return true;up[s]&=~(1u<<x);if(g>=0)us&=~(1u<<g);}return false;}
  bool run(const string&x,int s0,const string&y,int sy,int P,int Q){t=Tree();t.word(x,s0);int a=t.sp.size();fu=t.sp[0];t.word(y,sy);lv=t.sp.back();k=t.n;int y2[2];sides(x,s0,z);sides(y,sy,y2);z[0]+=y2[0];z[1]+=y2[1];p=P;q=Q;if(p>=z[t.side[fu]]||q>=z[t.side[lv]]||(t.side[fu]==t.side[lv]&&p==q))return false;us=up[0]=up[1]=0;pl.assign(k,-1);cnt=0;(void)a;return go(0);}};
struct BSet{map<pair<int,int>,V> m;};
static map<string,BSet> bsets;
static const BSet& blocks(const string&x,int s0,const string&y,int sy,int P,int Q){string key=x+"|"+y+char('0'+s0*2+sy)+to_string(P)+","+to_string(Q);auto it=bsets.find(key);if(it!=bsets.end())return it->second;BSet&S=bsets[key];
  Blk b;b.cnt=0;if(true){b.t.word(x,s0);int a=b.t.sp.size();b.fu=b.t.sp[0];int lx=b.t.sp.back();b.t.word(y,sy);b.lv=b.t.sp.back();int fy=b.t.sp[a];b.k=b.t.n;int y2[2];sides(x,s0,b.z);sides(y,sy,y2);b.z[0]+=y2[0];b.z[1]+=y2[1];if(P>=b.z[b.t.side[b.fu]]||Q>=b.z[b.t.side[b.lv]])return S;if(b.t.side[b.fu]==b.t.side[b.lv]&&P==Q)return S;b.us=b.up[0]=b.up[1]=0;b.pl.assign(b.k,-1);long cnt=0;
    function<void(int)>go=[&](int v){if(++cnt>300000)return;if(v==b.k){S.m.emplace(make_pair(b.pl[lx],b.pl[fy]),b.pl);return;}int s=b.t.side[v],lo=0,hi=b.z[s]-1;if(v==b.fu)lo=hi=P;if(v==b.lv)lo=hi=Q;for(int q=lo;q<=hi;q++){if(b.up[s]>>q&1)continue;int g=-1;if(b.t.par[v]>=0){g=b.pl[b.t.par[v]]+q;if(g>b.k-3)break;if(b.us>>g&1)continue;b.us|=1u<<g;}b.up[s]|=1u<<q;b.pl[v]=q;go(v+1);b.up[s]&=~(1u<<q);if(g>=0)b.us&=~(1u<<g);}};go(0);}
  return S;}
static long fails=0;
// random order search with restarts; sums filled along the tree
struct RS{Tree t;int z[2],P,Q,fi,la;unsigned long us,up[2];V pl;long cnt,lim;
  bool go(int v){if(v==t.n)return true;if(++cnt>lim)return false;int s=t.side[v],b=v?pl[t.par[v]]:0;int c[40],m=0;for(int x=0;x<z[s];x++){if(up[s]>>x&1)continue;if((v==fi&&x!=P)||(v==la&&x!=Q)||(v!=fi&&t.side[fi]==s&&x==P)||(v!=la&&t.side[la]==s&&x==Q))continue;if(v){int g=b+x;if(g>t.n-2||(us>>g&1))continue;}c[m++]=x;}
    for(int i=m-1;i>0;i--)swap(c[i],c[R_()%(i+1)]);for(int i=0;i<m;i++){int x=c[i];unsigned long g=v?1ul<<(b+x):0;us|=g;up[s]|=1ul<<x;pl[v]=x;if(go(v+1))return true;us&=~g;up[s]&=~(1ul<<x);if(cnt>lim)return false;}return false;}
  int run(const string&w,int s,int p,int q,long L){t=Tree();t.word(w,s);sides(w,s,z);P=p;Q=q;fi=0;la=t.sp.back();us=up[0]=up[1]=0;pl.assign(t.n,-1);cnt=0;lim=L;if(fi==la&&p!=q)return 0;return go(0)?1:cnt>lim?-1:0;}};
static bool byblock(const string&w,int s,int P,int Q,int minrest,bool useT,V&o);
static map<string,V> cache;
static bool exact(const string&w,int s,int P,int Q,V&o){string key=w+char('0'+s)+to_string(P)+","+to_string(Q);auto it=cache.find(key);if(it!=cache.end()){o=it->second;return o.size();}
  int n=cntn(w),z[2],e=(s+w.size()+1)&1;sides(w,s,z);RS r;bool ok=false;
  if(n>=19){ok=r.run(w,s,P,Q,20000)==1;if(ok)o=r.pl;if(!ok)ok=byblock(w,s,P,Q,1,false,o);if(!ok){V v;ok=byblock(w,s,z[s]-1-P,z[e]-1-Q,1,false,v);if(ok)o=turnV(w,s,v);}}
  for(int round=0;round<(n>18?12:3)&&!ok;round++){int k=r.run(w,s,P,Q,n<=18?2000000:20000L<<round);if(k==1){o=r.pl;ok=true;break;}if(k==0)break;
    if(n>=12)for(int i=1;i<(int)w.size()&&!ok;i++){string x=w.substr(0,i),y=w.substr(i);if(cntn(x)>24||cntn(y)>24)continue;int zx[2],zy[2];sides(x,s,zx);int sl=(s+i-1)&1;sides(y,sl^1,zy);if(P>=zx[s]||Q<zx[e])continue;for(int d=0;d<zx[sl]&&d<zy[sl^1]&&!ok;d++){RS a,b;if(a.run(x,s,P,zx[sl]-1-d,2000<<round)==1&&b.run(y,sl^1,d,Q-zx[e],2000<<round)==1){o=a.pl;Tree t;t.word(y,sl^1);for(int j=0;j<t.n;j++)o.push_back(b.pl[j]+zx[t.side[j]]);ok=true;}}}}
  if(!ok){o.clear();if(n>=19)fprintf(stderr,"base piece not found: %s side %d pair %d %d (%d nodes) excluded %d\n",w.c_str(),s,P,Q,n,(int)excluded(w,s,P,Q));}cache[key]=o;return ok;}
static bool lab(const string&w,int s,int P,int Q,V&o);
static bool byblock(const string&w,int s,int P,int Q,int minrest,bool useT,V&o){int n=cntn(w);
  for(int tot=2;tot<=10;tot++)for(int i=1;i<tot;i++){int j=tot-i;if(i+j>=(int)w.size())continue;string x=w.substr(0,i),y=w.substr(w.size()-j),m=w.substr(i,w.size()-i-j);int k=cntn(x)+cntn(y);if(k>15||n-k<minrest||(!useT&&n-k>18))continue;int sy=(s+w.size()-j)&1;const BSet&B=blocks(x,s,y,sy,P,Q);
    int zb[2],y2[2];sides(x,s,zb);sides(y,sy,y2);zb[0]+=y2[0];zb[1]+=y2[1];int sx=(s+i-1)&1,s1=sx^1,s2=sy^1,zz[2];sides(m,s1,zz);
    for(auto&e:B.m){int a=zb[sx]-1-e.first.first,c=zb[sy]-1-e.first.second;for(int h=0;h<2;h++){int p1=h?a:a-1,q1=h?c-1:c;if(p1<0||q1<0||p1>=zz[s1]||q1>=zz[s2]||(s1==s2&&p1==q1&&m.size()>1)||(m.size()==1&&p1!=q1))continue;
      if(useT){if(!Tpair(p1,q1,zz[s1],zz[s2],s1==s2)||!tlow(p1,q1,s1==s2)||(n-k<=60&&excluded(m,s1,p1,q1)))continue;}else if(!memo.met(m,p1,q1))continue;
      V v;if(!lab(m,s1,p1,q1,v))continue;int nx=cntn(x);const V&bp=e.second;o.assign(bp.begin(),bp.begin()+nx);Tree t;t.word(m,s1);for(int q=0;q<t.n;q++)o.push_back(v[q]+zb[t.side[q]]);o.insert(o.end(),bp.begin()+nx,bp.end());return true;}}}
  return false;}
// labelling of a piece for a pair of T (or an exact small pair)
static bool lab(const string&w,int s,int P,int Q,V&o){int n=cntn(w),z[2];sides(w,s,z);int e=(s+w.size()+1)&1;if(n<=24)return exact(w,s,P,Q,o);
  if(!Tpair(P,Q,z[s],z[e],s==e)||(n<=60&&excluded(w,s,P,Q)))return false;
  if(!tlow(P,Q,s==e)){V v;if(!lab(w,s,z[s]-1-P,z[e]-1-Q,v))return false;o=turnV(w,s,v);return true;}
  if(P>Q){string r(w.rbegin(),w.rend());V v;if(!lab(r,e,Q,P,v))return false;o=rev_(w,v);return true;}
  // cut
  for(int i=1;i<(int)w.size();i++){string x=w.substr(0,i);int k=cntn(x);if(k>16||n-k<19)break;int y[2];sides(x,s,y);int sl=(s+i-1)&1,g=y[e];if(Q-g<0||P>=y[s])continue;string b=w.substr(i);int zz[2];sides(b,sl^1,zz);
    for(int d=0;d<=4;d++){if(d>=y[sl])break;if(!Tpair(d,Q-g,zz[sl^1],zz[e],(sl^1)==e)||!tlow(d,Q-g,(sl^1)==e))continue;if(n-k<=60&&excluded(b,sl^1,d,Q-g))continue;Ex ex;if(ex.run(x,s,P,y[sl]-1-d,3000)!=1)continue;V v;if(!lab(b,sl^1,d,Q-g,v))continue;o=ex.pl;Tree t;t.word(b,sl^1);for(int j=0;j<t.n;j++)o.push_back(v[j]+y[t.side[j]]);return true;}}
  // block
  if(Q<=14&&byblock(w,s,P,Q,n>40?19:19,true,o))return true;
  if(n<=40)return exact(w,s,P,Q,o);return false;}
struct Plan{vector<int>cut;vector<int>lay;V P,Q;bool core=false;CoreSol cs;string how;};
static bool coreLab(const string&u,const string&v,const CoreSol&c,V&o){Core k;Tree&t=k.t;int sv=startside(v,1);t.word(u,0);int a=t.sp.size();int fu=t.sp[0],lu=t.sp.back();t.word(v,sv);int ff=t.sp[a],lv=t.sp.back();int y[2];sides(u,0,k.z);sides(v,sv,y);k.z[0]+=y[0];k.z[1]+=y[1];o.assign(t.n,-1);unsigned us=0,up[2]={0,0};
  function<bool(int)>go=[&](int i)->bool{if(i==t.n)return true;int s=t.side[i];for(int x=0;x<k.z[s];x++){if(up[s]>>x&1)continue;if((i==fu&&x!=c.pu)||(i==lu&&x!=c.eu)||(i==ff&&x!=c.fv)||(i==lv&&x!=c.qv))continue;int g=-1;if(t.par[i]>=0){g=o[t.par[i]]+x;if(g>t.n-2||g==c.miss||(us>>g&1))continue;us|=1u<<g;}up[s]|=1u<<x;o[i]=x;if(go(i+1))return true;up[s]&=~(1u<<x);if(g>=0)us&=~(1u<<g);}return false;};return go(0);}
static bool assemble(const string&w,const Plan&pl,V&o){int k=pl.cut.size()-1;vector<string>g(k);vector<array<int,2>>z(k);for(int i=0;i<k;i++){g[i]=w.substr(pl.cut[i],pl.cut[i+1]-pl.cut[i]);sides(g[i],pl.cut[i]&1,z[i].data());}
  auto L=[&](int i){return pl.core&&i==k-1?pl.lay[0]:pl.lay[i];};vector<V>v(k);if(pl.core){V c;if(!coreLab(g[0],g[k-1],pl.cs,c))return false;int a=cntn(g[0]);v[0]=V(c.begin(),c.begin()+a);v[k-1]=V(c.begin()+a,c.end());}
  for(int i=0;i<k;i++){if(v[i].empty()&&!lab(g[i],pl.cut[i]&1,pl.P[i],pl.Q[i],v[i]))return false;int b[2]={0,0};for(int j=0;j<k;j++)if(L(j)<L(i))for(int s=0;s<2;s++)b[s]+=z[j][s];Tree t;t.word(g[i],pl.cut[i]&1);for(int q=0;q<t.n;q++)o.push_back(v[i][q]+b[t.side[q]]);}return true;}
// THE TEST: places fill both sides, sums are 0..n-2 once each, spine ends on p and q
static bool good(const string&w,const V&o,int p,int q){Tree t;t.word(w,0);int z[2];sides(w,0,z);if((int)o.size()!=t.n)return false;vector<char>s[2]={vector<char>(z[0]),vector<char>(z[1])},e(t.n-1);for(int i=0;i<t.n;i++){int c=t.side[i];if(o[i]<0||o[i]>=z[c]||s[c][o[i]]++)return false;if(t.par[i]>=0){int g=o[i]+o[t.par[i]];if(g<0||g>t.n-2||e[g]++)return false;}}return o[t.sp[0]]==p&&o[t.sp.back()]==q;}
static map<string,long> how;static long fromlong=0,bigR=0;
struct W{string w;vector<int>a,b;int n,L;W(const string&x):w(x),a(1),b(1){for(size_t i=0;i<x.size();i++){int l=x[i]-'0';a.push_back(a.back()+(i&1?oth(l):own(l)));b.push_back(b.back()+(i&1?own(l):oth(l)));}L=x.size();n=a[L]+b[L];}};
static bool cutplan(const W&w,int p,int q,Plan&pl){int e=(w.L+1)&1;for(int i=1;i<w.L;i++){int k=w.a[i]+w.b[i];if(k<30||w.n-k<30)continue;int de=w.a[i]-1-p,ep=q-(e?w.b[i]:w.a[i]);if(de<0||ep<0||(min(de,ep)==0&&max(de,ep)>=5))continue;
    int s1=(i+1)&1,s2=i&1;for(int d=1;d<=5;d++){bool f=min(de,ep)==0;if(f!=(d==5))continue;if(s1==0&&d==de)continue;if(s2==e&&d==ep)continue;int zs=s1?w.b[i]:w.a[i];pl=Plan();pl.cut={0,i,w.L};pl.lay={1,2};pl.P={p,d};pl.Q={zs-1-d,ep};pl.how="cut";return true;}}return false;}
// four-piece statement with x = first letter, window letters i..j-1
static bool four(const W&w,int p,int q,int i,int j,Plan&pl,bool&room){auto A=[&](int x,int y){return w.a[y]-w.a[x];};auto B=[&](int x,int y){return w.b[y]-w.b[x];};int q1=q-B(i,j)-B(0,1);room=true;
  if(A(i,j)!=p||q1<0||q1>=B(j,w.L))return false;if(!(p>=B(j,w.L)+B(0,1)+1&&B(i,j)>=A(j,w.L)+A(0,1)+1&&B(1,i)>=A(j,w.L)+A(0,1))){room=false;return false;}
  int v=(j-1)&1,xv=v?B(0,1):A(0,1);int h=q1==0?5:(q1==2?3:2),d2=h-xv;int s=(i-1)&1;auto C=[&](int sd,int x,int y){return sd?B(x,y):A(x,y);};int d1=C(s,0,1)+C(s,j,w.L);
  pl=Plan();pl.cut={0,1,i,j,w.L};pl.lay={2,4,1,3};pl.P={0,A(0,1)+A(j,w.L)-1,C(s^1,i,j)-1-d1,h};pl.Q={0,0,C(v,i,j)-1-d2,q1};pl.how="four";return true;}
// reading 1. 1 = plan, 0 = no room, 2 = near the end (j = last heavy window), -1 = argument breaks
static int reading(const W&w,int p,int q,Plan&pl,int&hI,int&hJ){auto win=[&](int i){int j=i;while(j<w.L&&w.a[j]-w.a[i]<=p)j++;return w.a[j]-w.a[i]>p?j:-1;};int is=-1;
  for(int i=1;i<w.L;i++){int j=win(i);if(j<0||w.b[w.L]-w.b[i]<q+30||w.n-w.a[j]-w.b[j]<30)break;is=i;}if(is<8)return -1;
  bool heavy=false;for(int i=is-6;i<=is;i++)if(w.b[win(i)]-w.b[i]>q)heavy=true;
  if(heavy){hI=-1;for(int i=is-6;i<w.L;i++){int j=win(i);if(j<0)break;if(w.b[j]-w.b[i]>q)hI=i,hJ=j;}return w.n-w.a[hJ]-w.b[hJ]>145?-1:2;}
  bool rm=true;for(int i=is-6;i<=is;i++){int j=win(i);for(int k=j-1;k>=j-4;k--)if(w.a[k]-w.a[i]==p&&w.b[k]-w.b[i]<=q-1){bool r;if(four(w,p,q,i,k,pl,r))return 1;if(r)return -1;rm=false;break;}}return rm?-1:0;}
// near the end: endA's layout from letters read near the window's ends only
static bool nearplan(const W&w,int p,int q,int I,int J,Plan&pl){int rn=w.n-w.a[J]-w.b[J];
  for(int k:{3,5,7,9,11}){for(int full=rn<=26?1:0;full>=0;full--){St s;s.S=w.w.substr(0,k);s.Fe=w.w.substr(I-k,k);s.W=w.w.substr(I,k);s.E=w.w.substr(J-k,k);string r=w.w.substr(J);RSYM=0;if(full)s.Rs=r;else{if(rn>=36&&k<=6)RSYM=36,raLo=rbLo=12,raHi=rbHi=97;int m=min(k,(int)r.size()/3);s.Rs=r.substr(0,m);s.Re=r.substr(r.size()-min(m,2));}
      s.sI=I&1;s.sJ=(J-1)&1;s.da=w.a[J]-w.a[I]-p;s.db=w.b[J]-w.b[I]-q;s.r[0]=w.a[w.L]-w.a[J];s.r[1]=w.b[w.L]-w.b[J];Ctx c;if(!build(c,s)){printf("BUILD REFUSED a real word %s\n",show(s).c_str());exit(1);}
      Hit h;if(!closes(c,&h)){RSYM=0;continue;}int val[6]={w.a[I],w.b[I],p,q,s.r[0],s.r[1]};auto ev=[&](const F&f){int v=f.c;for(int i=0;i<6;i++)v+=f.k[i]*val[i];return v;};
      pl=Plan();for(int b:h.cut){auto&x=c.b[b];int pos=x.ch==0?x.pos:x.ch==1?I-(int)s.Fe.size()+x.pos:x.ch==2?J-(int)s.E.size()+x.pos:w.L-(int)s.Re.size()+x.pos;pl.cut.push_back(pos);}
      pl.lay=h.core?ctypes[h.type].lay:types[h.type].lay;for(auto&f:h.P)pl.P.push_back(ev(f));for(auto&f:h.Q)pl.Q.push_back(ev(f));pl.core=h.core;pl.cs=h.cs;pl.how=string("near ")+(h.core?"core":"stack")+to_string(pl.cut.size()-1)+(RSYM?" sym":"");RSYM=0;return true;}}
  return false;}
static string gen(int n,int kind){string s;int T=0;auto add=[&](char c)->bool{s+=c;if(!legalTail(s)){s.pop_back();return false;}T+=1+(c-'0');return true;};int per=3+R_()%7;string P;for(int i=0;i<per;i++)P+=char('0'+R_()%3);int c=0;
  while(T<n){int k=kind;if(kind==5)k=R_()%5;if(kind==6)k=T<n/2?1:2;int m=1+R_()%(kind==5?120:n);for(;m>0&&T<n;m--,c++){bool ok=false;
      if(k==0)ok=add('0'+R_()%3);else if(k==1||k==2){bool two=((s.size()&1)==(size_t)(k==1?0:1));ok=add(two?'2':'0');}/*slope: legs on one side*/ else if(k==3)ok=add('1');else ok=add(P[c%per]);
      if(!ok){char x='0'+R_()%3;for(int t=0;t<3&&!add(x);t++)x=x=='2'?'0':x+1;}}}
  return s;}
int main(int c,char**v){int words=atoi(v[1]),n=atoi(v[2]),C=atoi(v[3]),per=atoi(v[4]);R_.seed(atoi(v[5]));int mode=c>6?atoi(v[6]):0;BIG=BIGF=min(700,C*2/3);addtypes();buildx();long pairs=0,built=0,wrong=0,gap=0,nolab=0,cutonly=0,same=0;
  for(int t=0;t<words;t++){if(bsets.size()>4000)bsets.clear();if(cache.size()>200000)cache.clear();
    int kind=t%7;W w(gen(n,kind));if(!legal(w.w.substr(0,200)))abort();bool opp=(w.L&1)==0;string rs(w.w.rbegin(),w.w.rend());W r(rs);int A=w.a[w.L],B=opp?w.b[w.L]:A;if(A<2*C+1||B<2*C+1)continue;
    for(int u=0;u<per;u++){int p,q;auto rnd=[&](int S){int k=R_()%6;if(k==0)return C;if(k==1)return S-1-C;return C+(int)(R_()%(S-2*C));};
      if(!opp&&mode>=2)continue;
      if(!opp){p=rnd(A);q=R_()%2?p+(R_()%2?2:-2)*(1+(int)(R_()%2)):rnd(A);if(q<C||q>A-1-C||abs(p-q)<2)continue;same++;}
      else if(mode==0||(mode==1&&u%3==0)){p=rnd(A);q=rnd(B);}
      else if(u%3==1){ // window near the end, heavy by 1 or 2
        int J=w.L-(int)(R_()%(mode<=2?45:12)),I=1+R_()%(w.L/2);p=w.a[J]-w.a[I]-1-(int)(R_()%2);q=w.b[J]-w.b[I]-1-(int)(R_()%2);}
      else{int I=1+R_()%(w.L-2),J=I+1+R_()%(w.L-I);p=w.a[J]-w.a[I]-(int)(R_()%3);q=w.b[J]-w.b[I]+(int)(R_()%9)-4;} // a window somewhere, almost exact
      if(p<C||p>A-1-C||q<C||q>B-1-C)continue;pairs++;
      int P=p,Q=q;bool top=false;if(P+Q<(A+B)/2-1){top=true;P=A-1-p;Q=B-1-q;}
      Plan pl;bool back=false,ok=cutplan(w,P,Q,pl);if(!ok&&cutplan(r,opp?Q:Q,P,pl))ok=back=true;string h=pl.how;if(ok&&mode>=2){cutonly++;continue;}
      if(!ok&&opp){int I,J;int k=reading(w,P,Q,pl,I,J);if(k==0){k=reading(r,Q,P,pl,I,J);back=true;if(k==0){printf("NO ROOM word kind %d n %d p %d q %d\n",kind,w.n,P,Q);gap++;continue;}}
        if(k==-1){printf("BREAKS kind %d n %d p %d q %d back %d\n",kind,w.n,P,Q,back);gap++;continue;}
        if(k==2){const W&x=back?r:w;int a=back?Q:P,b=back?P:Q;if(!nearplan(x,a,b,I,J,pl)){printf("NEAR END open kind %d n %d rest %s I.. %s J.. %s p %d q %d\n",kind,w.n,x.w.substr(J).c_str(),x.w.substr(I-6,12).c_str(),x.w.substr(J-8,8).c_str(),a,b);gap++;continue;}}
        ok=true;}
      if(!ok){printf("NO CUT same side p %d q %d\n",P,Q);gap++;continue;}
      const W&x=back?r:w;V o;if(!assemble(x.w,pl,o)){nolab++;printf("piece not labelled (%s) kind %d\n",pl.how.c_str(),kind);continue;}
      if(back)o=rev_(w.w,o);if(top)o=turnV(w.w,0,o);built++;how[pl.how+(back?" (backwards)":"")]++;if(!good(w.w,o,p,q)){wrong++;printf("WRONG %s\n",pl.how.c_str());}}}
  printf("n about %d, C %d: pairs %ld (same side %ld), built and right %ld, wrong %ld, argument fails %ld, piece not labelled %ld, has a cut (not built) %ld\n",n,C,pairs,same,built-wrong,wrong,gap,nolab,cutonly);for(auto&h:how)printf("   %-28s %ld\n",h.first.c_str(),h.second);}
