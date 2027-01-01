import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
SUMS = ROOT / 'docs/rounds/sums-audit.md'

ROW = '| R357 | `905f6b6` | 63,672 | 142,092 | 21,932 | 465,630 | 465,630 | 0 |'

s = SUMS.read_text()
assert s.endswith('\n')
b0 = len(s.encode())
assert b0 == 5650, b0
L = s.split('\n')
assert len(L) == 81
assert L[53].startswith('| R356 | `49506a2` |')
assert len(L[53].encode()) == 72
assert L[54] == ''
assert s.count('| R357 |') == 0
L.insert(54, ROW)
t = '\n'.join(L)
b1 = len(t.encode())
print('sums-audit', b0, '->', b1, 'row', len(ROW.encode()))
assert b1 == 5723, b1
assert t.count('| R357 |') == 1
assert t.count('465,630') == 2
assert len(L) == 82

if os.environ.get('DRY'):
    sys.exit(0)

SUMS.write_text(t)
