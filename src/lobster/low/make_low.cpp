// Maker of the end table (not part of the proof: check.cpp believes nothing written here).  Borrows the search of referee A
// (tools/meet/referee/work_lobster_middle_A/endA.cpp) and writes down its decision tree, with every labelling used for small pieces and cores.
// Copy of reader B's make_end.cpp; changes: CC=c (least sizes for distance c), LIGHT=1 (the light window), see endA_low.cpp.
// usage (in the folder of endA's types.txt): make_end RLO RHI OUT      writes OUT.tree, OUT.small, OUT.core   (R of RLO..RHI nodes, one by one)
#define main endmain
#include "endA_low.cpp"
#undef main
static set<tuple<string,int,int>> smallUsed; static map<string,int> coreId; static vector<string> coreLine; static mutex tm_;
static string pl2s(const vector<int>&v){string s;for(int x:v)s+=char(x<10?'0'+x:'a'+x-10);return s;}
static int coreNo(const string&u,const string&v,const CoreSol&c){string key=u+" "+v+" "+to_string(c.pu)+" "+to_string(c.eu)+" "+to_string(c.fv)+" "+to_string(c.qv)+" "+to_string(c.miss);
  lock_guard<mutex>l(tm_);auto it=coreId.find(key);if(it!=coreId.end())return it->second;
  Tree t;int z[2],y[2],sv=startside(v,1);t.word(u,0);int a=t.sp.size(),lu=t.sp.back();t.word(v,sv);int ff=t.sp[a],lv=t.sp.back();sides(u,0,z);sides(v,sv,y);z[0]+=y[0];z[1]+=y[1];vector<int>o(t.n,-1);unsigned us=0,up[2]={0,0};
  function<bool(int)>go=[&](int i)->bool{if(i==t.n)return true;int s=t.side[i];for(int x=0;x<z[s];x++){if(up[s]>>x&1)continue;if((i==0&&x!=c.pu)||(i==lu&&x!=c.eu)||(i==ff&&x!=c.fv)||(i==lv&&x!=c.qv))continue;int g=-1;if(t.par[i]>=0){g=o[t.par[i]]+x;if(g>t.n-2||g==c.miss||(us>>g&1))continue;us|=1u<<g;}up[s]|=1u<<x;o[i]=x;if(go(i+1))return true;up[s]&=~(1u<<x);if(g>=0)us&=~(1u<<g);}return false;};
  if(!go(0)){puts("CORE LOST");exit(1);}int id=coreLine.size();coreLine.push_back(u+" "+v+" "+pl2s(o));coreId[key]=id;return id;}
static string leaf(const Ctx&c,const Hit&h){int k=h.cut.size()-1;const Type&t=h.core?ctypes[h.type]:types[h.type];string s="L"+to_string(k);for(int i=1;i<k;i++)s+=" "+to_string(c.b[h.cut[i]].ch)+":"+to_string(c.b[h.cut[i]].pos);s+=" |";
  for(int i=0;i<k;i++)s+=" "+to_string(h.core&&i==k-1?t.lay[0]:t.lay[i]);s+=" |";
  auto tok=[&](const F&f,const F&z)->string{F d=z-f-1;if(num(f)&&f.c<20)return "+"+to_string(f.c);if(num(d)&&d.c<20)return "-"+to_string(d.c);return "";};
  for(int i=0;i+1<k;i++){const Seg&g=c.sg[h.cut[i]][h.cut[i+1]],&g2=c.sg[h.cut[i+1]][h.cut[i+2]];string a=tok(h.Q[i],g.z[g.s1]);string x="Q";if(a.empty()){a=tok(h.P[i+1],g2.z[g2.s0]);x="P";}if(a.empty()){puts("FAR LINK");exit(1);}s+=" "+to_string(t.bor[i])+x+a;}
  if(h.core)s+=" | "+to_string(coreNo(c.sg[h.cut[0]][h.cut[1]].w,c.sg[h.cut[k-1]][h.cut[k]].w,h.cs));
  for(int i=0;i<k;i++){if(h.core&&(i==0||i==k-1))continue;const Seg&g=c.sg[h.cut[i]][h.cut[i+1]];if(g.full&&g.n.c<19){lock_guard<mutex>l(tm_);smallUsed.insert({g.w,h.P[i].c,h.Q[i].c});}}
  return s+"\n";}
