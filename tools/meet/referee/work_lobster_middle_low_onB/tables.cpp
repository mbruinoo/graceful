// tables C [threads]: my own search for the endings (heavy; good with y of 2..18 nodes) at distance C
#include "ends.hpp"
#include "tables.hpp"
int main(int c,char**v){C=atoi(v[1]);int nt=c>2?atoi(v[2]):4;Tables T;T.make(nt,true);if(c>3)T.save(v[3]);return 0;}
