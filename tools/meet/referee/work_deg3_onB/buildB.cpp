// whole labellings, built by the two tools from tested pieces, then tested from the definition.  buildB DIR MODE count seed
// MODE step: words of 54..120 nodes, boundary pairs.   MODE cut m: the corollary of section 10, pieces x,y of >= m nodes
#include "rb.h"
struct Bl{vector<signed char> px,py;int a,b;};
static unordered_map<u64,vector<int>> LBx;     // (word,p,q) -> places
static unordered_map<u64,vector<array<short,3>>> dummy;
struct BK{u64 xy;int pq;bool operator==(const BK&o)const{return xy==o.xy&&pq==o.pq;}};struct HB{size_t operator()(const BK&k)const{return (k.xy*0x9E3779B97F4A7C15ull)^(k.pq*0x51ED270B7F4A7C15ull)>>5;}};
static unordered_map<BK,vector<pair<int,int>>,HB> BI;   // -> (index of block, swapped)
struct Raw{string x,y;int sg,p,q,a,b;vector<int>pl;};static vector<Raw>RB;
typedef vector<int> P;                          // places in the order of T(w): letter by letter, front to back
// order of places of a strand read backwards
P revp(const W&w,const P&pl){vector<vector<int>>g;int k=0;for(int c:w){vector<int>h(pl.begin()+k,pl.begin()+k+NN[c]);k+=NN[c];g.push_back(h);}reverse(g.begin(),g.end());P o;for(auto&h:g)o.insert(o.end(),h.begin(),h.end());return o;}
P topp(const T&t,const P&pl){P o(pl);for(int v=0;v<t.n;v++)o[v]=t.cnt[t.side[v]]-1-pl[v];return o;}
struct Ctx{Rnd r;long nsol=0,nst=0,scap=20000;long fuel=0;int depth=0;map<string,bool>dead;Ctx(u64 s):r(s){}
  // places of w with ends p,q
  bool get(const W&w,int p,int q,P&out,bool top=false){int n=nodes(w);if(--fuel<0)return false;T t(w);int s=t.side[t.sp.back()],A=t.cnt[0],C=t.cnt[s];if(p<0||q<0||p>=A||q>=C)return false;if(w.size()==1){if(p!=q||p>=OWN[w[0]])return false;}else if(!s&&p==q)return false;
    if(w.size()==1){int c=w[0];if(c==0)out={0};if(c==1)out={0,0};if(c==2)out={p,0,1-p};if(c==3){vector<int>o;for(int i=0;i<3;i++)if(i!=p)o.push_back(i);out={p,0,o[0],o[1]};}return true;}
    if(excl(t,p,q))return false;
    if(n<=27)for(int z=0;z<4;z++){W v=z&1?rv(w):w;int a=p,b=q;if(z&2)a=A-1-p,b=C-1-q;if(z&1)swap(a,b);auto it=LBx.find(key(code(v),a,b));if(it==LBx.end())continue;P o=it->second;if(z&1){o=revp(v,o);}if(z&2)o=topp(t,o);out=o;return true;}
    if(n<=17){Solver S(t,r());int g=S.solve(p,q,3000000,1);nsol++;if(g==1){out=S.pl;return true;}return false;}
    if(n>=22&&!promised(w,t,p,q))return false;
    string k=ws(w)+","+to_string(p)+","+to_string(q);if(dead.count(k))return false;
    // orientation: smaller place in front, counted from the extreme that is nearer
    if(!top&&min(p,q)>min(A-1-p,C-1-q)){P o;if(!get(w,A-1-p,C-1-q,o,true))return false;out=topp(t,o);return true;}
    if(p>q){W v=rv(w);P o;if(!get(v,q,p,o,top))return false;out=revp(v,o);return true;}
    int m=w.size();vector<array<int,4>>mv;for(int i=1;i<m;i++)mv.push_back({0,i,0,(int)(r()&0xffff)});for(int i=1;i<m;i++)for(int j=1;i+j<m;j++){int k2=0;for(int z=0;z<i;z++)k2+=NN[w[z]];for(int z=m-j;z<m;z++)k2+=NN[w[z]];if(k2<=28)mv.push_back({1,i,j,(int)(r()&0xffff)});}
    sort(mv.begin(),mv.end(),[](const array<int,4>&a,const array<int,4>&b){return a[3]<b[3];});
    for(auto&M:mv){if(M[0]==0){int i=M[1];W a(w.begin(),w.begin()+i),b(w.begin()+i,w.end());T ta(a);int ls=(i-1)&1,z=ta.cnt[ls],g=ta.cnt[s];if(q<g)continue;if((nodes(a)>17&&nodes(a)<22&&0))continue;vector<int>ds;for(int d=0;d<z&&d<12;d++)ds.push_back(d);for(int x=ds.size()-1;x>0;x--)swap(ds[x],ds[r.k(x+1)]);
          int tried=0;for(int d:ds){T tb(b);int rs=(i&1);if(d>=tb.cnt[0])continue;if(nodes(b)>=22&&!promised(b,tb,d,q-g))continue;if(nodes(a)>=22&&!promised(a,ta,p,z-1-d))continue;P pa,pb;if(++tried>3)break;if(!get(a,p,z-1-d,pa))continue;if(!get(b,d,q-g,pb))continue;
            out=pa;for(int v=0;v<tb.n;v++)out.push_back(pb[v]+ta.cnt[(i&1)^tb.side[v]]);return true;}}
      else{int i=M[1],j=M[2];W x(w.begin(),w.begin()+i),y(w.end()-j,w.end());reverse(y.begin(),y.end());auto it=BI.find({code(x)<<32|code(y),p<<8|q<<1|s});if(it==BI.end())continue;W mid(w.begin()+i,w.end()-j);auto&L=it->second;int st=r.k(L.size());
          for(int u=0;u<(int)L.size()&&u<4;u++){auto&e=L[(st+u)%L.size()];Raw&R=RB[e.first];int aa=e.second?R.b:R.a,bb=e.second?R.a:R.b;for(int h=0;h<2;h++){int Pp=h?aa:aa-1,Q=h?bb-1:bb;P pm;if(!get(mid,Pp,Q,pm))continue;
              T g;auto f1=g.strand(x,0),f2=g.strand(y,s);int nx=nodes(x),ny=nodes(y),c0=g.cnt[0],c1=g.cnt[1];P bx,by;if(!e.second){bx.assign(R.pl.begin(),R.pl.begin()+nx);by.assign(R.pl.begin()+nx,R.pl.end());}else{bx.assign(R.pl.begin()+ny,R.pl.end());by.assign(R.pl.begin(),R.pl.begin()+ny);}
              int c[2]={c0,c1};out=bx;T tm(mid);for(int v=0;v<tm.n;v++)out.push_back(pm[v]+c[(i&1)^tm.side[v]]);P yb=revp(y,by);out.insert(out.end(),yb.begin(),yb.end());return true;}}}
      if(fuel<0)return false;}
    if(n<=34&&fuel>0){Solver S(t,r());int g=S.solve(p,q,scap,3);nsol++;if(g==1){out=S.pl;return true;}}
    if(fuel>0)dead[k]=true;return false;}
  int full(const W&w,int p,int q,P&o){for(int a=0;a<12;a++){dead.clear();fuel=3000<<min(a,6);if(get(w,p,q,o)){T t(w);if(!isalpha(t,o)||o[t.sp[0]]!=p||o[t.sp.back()]!=q){printf("WRONG LABELLING %s %d %d\n",ws(w).c_str(),p,q);exit(1);}return 1;}}return 0;} };
