import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
P = ROOT / 'docs/rounds/sums-audit.md'
ROW = '| R347 | `0460a54` | 57,567 | 131,150 | 22,066 | 448,717 | 448,717 | 0 |'

s = P.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 4920, len(s.encode())
assert s.count('448,717') == 0
L = s.split('\n')
i = [k for k, l in enumerate(L) if l.startswith('| R346 |')]
assert len(i) == 1, i
j = i[0]
assert L[j].count('446,901') == 2
assert L[j + 1] == ''
L.insert(j + 1, ROW)
out = '\n'.join(L)
assert out.count('| R347 |') == 1
assert out.count('448,717') == 2
assert out.endswith('\n')
print('sums-audit', 4920, '->', len(out.encode()), 'row', len(ROW.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

P.write_text(out)