struct Out{string s;long closed=0,open=0;};
static void walk(const St&s,int d,Out&o){Ctx c;if(!build(c,s)){o.s+="X\n";return;}Hit h;if(closes(c,&h)){o.closed++;o.s+=leaf(c,h);return;}if(d>=MAXL){o.open++;o.s+="OPEN\n";return;}
  int best=-1;double bs=-1e9;static const double pri[6]={3,1,0,0,5,5};size_t len[6]={s.S.size(),s.Fe.size(),s.W.size(),s.E.size(),s.Rs.size(),s.Re.size()};
  for(int z=0;z<6;z++){vector<St>v;if(!children(s,c,z,v))continue;int cl=0;for(auto&t:v){Ctx e;build(e,t);cl+=closes(e,0);}double x=-(double)((int)v.size()-cl)*10-(double)len[z]+pri[z];if(x>bs){bs=x;best=z;}if(cl==(int)v.size())break;}
  if(best<0){o.open++;o.s+="OPEN\n";return;}o.s+="S"+to_string(best)+"\n";
  for(char l='0';l<'3';l++){St t=s;switch(best){case 0:t.S+=l;break;case 1:t.Fe=l+t.Fe;break;case 2:t.W+=l;break;case 3:t.E=l+t.E;break;case 4:t.Rs+=l;break;case 5:t.Re=l+t.Re;}walk(t,d+1,o);}}
static bool smallLab(const string&w,int s,int P,int Q,vector<int>&o){Ex e;if(e.run(w,s,P,Q,2000000)==1){o=e.pl;return true;}
  for(int i=1;i<(int)w.size();i++){string x=w.substr(0,i),y=w.substr(i);int zx[2],zy[2];sides(x,s,zx);int sl=(s+i-1)&1,e2=(s+w.size()-1)&1;sides(y,sl^1,zy);if(P>=zx[s]||Q<zx[e2])continue;for(int d=0;d<zx[sl]&&d<zy[sl^1];d++){Ex a,b;if(a.run(x,s,P,zx[sl]-1-d,20000)!=1||b.run(y,sl^1,d,Q-zx[e2],20000)!=1)continue;o=a.pl;Tree t;t.word(y,sl^1);for(int j=0;j<t.n;j++)o.push_back(b.pl[j]+zx[t.side[j]]);return true;}}{Ex e;if(e.run(w,s,P,Q)==1){o=e.pl;return true;}} /* no limit: 22 + 5 + 3 pairs of the light table need it */ return false;}
int main(int c_,char**v){if(c_==2){string w;int P,Q;while(cin>>w>>P>>Q){vector<int>p;if(smallLab(w,0,P,Q,p))printf("%s %d %d %s\n",w.c_str(),P,Q,pl2s(p).c_str());else printf("NONE %s %d %d\n",w.c_str(),P,Q);}return 0;}int lo=atoi(v[1]),hi=atoi(v[2]);string out=v[3];CC=BIG=atoi(getenv("CC"));bool LT=getenv("LIGHT")!=0;addtypes();buildx();vector<St>job;for(int n=lo;n<=hi;n++)for(int a=0;a<=n;a++)for(int da=1;da<3;da++)for(int db=LT?1-(n-a):1;db<(LT?1:3);db++)for(int sI=0;sI<2;sI++)for(int sJ=0;sJ<2;sJ++){St s;s.da=da;s.db=db;s.sI=sI;s.sJ=sJ;s.r[0]=a;s.r[1]=n-a;job.push_back(s);}
  vector<Out>o(job.size());atomic<size_t>nx{0};vector<thread>T;for(int i=0;i<4;i++)T.emplace_back([&]{for(;;){size_t j=nx++;if(j>=job.size())break;BF[0]=max(0,CC+1-job[j].da-job[j].r[0]);BF[1]=max(0,CC+1-job[j].db-job[j].r[1]);walk(job[j],0,o[j]);}});for(auto&t:T)t.join();
  FILE*f=fopen((out+".tree").c_str(),"w");long cl=0,op=0;for(size_t j=0;j<job.size();j++){fprintf(f,"J %d %d %d %d %d %d\n%s",job[j].r[0],job[j].r[1],job[j].da,job[j].db,job[j].sI,job[j].sJ,o[j].s.c_str());cl+=o[j].closed;op+=o[j].open;}fclose(f);
  f=fopen((out+".core").c_str(),"w");for(auto&s:coreLine)fprintf(f,"%s\n",s.c_str());fclose(f);
  f=fopen((out+".small").c_str(),"w");long lost=0;for(auto&[w,P,Q]:smallUsed){vector<int>p;if(!smallLab(w,0,P,Q,p)){lost++;printf("LOST %s %d %d\n",w.c_str(),P,Q);continue;}fprintf(f,"%s %d %d %s\n",w.c_str(),P,Q,pl2s(p).c_str());}fclose(f);
  printf("R %d..%d: closed %ld open %ld, small labellings %zu, cores %zu, lost %ld\n",lo,hi,cl,op,smallUsed.size(),coreLine.size(),lost);}
