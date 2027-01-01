import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
P = ROOT / 'docs/rounds/sums-audit.md'
ROW = '| R348 | `41173b1` | 58,280 | 132,265 | 22,054 | 450,533 | 450,533 | 0 |'

s = P.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 4993, len(s.encode())
assert s.count('450,533') == 0
L = s.split('\n')
i = [k for k, l in enumerate(L) if l.startswith('| R347 |')]
assert len(i) == 1, i
j = i[0]
assert L[j].count('448,717') == 2
assert L[j + 1] == ''
L.insert(j + 1, ROW)
out = '\n'.join(L)
assert out.count('| R348 |') == 1
assert out.count('450,533') == 2
assert out.endswith('\n')
print('sums-audit', 4993, '->', len(out.encode()), 'row', len(ROW.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

P.write_text(out)
