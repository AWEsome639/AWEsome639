import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

ROW = '| R337 | `6d45789` | 51,088 | 120,283 | 22,148 | 431,453 | 431,453 | 0 |'

P = ROOT / 'docs/rounds/sums-audit.md'
s = P.read_text()
assert len(s.encode()) == 4190, len(s.encode())
L = s.split('\n')
i = [k for k, l in enumerate(L) if l.startswith('| R336 |')]
assert len(i) == 1, i
j = i[0]
assert L[j].count('429,804') == 2, L[j]
L.insert(j + 1, ROW)
out = '\n'.join(L)
assert out.count('| R337 |') == 1
assert out.count('431,453') == 2, out.count('431,453')
assert out.count('429,804') == 2
assert out.endswith('\n')
print('sums-audit', len(s.encode()), '->', len(out.encode()), 'row', len(ROW.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

P.write_text(out)
