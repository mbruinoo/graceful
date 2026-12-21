#!/bin/bash
# fetch.sh: pull the rows to mine from the scratch store into out/*.tsv (class live size line n tree). Needs SCRATCH_URL.
cd "$(dirname "$0")"; mkdir -p out; S=../../tools/scratch/scratch.py
page() { # page OUTFILE WHERE LIVE_EXPR
  : > $1; last=0
  while :; do
    python3 $S query "select max(id)::text id, string_agg(l, E'\n') t from (select id, concat_ws(E'\t', data->>'class', $3, data->>'size', case when jsonb_typeof(data->'line')='array' then replace(replace(replace(data->>'line',' ',''),'[',''),']','') else data->>'line' end, n, tree) l from scratch where $2 and id > $last order by id limit 24000) q" > out/page.json
    last=$(python3 -c "
import json;r=json.loads(open('out/page.json').read())
if r['t']: open('$1','a').write(r['t']+'\n')
print(r['id'] or 'end')")
    [ "$last" = end ] && break
  done; rm -f out/page.json; wc -l $1; }
page out/st_opening.tsv "kind='opening'" "data->>'live'"
page out/st_dead.tsv "kind='dead' and run like 'src/opening%'" "'0'"
page out/st_line.tsv "kind='line' and data->>'verdict' like 'live%'" "'1'"
