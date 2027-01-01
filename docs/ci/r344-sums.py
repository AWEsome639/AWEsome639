import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
P = ROOT / 'docs/rounds/sums-audit.md'
ROW = '| R344 | `edb4237` | 55,568 | 127,868 | 22,137 | 443,507 | 443,507 | 0 |'

s = P.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 4701, len(s.encode())
assert s.count('443,507') == 0
L = s.split('\n')
i = [k for k, l in enumerate(L) if l.startswith('| R343 |')]
assert len(i) == 1, i
j = i[0]
assert L[j].count('441,725') == 2
assert L[j + 1] == ''
L.insert(j + 1, ROW)
out = '\n'.join(L)
assert out.count('| R344 |') == 1
assert out.count('443,507') == 2, out.count('443,507')
assert out.count('441,725') == 2
assert out.endswith('\n')
print('sums-audit', 4701, '->', len(out.encode()), 'row', len(ROW.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

P.write_text(out)
