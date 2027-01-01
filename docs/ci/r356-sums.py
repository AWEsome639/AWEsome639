import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
SUMS = ROOT / 'docs/rounds/sums-audit.md'

ROW = '| R356 | `49506a2` | 63,101 | 141,041 | 21,980 | 464,056 | 464,056 | 0 |'

s = SUMS.read_text()
assert s.endswith('\n')
b0 = len(s.encode())
assert b0 == 5577, b0
L = s.split('\n')
assert len(L) == 80
assert L[52].startswith('| R355 | `32e4393` |')
assert len(L[52].encode()) == 72
assert L[53] == ''
assert s.count('| R356 |') == 0
L.insert(53, ROW)
t = '\n'.join(L)
b1 = len(t.encode())
print('sums-audit', b0, '->', b1, 'row', len(ROW.encode()))
assert b1 == 5650, b1
assert t.count('| R356 |') == 1
assert t.count('464,056') == 2
assert len(L) == 81

if os.environ.get('DRY'):
    sys.exit(0)

SUMS.write_text(t)
