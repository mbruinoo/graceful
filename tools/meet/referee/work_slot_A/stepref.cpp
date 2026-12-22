// stepref E bx F: my own version of the finite check of the induction step (WRITEUP section 3).   F=0: x1 bare, F=1: x1 with leaves.
// While reading the word I keep: the last letters (fewer than E nodes) with the sets D_c (pairs (s,e), s<=3, e<=7) at their cuts,
//   p = number of F nodes read (exact below PC, then "PC or more"),  h = (bare nodes + leaves) - p  (exact while p<PC, then a LOWER bound, at most 6).
// A "stop" is the letter at which the count of x1's colour first reaches T.   c0 = count of x1's colour there = T+z.
// From a stop I look ahead letter by letter; at each cut after an F node the options are collected as numbers
//   (al, ga): the rest must start on slot T'-1 with T' = X + al, and has R' = R - ga nodes of the bare colour.  (X = p for F=0, X = T for F=1.)
//   direct chips (p<PC, T<=4): T' fixed = e+1.
// GOOD(R) for an option:  1<=T'<=R', 2T' != R'+1, R' > bx.   A word that ends inside the look-ahead cannot use a cut it does not have:
//   there R' would be <= 0.  So R'>bx>=0 also says that the cut exists in the real word, whatever letters I pad with.
// p<PC: every R from T to T+80 is tested; beyond that the option that serves R=T+80 serves all larger R (asserted: 2T'<R'+1 there).
// p>=PC: the set of options is tested BY NUMBERS for every p = PC..140 and every R from p+h-z (F=0; F=1: T) to 2p+80; the last step to all p is the
//   argument in slot_A.md section 2 (asserted here: |al|,|ga| <= 20).  The worker's program uses a formula instead.
#include "ref.h"
unordered_map<string,Ring> RT;int RE;
typedef array<unsigned char,4> D4;
struct St{string w;vector<D4>D;int p,h;bool nF;bool operator==(const St&o)const{return w==o.w&&p==o.p&&h==o.h&&nF==o.nF&&D==o.D;}};
struct HS{size_t operator()(const St&s)const{size_t x=hash<string>()(s.w)*31+s.p*7+s.h*1009+s.nF;for(auto&d:s.D)for(auto c:d)x=x*1000003+c;return x;}};
int PC,E,bx,F;unordered_map<string,D4>rg[1];unordered_map<string,array<unsigned char,8>>tab;
St nxt(const St&s,int a){St r;r.w=s.w+char('0'+a);r.D=s.D;D4 d{};int n=0;for(int i=r.w.size()-1;i>=0;i--){n+=1+r.w[i]-'0';if(n>E)break;auto&R=tab.at(r.w.substr(i));for(int z=0;z<4;z++)for(int e=0;e<8;e++)if(s.D[i][z]>>e&1)d[z]|=R[e];}
 r.D.push_back(d);r.nF=!s.nF;r.p=min(PC,s.p+(s.nF?1:0));r.h=s.h+(s.nF?a-1:1);if(r.p>=PC)r.h=min(r.h,6);while(nn(r.w)>=E){r.w.erase(0,1);r.D.erase(r.D.begin());}return r;}
struct Op{int al,ga;bool dir;bool operator<(const Op&o)const{return tie(al,ga,dir)<tie(o.al,o.ga,o.dir);}};
bool good(const Op&o,int X,int R){int t=o.dir?o.al:X+o.al,r=R-o.ga;return t>=1&&t<=r&&2*t!=r+1&&r>bx;}
map<pair<set<pair<int,int>>,int>,bool>memo; // large case: options, low (R>=X+low)
bool large(const vector<Op>&O,int low){set<pair<int,int>>s;for(auto&o:O)s.insert({o.al,o.ga});auto k=make_pair(s,low);auto it=memo.find(k);if(it!=memo.end())return it->second;bool ok=!O.empty();
 for(auto&o:O)assert(abs(o.al)<=20&&abs(o.ga)<=20);
 for(int p=PC;p<=140&&ok;p++)for(int R=p+low;R<=2*p+80&&ok;R++){bool g=false;for(auto&o:O)if(good(o,p,R)){g=true;break;}ok=g;}
 return memo[k]=ok;}
int main(int c,char**v){E=atoi(v[1]);bx=atoi(v[2]);F=atoi(v[3]);PC=bx+4;mkrings(E,2);for(auto&r:RT){array<unsigned char,8>a{};for(auto&x:r.second.lines)if(x.first.first<8&&x.first.second<8)a[x.first.first]|=1<<x.first.second;tab[r.first]=a;}
 St s0;s0.D={D4{1,2,4,8}};s0.p=s0.h=0;s0.nF=F;unordered_set<St,HS>seen;deque<St>Q;seen.insert(s0);Q.push_back(s0);long stops=0,leaves=0,open=0,openlarge=0;int worst=0,look=0;
 while(Q.size()){St s=Q.front();Q.pop_front();for(int a=0;a<=(s.nF?2:0);a++){St t=nxt(s,a);int gain=F==0?(s.nF?a:1):(s.nF?1:0); // nodes of x1's colour in this letter
   int p=min(PC,s.p+(s.nF?1:0)),h=s.h+(s.nF?a-1:1);bool ex=p<PC;
   for(int z=0;z<gain;z++){int T=F?p:p+h-z;stops++;int DL=ex&&T<=4?12:6;
    function<void(const St&,int,int,int,vector<Op>,vector<int>,int)>go=[&](const St&u,int s1,int dp,int db,vector<Op>O,vector<int>left,int dep){
     // s1 = c0 count minus T at this cut
     if(!u.nF){if(s1<4)for(int e=0;e<8;e++)if(u.D.back()[s1]>>e&1)O.push_back(F?Op{s1-e,db,false}:Op{dp-e,s1,false});
      if(ex&&T<=4)for(int e=0;e<8;e++)if(u.D.back()[T-1]>>e&1)O.push_back({e+1,F?db:s1,true});}
     bool ok;if(ex){int X=F?T:p;vector<int>l2;for(int R:left){bool g=false;for(auto&o:O)if(good(o,X,R)){g=true;if(R==T+80){int t=o.dir?o.al:X+o.al;assert(2*t<R-o.ga+1);}break;}if(!g)l2.push_back(R);}left=l2;ok=left.empty();}
     else ok=large(O,F?0:h-z);
     if(ok||dep==DL){leaves++;look=max(look,dep);if(!ok){open++;if(ex)worst=max(worst,T+left.back());else openlarge++;}return;}
     for(int b=0;b<=(u.nF?2:0);b++)go(nxt(u,b),s1+(F?(u.nF?1:0):(u.nF?b:1)),dp+(u.nF?1:0),db+(u.nF?b:1),O,left,dep+1);};
    vector<int>L;if(ex)for(int R=T;R<=T+80;R++)L.push_back(R);go(t,z,0,0,{},L,0);}
   if(seen.insert(t).second)Q.push_back(t);}
  if(seen.size()>12000000){puts("too many states");return 1;}}
 printf("E=%d bx=%d x1 %s: %zu states, %ld stops, %ld ends of look-ahead, open %ld; open with p>=%d: %ld; largest T+R open: %d; look-ahead <= %d; distinct large option sets %zu\n",E,bx,F?"F":"B",seen.size(),stops,leaves,open,PC,openlarge,worst,look,memo.size());}
