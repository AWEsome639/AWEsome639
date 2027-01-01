import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
P = ROOT / 'docs/rounds/sums-audit.md'
ROW = '| R352 | `7f2579d` | 60,762 | 136,669 | 22,095 | 457,460 | 457,460 | 0 |'

s = P.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 5285, len(s.encode())
assert s.count('457,460') == 0
L = s.split('\n')
i = [k for k, l in enumerate(L) if l.startswith('| R351 |')]
assert len(i) == 1, i
j = i[0]
assert L[j].count('456,020') == 2
assert L[j + 1] == ''
assert len(ROW.encode()) == 72, len(ROW.encode())
L.insert(j + 1, ROW)
out = '\n'.join(L)
assert out.count('| R352 |') == 1
assert out.count('457,460') == 2
assert out.endswith('\n')
print('sums-audit', 5285, '->', len(out.encode()), 'row', len(ROW.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

P.write_text(out)
