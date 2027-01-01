import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
P = ROOT / 'docs/rounds/sums-audit.md'
ROW = '| R350 | `f7bc525` | 59,655 | 134,485 | 22,069 | 454,143 | 454,143 | 0 |'

s = P.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 5139, len(s.encode())
assert s.count('454,143') == 0
L = s.split('\n')
i = [k for k, l in enumerate(L) if l.startswith('| R349 |')]
assert len(i) == 1, i
j = i[0]
assert L[j].count('452,351') == 2
assert L[j + 1] == ''
L.insert(j + 1, ROW)
out = '\n'.join(L)
assert out.count('| R350 |') == 1
assert out.count('454,143') == 2
assert out.endswith('\n')
print('sums-audit', 5139, '->', len(out.encode()), 'row', len(ROW.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

P.write_text(out)