W rword(Rnd&r,int lo,int hi,int mode){for(;;){W w;int n=0,N=lo+r.k(hi-lo+1);int m=mode<0?r.k(4):mode;W mid;auto rl=[&]{return r.k(4);};
   if(m==0)while(n<N){int c=rl();w.push_back(c);n+=NN[c];}else{int f=r.k(5),l=r.k(5);W e;for(int i=0;i<l;i++)e.push_back(rl());for(int i=0;i<f;i++){int c=rl();w.push_back(c);n+=NN[c];}n+=nodes(e);int s=r.k(2),j=0;int bias=r.k(4);while(n<N){int c=m==1?((bias==0)?3:bias==1?1:bias==2?((j&1)?1:3):(r()&1?3:1)):((j+s)&1?2:0);if(m==3&&j==6)c=rl();w.push_back(c);n+=NN[c];j++;}w.insert(w.end(),e.begin(),e.end());}
   if(n>=lo&&n<=hi&&nodes(w)>=lo&&nodes(w)<=hi&&no000(w))return w;}}
int main(int c,char**v){string dir=v[1],mode=v[2];int cnt=atoi(v[3]);u64 seed=atoi(v[4]);int mp=c>5?atoi(v[5]):26;
 {ifstream f(dir+"/CERT");string ln;while(getline(f,ln)){istringstream is(ln);string t,x,y,cc;is>>t>>x;vector<int>pl;int z;if(t=="B"){Raw R;R.x=x;is>>R.y>>R.sg>>R.p>>R.q>>R.a>>R.b>>cc;while(is>>z)R.pl.push_back(z);int id=RB.size();u64 a=code(sw(x)),b=code(sw(R.y));if(R.p<=4)BI[{a<<32|b,R.p<<8|R.q<<1|R.sg}].push_back({id,0});if(R.q<=4)BI[{b<<32|a,R.q<<8|R.p<<1|R.sg}].push_back({id,1});RB.push_back(R);}else{int p,d;is>>p>>d>>cc;while(is>>z)pl.push_back(z);LBx[key(code(sw(x)),p,d)]=pl;}}
  ifstream g(dir+"/LAB");while(getline(g,ln)){istringstream is(ln);string x,cc;int p,q,z;is>>x>>p>>q>>cc;W w=sw(x);if(nodes(w)>27)continue;vector<int>pl;while(is>>z)pl.push_back(z);LBx[key(code(w),p,q)]=pl;}}
 if(mode=="again"){string ln;int left=0;while(getline(cin,ln)){istringstream is(ln);string a,b,x,y,bar;int p,q;is>>a>>b>>x>>bar;W wx=sw(x),wy,w=wx;bool cut=bar=="|";if(cut){is>>y;wy=sw(y);is>>p>>q;w.insert(w.end(),wy.begin(),wy.end());}else{p=atoi(bar.c_str());is>>q;}
    T t(w);int got=0;for(int at=0;at<40&&!got;at++){Ctx C(at*77+5);C.scap=at<3?100000:3000000;P o;if(!cut)got=C.full(w,p,q,o);else{T tx(wx),ty(wy);int s=t.side[t.sp.back()],z=tx.cnt[(wx.size()-1)&1],g=tx.cnt[s];for(int d=1;d<=4&&!got;d++){if(!promised(wx,tx,p,z-1-d)||!promised(wy,ty,d,q-g))continue;P a,b;C.fuel=3000;if(!C.get(wx,p,z-1-d,a))continue;C.dead.clear();C.fuel=3000;if(!C.get(wy,d,q-g,b))continue;o=a;for(int v=0;v<ty.n;v++)o.push_back(b[v]+tx.cnt[(wx.size()&1)^ty.side[v]]);got=isalpha(t,o)&&o[t.sp[0]]==p&&o[t.sp.back()]==q;}}}
    if(!got)left++;printf("%s : %s\n",ln.c_str(),got?"built and tested":"STILL NOT");fflush(stdout);}printf("again: left %d\n",left);return 0;}
 atomic<int>nx{0};mutex mu;long ok=0,no=0,ex=0,words=0,skip=0;map<string,long>H;vector<thread>th;
 for(int i=0;i<4;i++)th.emplace_back([&]{for(;;){int j=nx++;if(j>=cnt)break;Ctx C(seed*1000003+j);Rnd&r=C.r;
   if(mode=="step"){W w=(getenv("LO")?rword(r,atoi(getenv("LO")),atoi(getenv("HI")),-1):rword(r,54,j%3?74:120,-1));T t(w);int s=t.side[t.sp.back()],A=t.cnt[0],Z=t.cnt[s];vector<int>qs={1,2,3,4,5,6,7,8,9,10,11,12,16,17,18,Z-4,Z-3,Z-2,Z-1};
      {lock_guard<mutex>l(mu);words++;}
      for(int z=0;z<4;z++){int p=r.k(5),q=qs[r.k(qs.size())];if(z==3)q=Z-1;if(q>=Z||p>q||!pairD(p,q,!s)){z--;continue;}if(excl(t,p,q)){lock_guard<mutex>l(mu);ex++;continue;}P o;int g=C.full(w,p,q,o);lock_guard<mutex>l(mu);if(g){ok++;H[q==Z-1?"q top":q>=Z-4?"q near top":q<=4?"both low":"q 5..18"]++;H[t.n<=74?"n 54-74":"n 75-120"]++;}else{no++;printf("not built %s %d %d\n",ws(w).c_str(),p,q);}}}
   else{ // corollary: pieces with mixed inner letters
      auto mixed=[&](const W&w){bool a=false,b=false;for(int i=3;i+3<(int)w.size();i++)(w[i]&1?a:b)=true;return a&&b;};
      W x,y,w;for(;;){x=rword(r,mp,mp+(j%2?0:14),0);y=rword(r,mp,mp+(j%4<2?0:14),0);if(j%9==0&&mp<=25)x=sw("313101313");if(j%18==0&&mp<=25)y=sw("313101313");w=x;w.insert(w.end(),y.begin(),y.end());if(no000(w)&&mixed(x)&&mixed(y))break;}
      T t(w),tx(x),ty(y);int s=t.side[t.sp.back()],Z=t.cnt[s],A=tx.cnt[0],g=tx.cnt[s];int ls=(x.size()-1)&1,z=tx.cnt[ls];{lock_guard<mutex>l(mu);words++;}
      for(int h=0;h<3;h++){int p,q;if(h==0){p=A-2;q=g+1;}else if(h==1){p=max(0,A-2-(int)r.k(4));q=min(Z-1,g+1+(int)r.k(4));}else{p=r.k(A-1);q=g+1+r.k(Z-g-1);}
        if(!s&&j%3==0){p=A-2-(h);q=p+5;if(p<0||q<=g||q>=Z){p=A-2;q=p+5;}}
        if(excl(t,p,q)){printf("EXCLUDED under the corollary: %s %d %d\n",ws(w).c_str(),p,q);continue;}
        P o;int got=0;for(int at=0;at<6&&!got;at++)for(int d=1;d<=4&&!got;d++){if(ty.side[ty.sp.back()]==0&&d==q-g)continue;if(tx.side[tx.sp.back()]==0&&p==z-1-d)continue;P a,b;if(!promised(x,tx,p,z-1-d)||!promised(y,ty,d,q-g)){lock_guard<mutex>l(mu);skip++;continue;}
            C.dead.clear();C.fuel=2000<<at;if(!C.get(x,p,z-1-d,a))continue;C.dead.clear();C.fuel=2000<<at;if(!C.get(y,d,q-g,b))continue;o=a;for(int v=0;v<ty.n;v++)o.push_back(b[v]+tx.cnt[(x.size()&1)^ty.side[v]]);if(!isalpha(t,o)||o[t.sp[0]]!=p||o[t.sp.back()]!=q){puts("WRONG");exit(1);}got=1;}
        lock_guard<mutex>l(mu);if(got){ok++;if(!s&&q-p==5)H["same side, q-p=5"]++;if(h==0)H["p=A-2,q=g+1"]++;if(min(tx.n,ty.n)==mp)H["a piece of the smallest size"]++;if(tx.n==mp&&ty.n==mp)H["both pieces of the smallest size"]++;}else{no++;printf("not built %s | %s %d %d\n",ws(x).c_str(),ws(y).c_str(),p,q);}}}
  }});
 for(auto&t:th)t.join();printf("%s: words %ld built and tested %ld excluded %ld not built %ld (choices of d refused by D %ld)\n",mode.c_str(),words,ok,ex,no,skip);for(auto&h:H)printf("  %s: %ld\n",h.first.c_str(),h.second);}
