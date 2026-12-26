// Referee A, lobster_middle_low, own search for End statements H and L (written from the text of section 6 only).
// usage: endown H|L nodesR_from nodesR_to maxletters   env C=32
// The word is F W R. Letters are read at six spots: beginning of w, before W, start and end of W, start of R, and (R of 15 nodes or more) end of w.
// The two readings of R never cross: the nodes of R still unread are counted, and reading stops when none are left.
#include <bits/stdc++.h>
#include <thread>
#include <atomic>
#include <mutex>
using namespace std;
typedef long long ll;
// ---------- linear forms in aF,bF,p,q,1
typedef int V8 __attribute__((vector_size(32)));
struct Fm{V8 v={0,0,0,0,0,0,0,0};};
static inline Fm operator+(Fm a,const Fm&b){a.v+=b.v;return a;}
static inline Fm operator-(Fm a,const Fm&b){a.v-=b.v;return a;}
static inline Fm K(int c){Fm f;f.v[4]=c;return f;}
static inline Fm add(Fm a,int c){a.v[4]+=c;return a;}
static inline bool isc(const Fm&f){return !(f.v[0]|f.v[1]|f.v[2]|f.v[3]);}
const int NEG=-1000000;
// ---------- letters
static inline int own(int l){return l==2?2:1;} // nodes on the side of the spine node
static inline int oth(int l){return l==0?0:1;}
static inline int cnt(int l,int side,int z){return side==z?own(l):oth(l);}
// ---------- alpha-labelling search for small pieces.  sides relative to the first letter
struct Small{ // tree of one or two pieces
  int n=0;int par[24],sd[24];int first1,last1,first2=-1,last2=-1;
  void piece(const string&w,int side,bool second){int prev=-1;for(size_t i=0;i<w.size();i++){int l=w[i]-'0';int s=side^(i&1);int me=n;par[n]=prev;sd[n++]=s;
      if(!second){if(i==0)first1=me;last1=me;}else{if(i==0)first2=me;last2=me;}
      if(l>=1){par[n]=me;sd[n++]=s^1;} if(l==2){par[n]=n-1;sd[n]=s;n++;} prev=me;}}
};
struct PairSolver{Small t;int sz[2];int want[24];int pos[24];unsigned used[2];unsigned sums;ll budget;
  bool rec(int i){if(i==t.n)return true;if(--budget<0)return false;int s=t.sd[i];int lo=0,hi=sz[s]-1;if(want[i]>=0)lo=hi=want[i];
    for(int x=lo;x<=hi;x++){if(used[s]>>x&1)continue;if(want[i]<0&&(res[s]>>x&1))continue;int su=-1;if(t.par[i]>=0){su=x+pos[t.par[i]];if(su>t.n-2||(sums>>su&1))continue;}
      used[s]|=1u<<x;if(su>=0)sums|=1u<<su;pos[i]=x;bool ok=rec(i+1);used[s]&=~(1u<<x);if(su>=0)sums&=~(1u<<su);if(ok)return true;if(budget<0)return false;}
    return false;}
  unsigned res[2];
  int solve(const string&w,int l,int r){t=Small();t.piece(w,0,false);sz[0]=sz[1]=0;for(int i=0;i<t.n;i++)sz[t.sd[i]]++;
    fill(want,want+24,-1);if(l<0||l>=sz[0]||r<0||r>=sz[t.sd[t.last1]])return 0;if(t.first1==t.last1){if(l!=r)return 0;}else if(t.sd[t.last1]==0&&l==r)return 0;
    want[t.first1]=l;want[t.last1]=r;used[0]=used[1]=sums=0;res[0]=res[1]=0;res[0]|=1u<<l;res[t.sd[t.last1]]|=1u<<r;budget=30000;bool ok=rec(0);if(ok){// test from the definition
      unsigned S=0,U0=0,U1=0;for(int i=0;i<t.n;i++){(t.sd[i]?U1:U0)|=1u<<pos[i];if(t.par[i]>=0)S|=1u<<(pos[i]+pos[t.par[i]]);}
      if(S!=(1u<<(t.n-1))-1||U0!=(1u<<sz[0])-1||U1!=(1u<<sz[1])-1||pos[t.first1]!=l||pos[t.last1]!=r){puts("BAD LABELLING");exit(1);} }
    return ok?1:(budget<0?2:0);}
};
static atomic<ll> gaveup{0};
struct Memo{mutex m[256];unordered_map<string,char> t[256];
  bool get(const string&w,int l,int r){string k=w+":"+to_string(l)+","+to_string(r);size_t h=hash<string>()(k)&255;{lock_guard<mutex>g(m[h]);auto it=t[h].find(k);if(it!=t[h].end())return it->second;}
    PairSolver s;int v=s.solve(w,l,r);if(v==2)gaveup++;lock_guard<mutex>g(m[h]);t[h][k]=(v==1);return v==1;}
} memo;
struct CT{int i0,e1,f,i1,m;bool operator<(const CT&o)const{return tie(i0,e1,f,i1,m)<tie(o.i0,o.e1,o.f,o.i1,o.m);}};
struct CoreMemo{mutex mu;unordered_map<string,shared_ptr<vector<CT>>> t;
  struct R{Small t;int sz[2];int pos[24];unsigned used[2],sums;set<CT> out;
    void rec(int i){int c=t.n;if(i==c){int m=-1;for(int s=0;s<=c-2;s++)if(!(sums>>s&1)){m=s;break;}out.insert({pos[t.first1],pos[t.last1],pos[t.first2],pos[t.last2],m});return;}
      int s=t.sd[i];for(int x=0;x<sz[s];x++){if(used[s]>>x&1)continue;int su=-1;if(t.par[i]>=0){su=x+pos[t.par[i]];if(su>c-2||(sums>>su&1))continue;}used[s]|=1u<<x;if(su>=0)sums|=1u<<su;pos[i]=x;rec(i+1);used[s]&=~(1u<<x);if(su>=0)sums&=~(1u<<su);}}};
  shared_ptr<vector<CT>> get(const string&x,const string&y,int sy){string k=x+"|"+y+(sy?"1":"0");{lock_guard<mutex>g(mu);auto it=t.find(k);if(it!=t.end())return it->second;}
    R r;r.t.piece(x,0,false);r.t.piece(y,sy,true);r.sz[0]=r.sz[1]=0;for(int i=0;i<r.t.n;i++)r.sz[r.t.sd[i]]++;r.used[0]=r.used[1]=r.sums=0;r.rec(0);
    auto v=make_shared<vector<CT>>(r.out.begin(),r.out.end());lock_guard<mutex>g(mu);t[k]=v;return v;}
} cmemo;
// ---------- state
struct Case{int aR,bR,da,db,sF,sL;bool H;int nR;};
struct St{string s[6];}; // 0 Fpre, 1 Fsuf (nearest W first), 2 Wpre, 3 Wsuf (nearest end of W first), 4 Rpre, 5 end of w (last letter first)
static int CC=32;
struct Bd{Fm a,b;int zone,idx;int nx;int seg,k;}; // idx: position in the zone text; nx: side of the next letter
struct Engine{
  Case c;int lb[4];St st;string ztext[4];int zside[3];bool Rdone;
  inline int mn(const Fm&f){if((f.v[0]|f.v[1]|f.v[2]|f.v[3])<0)return NEG;return f.v[4]+f.v[0]*lb[0]+f.v[1]*lb[1]+f.v[2]*lb[2]+f.v[3]*lb[3];}
  void init(const Case&cc){c=cc;lb[0]=max(0,CC+1-c.da-c.aR);lb[1]=max(0,CC+1-c.db-c.bR);lb[2]=lb[3]=CC;}
  // counts of R still unread
  map<array<int,5>,bool> fillm;
  bool fill(int a,int b,int side,int z,int tg){ // class K filling, next letter on `side`, z zeros just before; after it the side tg is next
    if(a<0||b<0)return false;if(a==0&&b==0)return side==tg; auto key=array<int,5>{a,b,side,z,tg};auto it=fillm.find(key);if(it!=fillm.end())return it->second;bool r=false;
    for(int l=0;l<3&&!r;l++){if(l==0&&z==2)continue;r=fill(a-cnt(l,side,0),b-cnt(l,side,1),side^1,l==0?z+1:0,tg);}return fillm[key]=r;}
  static bool legal(const string&w){int n=w.size();for(int i=0;i+3<=n;i++)if(w[i]=='0'&&w[i+1]=='0'&&w[i+2]=='0')return false;
    for(int i=0;i+6<=n;i++){if(w.compare(i,6,"111111")==0||w.compare(i,6,"202020")==0||w.compare(i,6,"020202")==0)return false;}return true;}
  void rest(int&ra,int&rb,int&sd,int&tg){ra=c.aR;rb=c.bR;sd=1^c.sL;for(char ch:st.s[4]){ra-=cnt(ch-'0',sd,0);rb-=cnt(ch-'0',sd,1);sd^=1;}tg=1;for(char ch:st.s[5]){ra-=cnt(ch-'0',tg,0);rb-=cnt(ch-'0',tg,1);tg^=1;}tg^=1;} // sd: side of the next unread letter of R, tg: side that follows the unread part
  string rback(){return string(st.s[5].rbegin(),st.s[5].rend());}
  bool possible(){ // false: no such word
    string z1(st.s[1].rbegin(),st.s[1].rend());z1+=st.s[2];string z2(st.s[3].rbegin(),st.s[3].rend());z2+=st.s[4];
    if(!legal(st.s[0])||!legal(z1)||!legal(z2))return false;
    if(!st.s[2].empty()&&c.H&&cnt(st.s[2][0]-'0',c.sF,1)<c.db)return false;
    if(!st.s[3].empty()&&cnt(st.s[3][0]-'0',c.sL,0)<c.da)return false;
    int ra,rb,sd,tg;rest(ra,rb,sd,tg);
    if(ra<0||rb<0)return false;string Rk=st.s[4];if(!legal(rback()))return false;if(ra==0&&rb==0){Rk+=rback();if(!legal(z2+rback()))return false;}
    int z=0;for(int i=(int)z2.size()-1;i>=0&&z2[i]=='0';i--)z++;
    if(!fill(ra,rb,sd,z,tg))return false;
    // later windows light / C1: run after k>=1 letters of W, ending after j letters of R
    int pa=0,pb=0;for(size_t k=0;k<st.s[2].size();k++){int l=st.s[2][k]-'0',s=c.sF^(k&1);pa+=cnt(l,s,0);pb+=cnt(l,s,1);
      int a=c.da-pa,b=c.db-pb; if(b>0)return false; /* the run W without its first letters: without its last letter at most p on side 0 */
      int sr=1^c.sL;for(char ch:Rk){ if(a>0)break; b+=cnt(ch-'0',sr,1); if(b>0)return false; a+=cnt(ch-'0',sr,0);sr^=1;}
    }
    return true;}
  // ---------- layouts
  vector<Bd> B;Fm EA,EB;
  void build(){B.clear();ztext[0]=st.s[0];ztext[1]=string(st.s[1].rbegin(),st.s[1].rend())+st.s[2];ztext[2]=string(st.s[3].rbegin(),st.s[3].rend())+st.s[4];
    int ra,rb,sd,tg;rest(ra,rb,sd,tg);Rdone=(ra==0&&rb==0);ztext[3]=rback();if(Rdone)ztext[2]+=ztext[3];
    Fm aF,bF,aW,bW;aF.v[0]=1;bF.v[1]=1;aW=aF;aW.v[2]=1;aW.v[4]=c.da;bW=bF;bW.v[3]=1;bW.v[4]=c.db;EA=add(aW,c.aR);EB=add(bW,c.bR);
    B.push_back({K(0),K(0),0,0,0,0,0});
    {int a=0,b=0;for(size_t i=0;i<st.s[0].size();i++){int l=st.s[0][i]-'0',s=i&1;a+=cnt(l,s,0);b+=cnt(l,s,1);B.push_back({K(a),K(b),0,(int)i+1,(int)((i+1)&1),0,(int)i+1});}}
    {vector<Bd> t;int a=0,b=0;int m=st.s[1].size();t.push_back({aF,bF,1,m,c.sF,1,0});for(int i=0;i<m;i++){int l=st.s[1][i]-'0',s=c.sF^((i+1)&1);a+=cnt(l,s,0);b+=cnt(l,s,1);t.push_back({add(aF,-a),add(bF,-b),1,m-i-1,s,1,i+1});}
     for(int i=m;i>=0;i--)B.push_back(t[i]);
     a=b=0;for(size_t i=0;i<st.s[2].size();i++){int l=st.s[2][i]-'0',s=c.sF^(i&1);a+=cnt(l,s,0);b+=cnt(l,s,1);B.push_back({add(aF,a),add(bF,b),1,m+(int)i+1,s^1,2,(int)i+1});}}
    {vector<Bd> t;int a=0,b=0;int m=st.s[3].size();int r=1^c.sL;if(c.nR>0)t.push_back({aW,bW,2,m,r,3,0});for(int i=0;i<m;i++){int l=st.s[3][i]-'0',s=r^((i+1)&1);a+=cnt(l,s,0);b+=cnt(l,s,1);t.push_back({add(aW,-a),add(bW,-b),2,m-i-1,s,3,i+1});}
     for(int i=(int)t.size()-1;i>=0;i--)B.push_back(t[i]);
     a=b=0;for(size_t i=0;i<st.s[4].size();i++){int l=st.s[4][i]-'0',s=r^(i&1);a+=cnt(l,s,0);b+=cnt(l,s,1);if(Rdone&&i+1==st.s[4].size())break;B.push_back({add(aW,a),add(bW,b),2,m+(int)i+1,s^1,4,(int)i+1});}}
    {int m=st.s[5].size(),L=Rdone?(int)ztext[2].size():m;vector<Bd> t;int a=0,b=0,sd=1;for(int i=0;i<m;i++){int l=st.s[5][i]-'0';a+=cnt(l,sd,0);b+=cnt(l,sd,1);t.push_back({add(EA,-a),add(EB,-b),Rdone?2:3,L-i-1,sd,5,i+1});sd^=1;}
     if(Rdone&&st.s[4].empty()&&!t.empty())t.pop_back(); // the same place as W|R
     for(int i=(int)t.size()-1;i>=0;i--)B.push_back(t[i]);}
    B.push_back({EA,EB,Rdone?2:3,Rdone?(int)ztext[2].size():(int)ztext[3].size(),0,6,0}); // w ends on side 1, so "next" is side 0
  }
  struct Pc{Fm sz[2];bool small;string txt;int s0,s1;/*sides of first and last spine node*/int n;};
  // piece types cached by pair of boundaries
  vector<Pc> pcs;vector<signed char> pst;int NB;
  int pieceok(int i,int j){int id=i*NB+j;if(pst[id]>=0)return pst[id];Pc&P=pcs[id];P.sz[0]=B[j].a-B[i].a;P.sz[1]=B[j].b-B[i].b;P.s0=B[i].nx;P.s1=1^B[j].nx;int r=0;
    if(B[i].zone==B[j].zone){P.txt=ztext[B[i].zone].substr(B[i].idx,B[j].idx-B[i].idx);int n=0;for(char ch:P.txt)n+=ch-'0'+1;P.n=n;if(n<=18&&n>0){P.small=true;r=1;}else if(n>=20){P.small=false;r=2;}}
    else {P.small=false;int m=mn(P.sz[0]),k=mn(P.sz[1]);if(m>=0&&k>=0&&m+k>=20)r=2;}
    return pst[id]=r;}
  // long piece: is (l,r) a low or a high pair for all sizes?
  bool lowp(const Fm&x,const Fm&y,bool same){ // x constant small, y anything that exists
    if(!isc(x))return false;int v=x.v[4];if(v<0||v>4)return false;int m=mn(y);if(v==0)return m>=5;if(m<1)return false;if(!same)return true;if(isc(y))return y.v[4]!=v;return m>v;}
  bool exists(const Fm&x,const Fm&sz){return mn(x)>=0&&mn(add(sz-x,-1))>=0;}
  bool pairok(const Pc&P,const Fm&l,const Fm&r){
    if(P.small){if(!isc(l)||!isc(r))return false;return memo.get(P.txt,l.v[4],r.v[4]);}
    if(!exists(l,P.sz[P.s0])||!exists(r,P.sz[P.s1]))return false;bool same=P.s0==P.s1;
    if(lowp(l,r,same)||lowp(r,l,same))return true;Fm L=add(P.sz[P.s0]-l,-1),R=add(P.sz[P.s1]-r,-1);return lowp(L,R,same)||lowp(R,L,same);}
  // current layout
  int k;const Pc*P[6];int lay[6];int NL;Fm off[6][2];Fm fs[6];int fl[6],fh[6];int NFs;bool core;const CT*ct;Fm endp;Fm lv[6],rv[6];int fsu[6];
  void cands(const Pc&Q,int side,vector<Fm>&o){if(Q.small){for(int i=0;i<Q.sz[side].v[4];i++)o.push_back(K(i));}else for(int i=0;i<6;i++){o.push_back(K(i));o.push_back(add(Q.sz[side],-1-i));}}
  bool chain(int i,Fm l,unsigned usedf){ // piece i has its first spine node on local place l
    const Pc&Q=*P[i];lv[i]=l;bool inc=core&&(i==0||i==k-1);
    if(!inc&&!exists(l,Q.sz[Q.s0]))return false;
    if(i==k-1){ if(inc){if(!isc(l)||l.v[4]!=ct->f)return false;rv[i]=K(ct->i1);return true;} rv[i]=endp;return pairok(Q,l,endp);}
    const Pc&N=*P[i+1];bool ninc=core&&i+1==k-1;int a=lay[i],b=lay[i+1];
    for(int j=0;j<NFs;j++){if(usedf>>j&1)continue; if(a!=b){int lo=min(a,b),hi=max(a,b);if(fh[j]<lo||fl[j]>hi)continue;}
      Fm base=fs[j]-off[a][Q.s1]-off[b][N.s0]; // r + l' = base
      vector<Fm> rs;
      if(inc)rs.push_back(K(ct->e1));else{cands(Q,Q.s1,rs);}
      if(!inc){ if(ninc)rs.assign(1,base-K(ct->f)); else {vector<Fm> t;cands(N,N.s0,t);for(auto&x:t)rs.push_back(base-x);} }
      for(size_t x=0;x<rs.size();x++){auto&r=rs[x];
        bool dup=false;for(size_t y=0;y<x&&!dup;y++)dup=!memcmp(&rs[y],&r,sizeof(Fm));if(dup)continue;
        Fm l2=base-r; if(ninc){if(!isc(l2)||l2.v[4]!=ct->f)continue;}else if(!exists(l2,N.sz[N.s0]))continue;
        if(!inc&&!pairok(Q,l,r))continue;rv[i]=r;fsu[i]=j;if(chain(i+1,l2,usedf|1u<<j))return true;}}
    return false;}
  ll rnd=12345;
  void selftest(){ // the arithmetic of the layout on random sizes: free sums and cut edges are the same numbers, and the pieces fill 0..n-2
    int v[5];for(int i=0;i<4;i++){rnd=rnd*6364136223846793005LL+1442695040888963407LL;v[i]=lb[i]+(int)((unsigned long long)rnd>>40)%50;}v[4]=1;auto E=[&](const Fm&f){int s=0;for(int i=0;i<5;i++)s+=f.v[i]*v[i];return s;};
    int n=E(EA)+E(EB);vector<int> u(n-1,0);auto put=[&](int x){if(x<0||x>n-2||u[x]++){puts("SELFTEST");exit(1);}};
    for(int L=0;L<NL;L++){int o=E(off[L][0])+E(off[L][1]);int s=E(off[L+1][0])+E(off[L+1][1])-o;bool co=core&&lay[0]==L;for(int x=0;x<=s-2;x++)if(!(co&&x==ct->m))put(o+x);}
    for(int i=0;i+1<k;i++)put(E(off[lay[i]][P[i]->s1])+E(rv[i])+E(off[lay[i+1]][P[i+1]->s0])+E(lv[i+1]));
    for(int x:u)if(x!=1){puts("SELFTEST2");exit(1);}
    if(E(off[lay[0]][0])+E(lv[0])!=v[2]||E(off[lay[k-1]][1])+E(rv[k-1])!=v[3]){puts("SELFTEST3");exit(1);}
  }
  int perm[6];
  bool orders(int L,unsigned usedp){ // fill layer L; when the first/last piece is placed its end place must exist
    if(usedp==(1u<<k)-1){NL=L; // free sums
      NFs=0;for(int x=0;x<NL;x++){Fm o=off[x+1][0]+off[x+1][1];if(core&&lay[0]==x){fs[NFs]=add(off[x][0]+off[x][1],ct->m);fl[NFs]=x;fh[NFs]=x;NFs++;} if(x<NL-1){fs[NFs]=add(o,-1);fl[NFs]=x;fh[NFs]=x+1;NFs++;}}
      Fm pp,qq;pp.v[2]=1;qq.v[3]=1;endp=qq-off[lay[k-1]][1];Fm l=pp-off[lay[0]][0];
      if(chain(0,l,0)){selftest();return true;}return false;}
    for(int i=0;i<k;i++){if(usedp>>i&1)continue;unsigned u=usedp|1u<<i;
      if(core&&i==k-1)continue;
      lay[i]=L;off[L+1][0]=off[L][0]+P[i]->sz[0];off[L+1][1]=off[L][1]+P[i]->sz[1];
      if(core&&i==0){lay[k-1]=L;u|=1u<<(k-1);off[L+1][0]=off[L+1][0]+P[k-1]->sz[0];off[L+1][1]=off[L+1][1]+P[k-1]->sz[1];
        Fm l=K(0)-off[L][0];l.v[2]+=1;Fm e=K(0)-off[L][1];e.v[3]+=1;if(!isc(l)||!isc(e))continue;
        int l0=l.v[4],e0=e.v[4];if(l0<0||e0<0)continue;auto v=cmemo.get(P[0]->txt,P[k-1]->txt,P[k-1]->s0);
        // P[0] starts on side 0, so sides agree with the word
        for(auto&t:*v)if(t.i0==l0&&t.i1==e0){ct=&t;keep=v;if(orders(L+1,u))return true;}
        continue;}
      if(!core&&i==0){Fm l=K(0)-off[L][0];l.v[2]+=1;if(!exists(l,P[0]->sz[0]))continue;}
      if(!core&&i==k-1){Fm e=K(0)-off[L][1];e.v[3]+=1;if(!exists(e,P[k-1]->sz[1]))continue;}
      if(orders(L+1,u))return true;}
    return false;}
  shared_ptr<vector<CT>> keep;
  int cuts[6];vector<int> nxl[64];char nxdone[64];
  bool tryk(int kk,bool co,int newb,int depth,int from,bool has){ // choose boundaries cuts[1..kk-1]
    if(depth==kk){ if(!has)return false;int i=cuts[kk-1],j=NB-1;int o=pieceok(i,j);if(!o)return false;P[kk-1]=&pcs[i*NB+j];
      k=kk;core=co;if(co){if(!P[0]->small||!P[k-1]->small||P[0]->n+P[k-1]->n>12)return false;}
      // can any order of the layers put the first node on p and the last on q?  (necessary test, by sums of pieces)
      for(int e=0;e<2;e++){int me=e?k-1:0;Fm t;t.v[2+e]=1;Fm top=add(P[me]->sz[e],-1);if(co)top=add(P[0]->sz[e]+P[k-1]->sz[e],-1);bool any=false;Fm sub[32];sub[0]=t;
        for(int m=0;m<(1<<k)&&!any;m++){if(m){int b=__builtin_ctz(m);if((m>>me&1)||(co&&((m&1)||(m>>(k-1)&1))))continue;sub[m]=sub[m&(m-1)]-P[b]->sz[e];}
          const Fm&l=sub[m]; if(mn(l)>=0&&mn(top-l)>=0&&(!P[me]->small||isc(l)))any=true;}
        if(!any)return false;}
      off[0][0]=off[0][1]=K(0);return orders(0,0);}
    int pr=cuts[depth-1];if(!nxdone[pr]){nxdone[pr]=1;nxl[pr].clear();for(int b=pr+1;b<NB-1;b++)if(pieceok(pr,b))nxl[pr].push_back(b);}
    for(int b:nxl[pr]){ if(!has&&b>newb&&newb>=0)break; if(depth==kk-1&&!has&&b!=newb)continue; if(depth==kk-1&&!pieceok(b,NB-1))continue;P[depth-1]=&pcs[cuts[depth-1]*NB+b];cuts[depth]=b;if(co&&depth==1&&(!P[0]->small||P[0]->n>11))continue;
      if(tryk(kk,co,newb,depth+1,b+1,has||b==newb))return true;}
    return false;}
  // newseg: the segment that got the last letter (-1: root)
  int kmax=5;
  bool layout(int newseg){build();NB=B.size();pcs.assign(NB*NB,Pc());pst.assign(NB*NB,-1);memset(nxdone,0,64);if(NB>64)exit(9);int nb=-1;
    if(newseg>=0){for(int i=0;i<NB;i++)if(B[i].seg==newseg&&B[i].k==(int)st.s[newseg].size())nb=i;if(newseg>=4&&Rdone)nb=-1;}
    for(int kk=2;kk<=kmax;kk++){cuts[0]=0;if(tryk(kk,false,nb,1,1,nb<0))return true;if(kk>=3&&tryk(kk,true,nb,1,1,nb<0))return true;}
    return false;}
  // ---------- tree
  ll closed=0,nowd=0,open=0;int maxl=0,maxs[6]={0,0,0,0,0,0};int ML;ll use[6][2]={};string firstopen;
  int letters(){int s=0;for(auto&x:st.s)s+=x.size();return s;}
  void note(){maxl=max(maxl,letters());for(int i=0;i<6;i++)maxs[i]=max(maxs[i],(int)st.s[i].size());}
  // a proof of a state returns what it needs: how many letters of each segment.  A child that does not need its last letter settles its parent.
  typedef array<int,6> Need;
  Need layneed(){Need n{0,0,0,0,0,0};for(int i=0;i<k;i++){int b=cuts[i];n[B[b].seg]=max(n[B[b].seg],B[b].k);}
    if(Rdone)for(int i=0;i<k;i++)if(P[i]->small&&(i==k-1||B[cuts[i+1]].seg>=4)){n[4]=st.s[4].size();n[5]=st.s[5].size();}
    return n;}
  Need noneed(){St keepst=st;Need n;for(int s=0;s<6;s++){while(!st.s[s].empty()){char ch=st.s[s].back();st.s[s].pop_back();if(possible()){st.s[s].push_back(ch);break;}}n[s]=st.s[s].size();}st=keepst;return n;}
  double act[6]={1,1,1,1,1,1};int maxseg[6]={12,8,9,9,99,0};int tries=0;
  void run(){static const int cap[10][5]={{4,3,5,5,3},{5,4,6,6,5},{6,6,8,8,7},{3,2,4,3},{4,3,6,4},{5,4,8,5},{5,3,9,9},{6,6,9,9},{8,8,10,10},{12,8,12,12}};
    for(int t=c.nR<15?3:0;t<10;t++){tries=t;closed=nowd=open=0;maxl=0;fill_n(maxs,6,0);firstopen.clear();for(int i=0;i<4;i++)maxseg[i]=cap[t][i];maxseg[4]=t<3?cap[t][4]:99;maxseg[5]=c.nR<15?0:t<3?cap[t][4]:12;for(double&x:act)x=1;st=St();tree(0);if(!open)return;}}
  Need tree(int depth){ // the present state is possible and has no layout
    Need all;for(int i=0;i<6;i++)all[i]=st.s[i].size();
    if(open)return all; // one open branch is enough
    if(letters()>=ML){open++;if(firstopen.empty())firstopen=st.s[0]+".."+string(st.s[1].rbegin(),st.s[1].rend())+"["+st.s[2]+".."+string(st.s[3].rbegin(),st.s[3].rend())+"]"+st.s[4]+".."+rback()+" aR,bR,da,db,sF,sL="+to_string(c.aR)+","+to_string(c.bR)+","+to_string(c.da)+","+to_string(c.db)+","+to_string(c.sF)+","+to_string(c.sL);return all;}
    int best=-1;double bs=-1;int bestr[3];Need bn[3];
    build();bool rd=Rdone;double ta=0;for(double x:act)ta+=x;
    for(int s=0;s<6;s++){if(s>=4&&(c.nR==0||rd))continue;if((int)st.s[s].size()>=maxseg[s])continue;int res[3]={0,0,0};Need nn[3];double sc=0;
      for(int l=0;l<3;l++){st.s[s].push_back('0'+l);if(!possible())res[l]=0,sc+=1,nn[l]=noneed();else if(layout(s))res[l]=1,sc+=1,nn[l]=layneed();else res[l]=2;st.s[s].pop_back();}
      sc+=1.5*act[s]/ta; if(sc>bs){bs=sc;best=s;for(int l=0;l<3;l++)bestr[l]=res[l],bn[l]=nn[l];}if(sc>=3)break;}
    if(best<0){open++;if(firstopen.empty())firstopen="caps";return all;}
    int n0=st.s[best].size();Need tot{0,0,0,0,0,0};
    for(int pass=0;pass<2;pass++)for(int l=0;l<3;l++){if((bestr[l]==2)!=(pass==1))continue;st.s[best].push_back('0'+l);Need nd;
      if(bestr[l]==0)nowd++,nd=bn[l];else if(bestr[l]==1){closed++;note();nd=bn[l];}else nd=tree(depth+1);st.s[best].pop_back();
      if(open)return all;
      if(nd[best]<=n0)return nd; // the letter was not needed
      for(int i=0;i<6;i++)tot[i]=max(tot[i],nd[i]);}
    tot[best]=n0;for(int i=0;i<6;i++)act[i]=act[i]*0.97;act[best]+=1;
    return tot;}
};
int main(int argc,char**argv){bool H=argv[1][0]=='H';int r0=atoi(argv[2]),r1=atoi(argv[3]),ml=atoi(argv[4]);if(getenv("C"))CC=atoi(getenv("C"));int sm=getenv("SAMPLE")?atoi(getenv("SAMPLE")):1;
  int T=getenv("T")?atoi(getenv("T")):4;
  for(int nR=r0;nR<=r1;nR++){vector<Case> cs;for(int a=0;a<=nR;a++){int b=nR-a;if(b>2*a+1||a>2*b+1)continue;
      for(int da=1;da<=2;da++)for(int db=H?1:1-b;db<=(H?2:0);db++)for(int sF=0;sF<2;sF++)for(int sL=0;sL<2;sL++){
        if(da==2&&sL==1)continue;/*2 nodes on side 0: a letter 2 on side 0*/ if(H&&db==2&&sF==0)continue;if(nR==0&&sL!=1)continue;
        Case c{a,b,da,db,sF,sL,H,nR};if(nR==0&&!H)continue;Engine e;e.init(c);if(!e.possible())continue;cs.push_back(c);}}
    if(sm>1){vector<Case> t;for(size_t i=0;i<cs.size();i++)if((i*7919+nR)%sm==0)t.push_back(cs[i]);cs=t;}
    atomic<size_t> nx{0};mutex mu;ll cl=0,nw=0,op=0;int mx=0,ms[6]={0,0,0,0,0,0};string fo;auto t0=chrono::steady_clock::now();
    auto work=[&]{for(;;){size_t i=nx++;if(i>=cs.size())break;Engine e;e.ML=ml;e.init(cs[i]);if(e.layout(-1)){e.closed++;}else e.run();lock_guard<mutex>g(mu);cl+=e.closed;nw+=e.nowd;op+=e.open;mx=max(mx,e.maxl);for(int z=0;z<6;z++)ms[z]=max(ms[z],e.maxs[z]);if(fo.empty())fo=e.firstopen;}};
    vector<thread> th;for(int i=0;i<T;i++)th.emplace_back(work);for(auto&t:th)t.join();
    printf("%c R=%d start cases %zu layouts %lld no word %lld OPEN %lld letters %d (%d %d %d %d %d %d) %.1fs gaveup %lld %s\n",H?'H':'L',nR,cs.size(),cl,nw,op,mx,ms[0],ms[1],ms[2],ms[3],ms[4],ms[5],chrono::duration<double>(chrono::steady_clock::now()-t0).count(),(ll)gaveup,fo.c_str());fflush(stdout);}
}
