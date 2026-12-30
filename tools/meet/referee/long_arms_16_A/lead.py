# Own lead (measured only): is "an eighth" needed?  S_below = step x S_above, everything else as scan.py.
from scan import *
import io, contextlib, re
for step in (Q(11, 10), Q(5, 4), Q(3, 2), Q(2), Q(3), Q(4)):
    b = io.StringIO()
    with contextlib.redirect_stdout(b): run(step, Q(10, 29), 1, 'down', 40, 1)
    got = [tuple(map(int, m)) for m in re.findall(r'built (\d+)/(\d+)', b.getvalue())]
    print('step %s: built %d of %d over %d shapes' % (float(step), sum(a for a, _ in got), sum(c for _, c in got), len(got)), flush=True)
