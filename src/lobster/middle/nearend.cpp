// The last crossing close to the end of the word.   word = F ..gap.. I0 | I ..gap.. J1 | J2 ..rest.. K,   W = I..J1 is the last crossing, R = J2..K has given counts (a_R,b_R), at most RMAX nodes.
// Only words without a stretch (1 1 1 .. or 2 0 2 0 ..) of S letters or more are asked.  A piece whose unread part may make it parity-type counts only if it has at least YB nodes (longer than any parity-type word without such a stretch), or if read letters break the stretch.
// usage: nearend TABDIR RMIN RMAX maxread K [N0,N1,M0,M1]     env S (10), NEX
#include "core.h"
#include <thread>
#include <random>
static int S=getenv("S")?atoi(getenv("S")):10,YB=19+max(2*(S-1),3*(S/2)+(S-1)/2),MX,K,Ga[4]={312516,387723,131434,175708};
static long SAMPLE=getenv("SAMPLE")?atol(getenv("SAMPLE")):0; // print one in SAMPLE closed branches, for check_near.py
static int ev(const char*n,int d){return getenv(n)?atoi(getenv(n)):d;}
static double P0=getenv("P0")?atof(getenv("P0")):.1,P1=getenv("P1")?atof(getenv("P1")):.3,PEN=getenv("PEN")?atof(getenv("PEN")):.3;
static int WK=ev("WK",3),WK0=ev("WK0",3),WF=ev("WF",10),WF0=ev("WF0",10),WI=ev("WI",2); // order in which letters are read
static string rev(string s){reverse(s.begin(),s.end());return s;}
static bool isone(const string&w,int i,int j){for(int t=i;t<j;t++)if(w[t]!='1')return false;return true;}
static bool isalt(const string&w,int i,int j){for(int t=i;t<j;t++)if((w[t]!='0'&&w[t]!='2')||(t>i&&w[t]==w[t-1]))return false;return true;}
static bool longs(const string&w){int n=w.size();for(int i=0;i+S<=n;i++)if(isone(w,i,i+S)||isalt(w,i,i+S))return true;return w.find("000")!=string::npos;}
static int cn(char l,int side,int s){int own=l=='2'?2:1,o=l=='0'?0:1;return side==s?own:o;}
struct J{int sI,sl,al,be,aR,bR;};
// zones 0 F, 1 I0 (inwards), 2 I, 3 J1 (inwards), 4 J2, 5 K (inwards)
typedef array<string,6> Z;
struct Strict:Fast{using Fast::Fast;};
static map<string,long> how;static mutex hm,om;
// counts of the unread rest of R, given what is read; side of J2's first letter = 1-sl; K's last letter (first read) is on side 1
static bool restof(const J&j,const Z&z,int&a,int&b){a=j.aR;b=j.bR;int s=1-j.sl;for(char c:z[4]){a-=cn(c,s,0);b-=cn(c,s,1);s^=1;}int t=1;for(char c:z[5]){a-=cn(c,t,0);b-=cn(c,t,1);t^=1;}
 if(a<0||b<0)return false;if(a+b==0)return s!=t;/* sides fit when s==1-t.. next letter side s, and K's next inward side t: complete iff s != t */ return true;}
