# mk.py: writes WRITEUP.md from writeup.src, turning (~x) into a GitHub link into this repository
import re
B='https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/'
t=open('writeup.src').read()
t=re.sub(r'\(~([^)]+)\)',lambda m:'('+B+(m[1][1:] if m[1][0]=='/' else 'src/pdmine/'+m[1])+')',t)
open('WRITEUP.md','w').write(t)
