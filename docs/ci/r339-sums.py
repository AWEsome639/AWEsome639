import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
P = ROOT / 'docs/rounds/sums-audit.md'

ROW = '| R339 | `c168b22` | 52,334 | 122,409 | 22,202 | 434,879 | 434,879 | 0 |'

s = P.read_text()
assert len(s.encode()) == 4336, len(s.encode())
assert s.count('434,879') == 0
L = s.split('\n')
i = [k for k, l in enumerate(L) if l.startswith('| R338 |')]
assert len(i) == 1, i
j = i[0]
assert L[j].count('433,188') == 2, L[j]
assert L[j + 1] == ''
L.insert(j + 1, ROW)
out = '\n'.join(L)
assert out.count('| R339 |') == 1
assert out.count('434,879') == 2, out.count('434,879')
assert out.count('433,188') == 2
assert out.endswith('\n')

print('sums-audit', len(s.encode()), '->', len(out.encode()), 'row', len(ROW.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

P.write_text(out)
