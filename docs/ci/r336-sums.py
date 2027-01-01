import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

ROW = '| R336 | `0f1a5b1` | 50,441 | 119,315 | 22,114 | 429,804 | 429,804 | 0 |'

P = ROOT / 'docs/rounds/sums-audit.md'
s = P.read_text()
assert len(s.encode()) == 4117, len(s.encode())
L = s.split('\n')
i = [k for k, l in enumerate(L) if l.startswith('| R335 |')]
assert len(i) == 1, i
j = i[0]
assert L[j].count('428,122') == 2, L[j]
L.insert(j + 1, ROW)
out = '\n'.join(L)
assert out.count('| R336 |') == 1
assert out.count('429,804') == 2, out.count('429,804')
assert out.count('428,122') == 2
assert out.endswith('\n')
print('sums-audit', len(s.encode()), '->', len(out.encode()), 'row', len(ROW.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

P.write_text(out)
