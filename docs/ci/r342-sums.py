import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
P = ROOT / 'docs/rounds/sums-audit.md'
ROW = '| R342 | `017b41e` | 54,176 | 125,661 | 22,139 | 439,910 | 439,910 | 0 |'

s = P.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 4555, len(s.encode())
assert s.count('439,910') == 0
L = s.split('\n')
i = [k for k, l in enumerate(L) if l.startswith('| R341 |')]
assert len(i) == 1, i
j = i[0]
assert L[j].count('438,296') == 2, L[j]
assert L[j + 1] == ''
L.insert(j + 1, ROW)
out = '\n'.join(L)
assert out.count('| R342 |') == 1
assert out.count('439,910') == 2, out.count('439,910')
assert out.count('438,296') == 2
assert out.endswith('\n')
print('sums-audit', 4555, '->', len(out.encode()), 'row', len(ROW.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

P.write_text(out)
