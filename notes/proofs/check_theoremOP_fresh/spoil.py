"""Spoil one line at a time in a copy of the program kept in memory: each must be noticed."""
import sys, io, contextlib, types, pathlib
H = pathlib.Path(__file__).parent
SP = [('build.py', "B.piece(A, 3)", "B.piece(A, 2)", 'A alone in tier 2, not 3'),
      ('build.py', "if not any(a in got for a in B.above(m, A))]", "if any(a in got for a in B.above(m, A))] or list(got)", 'm not topmost'),
      ('build.py', "E.choose(a, b, D*D, -U, forms)", "E.choose(a, b, D*D, 0, forms)", 'z round, not -u'),
      ('build.py', "(l, G-2*x-U, 'F')]", "(l, G-2*x-U-1, 'F')]", 'l off by one'),
      ('build.py', "B.cut -= {m, w}", "B.cut -= set()", 'surplus absorbers left cut (R4)'),
      ('engine.py', "E.S = H1+2*E.X[1]", "E.S = H1+2*E.X[1]+2*D3", 'S'),
      ('engine.py', "d = bad[-1]", "d = free[-1]", 'debts dealt blindly')]
for f, a, b, name in SP:
    src = {n: (H/n).read_text() for n in ('engine.py', 'build.py', 'run_plus.py')}
    assert a in src[f], name; src[f] = src[f].replace(a, b)
    for n in ('engine', 'build'): sys.modules.pop(n, None)
    for n in ('engine', 'build'):
        m = types.ModuleType(n); sys.modules[n] = m; exec(src[n+'.py'], m.__dict__)
    sys.argv = ['x', '0', '3000', '100', '46', '226']; out = io.StringIO(); got = 'NOT NOTICED'
    try:
        with contextlib.redirect_stdout(out): exec(src['run_plus.py'], {'__name__': 'x'})
    except Exception as e: got = 'noticed: '+type(e).__name__+' '+str(e)[:60]+' '+out.getvalue().strip()[:40]
    print(f'{name:36s}', got)
