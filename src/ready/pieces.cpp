// Run 4: pieces of READY(T',p) under moves of at most k arcs. usage: pieces n k [maxlines]
#include "lines.h"
int main(int c,char**v){int n=atoi(v[1]),K=atoi(v[2]);size_t cap=c>3?atol(v[3]):1000000;Rows R;collect(n,R);int N=n-1;vector<Row*> rows;for(auto&kv:R)rows.push_back(&kv.second);sort(rows.begin(),rows.end(),[](Row*a,Row*b){return a->L.size()>b->L.size();});
 long one=0,skip=0,many=0;size_t big=rows[0]->L.size(),worstn=0;vector<string> out;map<int,long> iso;
 #pragma omp parallel for schedule(dynamic,1)
 for(size_t i=0;i<rows.size();i++){auto&L=rows[i]->L;int m=L.size();if(L.size()>cap){
   #pragma omp atomic
   skip++;continue;}
   vector<int> rest(m);iota(rest.begin(),rest.end(),0);vector<int> sz;while(rest.size()){vector<int> st={rest.back()};rest.pop_back();int s=1;while(st.size()&&rest.size()){int e=st.back();st.pop_back();__m128i l=_mm_loadu_si128((const __m128i*)L[e].a);size_t w=0;for(int f:rest){int q=__builtin_popcount(_mm_movemask_epi8(_mm_cmpeq_epi8(l,_mm_loadu_si128((const __m128i*)L[f].a)))&((2<<N)-2));if(q>=N-K){st.push_back(f);s++;}else rest[w++]=f;}rest.resize(w);}sz.push_back(s);}
   sort(sz.rbegin(),sz.rend());
   #pragma omp critical
   {if(sz.size()==1)one++;else{many++;if((size_t)m>worstn)worstn=m;string s="  "+rows[i]->name+"  pieces";for(size_t q=0;q<sz.size()&&q<8;q++)s+=" "+to_string(sz[q]);out.push_back(s);}}}
 printf("n=%d k=%d rows %zu one piece %ld several %ld skipped %ld; largest row %zu; largest row in several pieces %zu\n",n,K,rows.size(),one,many,skip,big,worstn);sort(out.begin(),out.end());for(size_t i=0;i<out.size()&&i<30;i++)puts(out[i].c_str());}
