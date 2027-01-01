import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
P = ROOT / 'docs/rounds/sums-audit.md'
ROW = '| R349 | `75b1701` | 58,972 | 133,373 | 22,072 | 452,351 | 452,351 | 0 |'

s = P.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 5066, len(s.encode())
assert s.count('452,351') == 0
L = s.split('\n')
i = [k for k, l in enumerate(L) if l.startswith('| R348 |')]
assert len(i) == 1, i
j = i[0]
assert L[j].count('450,533') == 2
assert L[j + 1] == ''
L.insert(j + 1, ROW)
out = '\n'.join(L)
assert out.count('| R349 |') == 1
assert out.count('452,351') == 2
assert out.endswith('\n')
print('sums-audit', 5066, '->', len(out.encode()), 'row', len(ROW.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

P.write_text(out)
