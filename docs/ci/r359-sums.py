import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
SA = ROOT / 'docs/rounds/sums-audit.md'

R358 = '| R358 | `b4ebd37` | 64,365 | 143,163 | 21,862 | 467,324 | 467,324 | 0 |'
R359 = '| R359 | `14c94df` | 65,134 | 144,296 | 21,809 | 469,173 | 469,173 | 0 |'

s = SA.read_text()
b0 = len(s.encode())
assert b0 == 5796, b0
L = s.split('\n')
assert len(L) == 83
assert L[54].startswith('| R357 | `905f6b6`'), L[54]
assert L[55] == ''
assert L[81] == R358, L[81]
assert R358.count('|') == 9 and R359.count('|') == 9
assert len(R358.encode()) == 72 and len(R359.encode()) == 72
out = '\n'.join(L[:55] + [R358, R359] + L[55:])
b1 = len(out.encode())
print('sums-audit', b0, '->', b1, 'lines', len(out.split('\n')))
assert out.count('| R359 |') == 1
assert out.count('| R358 |') == 2
assert out.count('469,173') == 2
assert out.count('`14c94df`') == 1

if os.environ.get('DRY'):
    sys.exit(0)

SA.write_text(out)
