import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
P = ROOT / 'docs/rounds/sums-audit.md'
ROW = '| R343 | `1b11e62` | 54,907 | 126,759 | 22,125 | 441,725 | 441,725 | 0 |'

s = P.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 4628, len(s.encode())
assert s.count('441,725') == 0
L = s.split('\n')
i = [k for k, l in enumerate(L) if l.startswith('| R342 |')]
assert len(i) == 1, i
j = i[0]
assert L[j].count('439,910') == 2
assert L[j + 1] == ''
L.insert(j + 1, ROW)
out = '\n'.join(L)
assert out.count('| R343 |') == 1
assert out.count('441,725') == 2, out.count('441,725')
assert out.count('439,910') == 2
assert out.endswith('\n')
print('sums-audit', 4628, '->', len(out.encode()), 'row', len(ROW.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

P.write_text(out)