static int closed(const J&j,const Z&z){int ra,rb;if(!restof(j,z,ra,rb))return 2;bool full=ra+rb==0;
 // possible rest?  every letter gives at least one node; ratio at most 2 (up to 2)
 if(!full&&(ra>2*rb+3||rb>2*ra+3))return 2;
 if(z[2].empty()||z[3].empty()){fprintf(stderr,"two gaps touch\n");exit(1);}
 string w=z[0];vector<array<int,2>> g;auto gap=[&](int a,int b,int side){w+='G';if((int)(w.size()&1)!=side)w+='G';g.push_back({a,b});};
 gap(Ga[0],Ga[1],(j.sI+z[1].size())&1);w+=rev(z[1]);int is=w.size();w+=z[2];gap(Ga[2],Ga[3],(j.sl+z[3].size()-1)&1);w+=rev(z[3]);int js=w.size();w+=z[4];int gs=w.size();if(!full){gap(ra,rb,(1+z[5].size()+1)&1);if(z[5].empty()&&((w.size()-1)&1)!=1){if(w[w.size()-2]=='G')w.pop_back();else w+='G';}}w+=rev(z[5]);
 if(full&&longs(w.substr(js-(int)z[3].size())))return 2;
 if(((w.size()-1)&1)!=1)return 2;
 Fast Q(w,g);const Word&W=Q.F;int p=W.c(0,is,js)-j.al,q=W.c(1,is,js)-j.be;
 auto say=[&](const string&c){string o="@ "+w+" "+to_string(is)+" "+to_string(js)+" "+to_string(p)+" "+to_string(q)+" "+to_string(g.size());for(auto&x:g)o+=" "+to_string(x[0])+" "+to_string(x[1]);o+=" "+c;lock_guard<mutex> l(om);puts(o.c_str());};
 auto hit=[&]{static thread_local mt19937 G(hash<thread::id>()(this_thread::get_id()));return G()%SAMPLE==0;};
 auto no=[&]{if(SAMPLE&&hit())say("X");return 2;};
 if(!z[2].empty()&&cn(z[2][0],j.sI,1)<j.be)return no();
 for(int i=is+1;i<=is+(int)z[2].size();i++)for(int e=js;e<=js+(int)z[4].size();e++)if(W.c(0,i,e)>p){if(W.c(1,i,e)>q)return no();break;}
 if(full)for(int i=is+1;i<=is+(int)z[2].size();i++)for(int e=js;e<=W.L;e++)if(W.c(0,i,e)>p){if(W.c(1,i,e)>q)return no();break;}
 // no cut C1: a suffix with at most p nodes on side 0 has at most q on side 1
 if(full)for(int i=is;i<=is+(int)z[2].size();i++)if(W.c(0,i,W.L)<=p&&W.c(1,i,W.L)>q)return no();
 // y pieces with an unread part of R: too short for T, or possibly parity-type -> forbid by making those cuts unusable
 auto*me=const_cast<Word*>(&W);me->ybig=YB;me->SM=S;me->ygap=full?-1:gs;auto*mr=const_cast<Word*>(&Q.R);mr->ybig=YB;mr->SM=S;me->near=mr->near=300;mr->ygap=full?-1:(int)w.size()-gs-((gs+1<(int)w.size()&&w[gs+1]=='G')?2:1);
 Lay o;auto four=[&]{return Q.form(0,false,p,q,&o)?1:Q.gform(0,3,p,q,&o)?2:Q.five(Q.F,p,q,3,&o)||Q.fiveb(Q.F,p,q,3,8,&o)?3:0;};
 int r=four();string cs;if(!r&&K){Core C(Q);int fo=0;if(C.run(p,q,K,&fo)){r=4;auto&l=C.last;char b[200];sprintf(b,"C %d %d %d %d %d %d %d %d %d %d",p,q,fo,l.a,l.c,l.b,l.e1,l.e2,l.f1,l.f2);cs=b;}}
 if(r>0&&SAMPLE&&hit()){if(r<4){cs="L "+to_string(p)+" "+to_string(q)+" 0 "+to_string(o.r);for(int t=1;t<o.r;t++)cs+=" "+to_string(o.cut[t]);for(int t=0;t<o.r;t++)cs+=" "+to_string(o.ord[t])+" "+to_string(o.e[t])+" "+to_string(o.f[t]);}say(cs);}
 if(!r&&!full){me->yfree=mr->yfree=true;if(four())r=-1;me->yfree=mr->yfree=false;} // only the unknown parity of y is in the way: read the last letters of the word
 if(r>0&&getenv("HOW")){lock_guard<mutex> l(hm);how[string(1,'0'+r)]++;}return r>0?1:r;}
