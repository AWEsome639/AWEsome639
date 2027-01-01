import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
SA = ROOT / 'docs/rounds/sums-audit.md'

ROW = '| R358 | `b4ebd37` | 64,365 | 143,163 | 21,862 | 467,324 | 467,324 | 0 |'

s = SA.read_text()
b0 = len(s.encode())
assert b0 == 5723, b0
L = s.split('\n')
assert len(L) == 82
assert L[54] == '| R357 | `905f6b6` | 63,672 | 142,092 | 21,932 | 465,630 | 465,630 | 0 |', L[54]
assert len(L[54].encode()) == 72
assert L[55] == ''
assert ROW.count('|') == 9
out = s.rstrip('\n') + '\n' + ROW + '\n'
b1 = len(out.encode())
print('sums-audit', b0, '->', b1, 'row', len(ROW.encode()))
assert out.count('R358') == 1
assert out.count('`b4ebd37`') == 1
assert out.count('467,324') == 2
assert out.count('465,630') == 2
assert out.endswith('| 0 |\n')
assert len(out.split('\n')) == 83

if os.environ.get('DRY'):
    sys.exit(0)

SA.write_text(out)
