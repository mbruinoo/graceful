# stuck labellings of P10, P11, P12 only (groups P10, P11, P12), same format as stuckpaths.py
import sys
sys.argv = ['x', '12']
exec(open('stuckpaths.py').read().replace('for k in range(5, K + 1):', 'for k in range(10, K + 1):'))