// next letter: for every zone that can be read, count how many of its three values close at once; read the best one (ties: nearest to the window)
static void dfs(const J&j,const Z&z,int c,int rd,long&lv,bool&bad,string&ex){if(bad)return;if(rd>=MX){bad=true;for(int i=0;i<6;i++)ex+=(i?"/":"")+z[i];return;}
 int ra,rb;restof(j,z,ra,rb);bool full=ra+rb==0;static const int o[6]={4,3,2,0,5,1};int best=-1;double bs=-1;bool any=false;array<int,3> bc;for(int x:o){if(full&&(x==4||x==5))continue;array<int,3> ch;double sc=0;for(int l=0;l<3;l++){Z y=z;y[x]+=char('0'+l);if(longs(rev(y[1])+y[2])||longs(rev(y[3])+y[4])||longs(y[0])||longs(y[5]))ch[l]=2;else ch[l]=closed(j,y);sc+=ch[l]>0?1:ch[l]<0&&c>=0?.4:0;}
  sc-=(x==4||x==5?.03:PEN)*z[x].size()+(x==1?P1:0)+(x==0?P0:0);if(c<0&&x==5)sc+=.3;if(best<0||sc>bs)bs=sc,best=x,bc=ch;if(ch[0]>0||ch[1]>0||ch[2]>0)any=true;if(ch[0]>0&&ch[1]>0&&ch[2]>0)break;}
 if(!any&&!full&&z[4].size()+z[5].size()<4+z[2].size()+z[3].size()+z[0].size()){best=c<0||z[4].size()>z[5].size()+1?5:4;for(int l=0;l<3;l++){Z y=z;y[best]+=char('0'+l);bc[l]=longs(rev(y[3])+y[4])||longs(y[5])?2:closed(j,y);}}
 for(int l=0;l<3;l++){if(bc[l]>0){lv+=bc[l]==1;continue;}Z y=z;y[best]+=char('0'+l);dfs(j,y,bc[l],rd+1,lv,bad,ex);}}
int main(int c,char**v){loadtabs(v[1]);int r0=atoi(v[2]),r1=atoi(v[3]);MX=atoi(v[4]);K=atoi(v[5]);if(c>6)sscanf(v[6],"%d,%d,%d,%d",Ga,Ga+1,Ga+2,Ga+3);vector<J> js;
 for(int r=r0;r<=r1;r++)for(int a=0;a<=r;a++){int b=r-a;if(a>2*b+3||b>2*a+3)continue;for(int sI=0;sI<2;sI++)for(int sl=0;sl<2;sl++)for(int al=1;al<=2;al++)for(int be=1;be<=2;be++)if(r>0||sl==1)js.push_back({sI,sl,al,be,a,b});}
 atomic<size_t> nx{0};atomic<long> tot{0},nb{0};map<int,long> by;vector<thread> th;int shown=0,NEX=getenv("NEX")?atoi(getenv("NEX")):5;for(int t=0;t<4;t++)th.emplace_back([&]{size_t i;while((i=nx++)<js.size()){auto&j=js[i];long lv=0;for(char l='0';l<'3';l++){if(cn(l,j.sl,0)<j.al)continue;Z z;z[3]=string(1,l);bool bad=false;string ex;for(char m='0';m<'3';m++){z[2]=string(1,m);/* never empty: it separates the gaps in front of W and inside W */int c0=closed(j,z);if(c0>0)lv+=c0==1;else dfs(j,z,c0,2,lv,bad,ex);}if(bad){nb++;lock_guard<mutex> g(om);by[j.aR+j.bR]++;if(shown++<NEX){printf("OPEN R=(%d,%d) sI%d sl%d al%d be%d %s\n",j.aR,j.bR,j.sI,j.sl,j.al,j.be,ex.c_str());fflush(stdout);}}}tot+=lv;if(getenv("PROG")){lock_guard<mutex> g(om);printf("# R=(%d,%d) sI%d sl%d al%d be%d: %ld\n",j.aR,j.bR,j.sI,j.sl,j.al,j.be,lv);fflush(stdout);}}});for(auto&t:th)t.join();
 fflush(stdout);printf("R of %d..%d nodes, no stretch of %d letters, core %d, at most %d letters: %zu cases, %ld closed, OPEN %ld;",r0,r1,S,K,MX,js.size(),(long)tot,(long)nb);for(auto&x:by)printf(" r%d:%ld",x.first,x.second);for(auto&h:how)printf(" |%s %ld",h.first.c_str(),h.second);puts("");}
