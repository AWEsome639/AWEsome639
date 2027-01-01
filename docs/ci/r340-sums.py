import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
P = ROOT / 'docs/rounds/sums-audit.md'
ROW = '| R340 | `e0cc435` | 52,960 | 123,503 | 22,180 | 436,577 | 436,577 | 0 |'

s = P.read_text()
assert len(s.encode()) == 4409, len(s.encode())
assert s.count('436,577') == 0
assert s.count('434,879') == 2
L = s.split('\n')
i = [k for k, l in enumerate(L) if l.startswith('| R339 |')]
assert len(i) == 1, i
j = i[0]
assert L[j].count('434,879') == 2, L[j]
assert L[j + 1] == ''
L.insert(j + 1, ROW)
out = '\n'.join(L)
assert out.count('| R340 |') == 1
assert out.count('436,577') == 2, out.count('436,577')
assert out.count('434,879') == 2
assert out.endswith('\n')
print('sums-audit', len(s.encode()), '->', len(out.encode()), 'row', len(ROW.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

P.write_text(out)
