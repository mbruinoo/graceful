// Maker of small.txt (not part of the proof: check.cpp believes nothing written here).  Labellings of the end pieces of 11 to 18 nodes, put together by cuts and blocks from
// the pieces of Statement T's check (functions of ../check_lobster_middle/build.cpp); what that misses is searched, and what the search misses goes to stderr as "OPEN y q1".
// usage: make_small BLOCKS LABELS MLO MHI I K      (part I of K)
#define NOMAIN
#define main build_main
#include "../check_lobster_middle/build.cpp"
#undef main
struct Lab2{vector<int> par,side,ord;int c[2]={0,0},n,ln;vector<vector<int>> adj;vector<int> f;unsigned u[2],us;long bud;
 Lab2(const S&w,int s){int last=-1;auto add=[&](int p,int sd){par.push_back(p);side.push_back(sd);c[sd]++;return (int)par.size()-1;};for(char ch:w){int a=add(last,s);last=a;if(ch>'0'){int b=add(a,1-s);if(ch=='2')add(b,s);}s^=1;}n=par.size();ln=last;}
 bool go(int i){if(i==n)return true;if(--bud<0)return false;int s=side[i],lo=0,hi=c[s]-1;if(i==ln)lo=hi=f[ln];else if(i==0)lo=hi=f[0];for(int x=lo;x<=hi;x++){if(i&&i!=ln&&(u[s]>>x&1))continue;unsigned g=0;if(i){g=1u<<(f[par[i]]+x);if(us&g)continue;if(i==ln&&0)continue;}us|=g;if(i&&i!=ln)u[s]|=1u<<x;f[i]=x;if(go(i+1))return true;if(i&&i!=ln)u[s]&=~(1u<<x);us&=~g;}return false;}
 bool met(int h,int q,long b){int s0=side[0],s1=side[ln];if(h>=c[s0]||q>=c[s1]||(s0==s1&&h==q&&n>1))return false;f.assign(n,0);f[0]=h;f[ln]=q;u[0]=u[1]=us=0;u[s0]|=1u<<h;u[s1]|=1u<<q;bud=b;return go(0);}};
int main(int c,char**v){{ifstream f(v[1]);S x,y,g;int sg,p,q,P,Q;while(f>>x>>y>>sg>>p>>q>>P>>Q>>g)blk[x+" "+y+" "+to_string(sg)+" "+to_string(p)+" "+to_string(q)].push_back({P,Q,places(g)});}{ifstream f(v[2]);S w,g;int p,q;while(f>>w>>p>>q>>g)lab25[K3(w,p,q)]=places(g);}
 long K=atoi(v[6]),I=atoi(v[5]),words=0,lab=0,open=0,srch=0;for(int m=atoi(v[3]);m<=atoi(v[4]);m++){S w;function<void(int)> rec=[&](int r){if(!r){if((words++)%K!=I)return;int s0=w.size()&1;auto z=count(w,s0);for(int q=0;q<z[1];q++){V f;for(int h:{3,2,4,5})if(f.empty()&&(h<5||!q)){/*exact counts the first side as 0*/f=exact(w,h,q);}
   if(f.empty()){srch++;Lab2 L(w,s0);for(long b:{100000L,1000000L})for(int h:{3,2,4,5})if(f.empty()&&(h<5||!q)&&L.met(h,q,b))f=L.f;}
   if(f.empty()){open++;fprintf(stderr,"OPEN %s %d\n",w.c_str(),q);continue;}lab++;printf("%s %d ",w.c_str(),q);for(int x:f)putchar(x<10?'0'+x:'a'+x-10);puts("");}return;}for(int l=0;l<3&&l<r;l++){w+=char('0'+l);if(legal(w.size()>6?w.substr(w.size()-6):w))rec(r-l-1);w.pop_back();}};rec(m);}
 fprintf(stderr,"# nodes %s..%s part %ld: %ld labellings, %ld searched, %ld open\n",v[3],v[4],I,lab,srch,open);}
