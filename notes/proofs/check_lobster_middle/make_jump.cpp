// Maker of the jump table (believed by nobody).  Borrows referee A's search (tools/meet/referee/work_middle_cut_A/jumpA.cpp) and writes the reading tree.
// usage: make_jump CORE LETTERS > jump.txt
#define main jumpmain
#include "jumpA.cpp"
#undef main
static string leaf(const string&S,const string&E,const string&bf,const string&af){for(size_t a=1;a<=S.size();a++)for(size_t b=1;b<=E.size();b++){string u=S.substr(0,a),v=E.substr(E.size()-b);if(sz(u)+sz(v)>CORE)continue;for(auto&o:opts(u,v)){
    int j=99;if(o[0]==0&&o[1]==1)j=0;int t=2;if(j==99&&t==o[0]&&o[1]==0)j=1;for(size_t k=0;k<af.size()&&j==99;k++){int s=1-(k&1);t+=s?(af[k]=='0'?0:1):(af[k]=='2'?2:1);if(t==o[0]&&s==o[1])j=k+2;}
    t=0;for(size_t k=0;k<bf.size()&&j==99;k++){char ch=bf[bf.size()-1-k];int s=1-(k&1);t-=s?(ch=='0'?0:1):(ch=='2'?2:1);if(t==o[0]&&(s^1)==o[1])j=-(int)k-1;}
    if(j==99)continue;for(auto&r:recs)if(r.u==u&&r.v==v&&r.tau==o[0]&&r.s1==o[1]){string p;for(int x:r.pl)p+=char(x<10?'0'+x:'a'+x-10);return "L "+u+" "+v+" "+to_string(j)+" "+to_string(r.d1)+" "+to_string(r.d2)+" "+to_string(r.e)+" "+to_string(r.f)+" "+p;}}}return "";}
static long nopen=0;
static void walk(string S,string E,string bf,string af,int turn){if(!K(S)||!K(E)||!K(bf+"2"+af)){puts("X");return;}string l=leaf(S,E,bf,af);if(l.size()){puts(l.c_str());return;}if((int)(S.size()+E.size()+bf.size()+af.size())>=READ){nopen++;puts("OPEN");return;}
  int k=turn%4;printf("S%d\n",k);for(char c='0';c<'3';c++){if(k==0)walk(S+c,E,bf,af,turn+1);else if(k==1)walk(S,c+E,bf,af,turn+1);else if(k==2)walk(S,E,bf,af+c,turn+1);else walk(S,E,c+bf,af,turn+1);}}
int main(int,char**v){CORE=atoi(v[1]);READ=atoi(v[2]);walk("","","","",0);fprintf(stderr,"open %ld\n",nopen);}
