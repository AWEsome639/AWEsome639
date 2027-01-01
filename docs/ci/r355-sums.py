import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
SUMS = ROOT / 'docs/rounds/sums-audit.md'

ROW = '| R355 | `32e4393` | 62,556 | 139,970 | 22,064 | 462,524 | 462,524 | 0 |'

s = SUMS.read_text()
assert s.endswith('\n')
b0 = len(s.encode())
assert b0 == 5504, b0
L = s.split('\n')
assert len(L) == 79
assert L[51].startswith('| R354 | `0afd6d0` |')
assert len(L[51].encode()) == 72
assert L[52] == ''
assert s.count('| R355 |') == 0
L.insert(52, ROW)
t = '\n'.join(L)
b1 = len(t.encode())
print('sums-audit', b0, '->', b1, 'row', len(ROW.encode()))
assert b1 == 5577, b1
assert t.count('| R355 |') == 1
assert t.count('462,524') == 2
assert len(L) == 80

if os.environ.get('DRY'):
    sys.exit(0)

SUMS.write_text(t)
