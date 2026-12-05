# save_handback.py "<first line of the report>" out/path/REPORT.md
# Copies a helper's hand-back report verbatim from the session transcript into the repo (helpers cannot write report files).
import json,sys,glob,os
key,out=sys.argv[1],sys.argv[2]; got=None
def walk(o):
    global got
    if isinstance(o,str):
        if key in o and '[Subagent hand-back]' in o and 'save_handback' not in o and (got is None or len(o)>len(got)): got=o
    elif isinstance(o,dict):
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
for T in glob.glob('/root/.claude/projects/-home-user-graceful/*.jsonl'):
    for line in open(T):
        if key in line:
            try: walk(json.loads(line))
            except Exception: pass
assert got,'not found'
i=got.index(key); j=got.find('</agent-message>',i)
body='\n'.join(l[2:] if l.startswith('  ') else l for l in got[i:j].split('\n')).rstrip()+'\n'
os.makedirs(os.path.dirname(out),exist_ok=True)
open(out,'w').write('<!-- Helper hand-back, saved verbatim by the coordinator. -->\n\n'+body); print(out,len(body))
