// Which windows are stuck for the layouts M,x,y,N / M,{x,z},y,N / M,y,x,z,N, wherever the window slides?
// State: letters around the window's two ends (I0|I ... J1|J2), sides, al = a(W)-p, be = b(W)-q.  Slide: drop the first letter of W, take letters on the right until W has p+1 nodes on side 0 again.
// A state is kept if SOME three letters at each end of the word (F,K) leave it stuck.  Printed: the cycles of the graph of stuck states = the only words in which the window can slide for ever and stay stuck.
#define main zones_main
#include "zones.cpp"
#undef main
static int D0,D1,D2,D3; // depths of I0, I, J1, J2
struct St{int sI,sl,al,be;string i0,i,j1,j2;bool operator<(const St&o)const{return tie(sI,sl,al,be,i0,i,j1,j2)<tie(o.sI,o.sl,o.al,o.be,o.i0,o.i,o.j1,o.j2);}};
static int cnt(char l,int side,int s){int own=l=='2'?2:1,o=l=='0'?0:1;return side==s?own:o;} // nodes on side s of a letter whose spine node is on `side`
static set<St> S;static mutex sm;static int BLO=-12;
static void rec(const Job&J,Z&z,int step){ if(closed(J,z))return;
 static vector<int> seq;static once_flag of;call_once(of,[]{int m[6]={3,D0,D1,D2,D3,3};int h[6]={0,0,0,1,0,0};bool any=true;while(any){any=false;for(int x:{ZI,ZJ2,ZJ1,ZF,ZK,ZI0})if(h[x]<m[x]){h[x]++;seq.push_back(x);any=true;}}});
 if(step==(int)seq.size()){lock_guard<mutex> l(sm);S.insert({J.sI,J.sl,J.al,J.be,z[ZI0],z[ZI],z[ZJ1],z[ZJ2]});return;}
 int b=seq[step];for(char c='0';c<'3';c++){z[b]+=c;string a=rev(z[ZI0])+z[ZI],d=rev(z[ZJ1])+z[ZJ2];if(a.find("000")==string::npos&&d.find("000")==string::npos&&z[ZF].find("000")==string::npos&&z[ZK].find("000")==string::npos)rec(J,z,step+1);z[b].pop_back();}}
int main(int c,char**v){loadtabs(v[1]);D0=atoi(v[2]);D1=atoi(v[3]);D2=atoi(v[4]);D3=atoi(v[5]);int bhi=atoi(v[6]);BLO=atoi(v[7]);XM=getenv("XM")?atoi(getenv("XM")):3;mode='A';anyw=true;K=0;int sl=25,g=30+sl;Scen sc={{330,300},{g+20,g+20},{40,40},"both"};
 if(c>8&&v[8][0]=='a')sc={{330,300},{30+sl,35},{60,30},"a"};if(c>8&&v[8][0]=='b')sc={{330,300},{40,45+sl},{45,37+sl},"b"};
 if(getenv("SIZES")){int x[6];sscanf(getenv("SIZES"),"%d,%d,%d,%d,%d,%d",x,x+1,x+2,x+3,x+4,x+5);sc={{x[0],x[1]},{x[2],x[3]},{x[4],x[5]},"given sizes"};} // gap sizes: N, M, y (nodes on side 0, side 1)
 vector<Job> js;for(int sI=0;sI<2;sI++)for(int l=0;l<2;l++)for(int al=1;al<=2;al++)for(int be=BLO;be<=bhi;be++)js.push_back({"",sI,l,al,be,sc});
 struct T3{int j;char l;};vector<T3> t3;for(int j=0;j<(int)js.size();j++)for(char l='0';l<'3';l++)if(cnt(l,js[j].sl,0)>=js[j].al)t3.push_back({j,l});
 atomic<size_t> nx{0};vector<thread> th;for(int t=0;t<4;t++)th.emplace_back([&]{size_t i;while((i=nx++)<t3.size()){Z z;z[ZJ1]=string(1,t3[i].l);rec(js[t3[i].j],z,0);}});for(auto&t:th)t.join();
 vector<St> V(S.begin(),S.end());map<St,int> id;for(int i=0;i<(int)V.size();i++)id[V[i]]=i;printf("stuck states %zu\n",V.size());
 vector<vector<int>> E(V.size()),B(V.size());
 for(int i=0;i<(int)V.size();i++){vector<St> now={V[i]};{St&s=now[0];char l=s.i[0];s.al-=cnt(l,s.sI,0);s.be-=cnt(l,s.sI,1);s.sI^=1;s.i0=(string(1,l)+s.i0).substr(0,D0);s.i=s.i.substr(1);}
  // new last letter of I: any
  vector<St> a;for(char l='0';l<'3';l++){St s=now[0];s.i+=l;a.push_back(s);}
  while(a.size()){St s=a.back();a.pop_back();if(s.al>=1){if(s.be<BLO)s.be=BLO;auto it=id.find(s);if(it!=id.end()){E[i].push_back(it->second);B[it->second].push_back(i);}continue;}
   char l=s.j2[0];s.sl^=1;s.al+=cnt(l,s.sl,0);s.be+=cnt(l,s.sl,1);s.j1=(string(1,l)+s.j1).substr(0,D2);s.j2=s.j2.substr(1);for(char m='0';m<'3';m++){St u=s;u.j2+=m;a.push_back(u);}}}
 // keep states on two-way infinite walks
 vector<int> o(V.size()),in(V.size());vector<char> dead(V.size());vector<int> q;for(int i=0;i<(int)V.size();i++){o[i]=E[i].size();in[i]=B[i].size();if(!o[i]||!in[i]){dead[i]=1;q.push_back(i);}}
 while(q.size()){int i=q.back();q.pop_back();for(int j:B[i])if(!dead[j]&&--o[j]==0){dead[j]=1;q.push_back(j);}for(int j:E[i])if(!dead[j]&&--in[j]==0){dead[j]=1;q.push_back(j);}}
 // longest walk through stuck states that are not on the endless slide (these states form no cycle)
 {vector<int> len(V.size(),-1);bool cyc=false;vector<char> st(V.size());function<int(int)> f=[&](int i)->int{if(dead[i]==0)return 0;if(st[i]==1){cyc=true;return 0;}if(len[i]>=0)return len[i];st[i]=1;int b=0;for(int j:E[i])b=max(b,f(j));st[i]=2;return len[i]=b+1;};int b=0;for(int i=0;i<(int)V.size();i++)if(dead[i])b=max(b,f(i));printf("longest stuck stretch outside the endless slide: %d windows%s\n",b,cyc?" (CYCLE)":"");}
 if(getenv("PERBE")){map<int,array<int,2>> h;for(int i=0;i<(int)V.size();i++)h[V[i].be][!dead[i]]++;printf("by be (stuck, of these on the endless slide):");for(auto&x:h)printf(" %d:%d,%d",x.first,x.second[0]+x.second[1],x.second[1]);puts("");}
 int al=0;map<string,int> kinds;for(int i=0;i<(int)V.size();i++)if(!dead[i]){al++;auto&s=V[i];kinds[string("sI")+char('0'+s.sI)+" sl"+char('0'+s.sl)+" al"+to_string(s.al)+" "+rev(s.i0)+"|"+s.i+" .. "+rev(s.j1)+"|"+s.j2]++;}
 printf("on an endless stuck slide: %d states, %zu up to the offset be\n",al,kinds.size());int k=0;for(auto&x:kinds)if(k++<8)printf("  %s  (%d values of be)\n",x.first.c_str(),x.second);}
