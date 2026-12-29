// realize.cpp: LONG_ARMS_6.md. Reads a rough labelling written by ride.py, builds a real tree with blocks of about
// len*L nodes (random lobster words), labels it and tests the alpha-labelling from the definition. The tree building,
// the piece labelling and the test are those of ../longarms3/rough.cpp.   usage: realize cert L [L ...]
#define main rough_main
#include "../longarms3/rough.cpp"
#undef main
int main(int c,char**v){
  Model m;State st;map<int,array<double,3>>B;map<int,int>jn;vector<pair<int,double>>ord;string line;ifstream f(v[1]);
  struct R{int id,j,pin,top;double len;};vector<R>bs;vector<array<int,5>>es;
  while(getline(f,line)){istringstream q(line);char t;q>>t;if(t=='B'){R r;q>>r.id>>r.j>>r.len>>r.pin>>r.top;bs.push_back(r);}else if(t=='E'){array<int,5>e;for(int&x:e)q>>x;es.push_back(e);}}
  m.B=bs.size();m.isJ.assign(m.B,0);m.stretch.assign(m.B,-1);st.fr.assign(m.B,1);st.rig.assign(m.B,0);st.top.assign(m.B,0);
  for(auto&r:bs){st.ord.push_back(r.id);m.isJ[r.id]=r.j;if(!r.j){m.stretch[r.id]=m.segs.size();m.segs.push_back({r.id});m.tot.push_back(r.len);st.rig[r.id]=r.pin;st.top[r.id]=r.top;}}
  for(auto&e:es){m.E.push_back({e[0],e[1],e[2],e[3]});st.lev.push_back(e[4]);}
  assert((int)m.E.size()==m.B-1);
  for(int a=2;a<c;a++){long L=atol(v[a]);rng.seed(1);string why;int tot=0;
    if(realize(m,st,L,why,tot)){printf("  %d blocks, L=%ld: EXACT alpha-labelling checked (%d nodes)\n",m.B,L,tot);return 0;}
    printf("  L=%ld: not realized: %s\n",L,why.c_str());fflush(stdout);}
  return 2;}
