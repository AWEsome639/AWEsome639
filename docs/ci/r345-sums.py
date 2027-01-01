import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
P = ROOT / 'docs/rounds/sums-audit.md'
ROW = '| R345 | `e313d4c` | 56,165 | 128,947 | 22,086 | 445,132 | 445,132 | 0 |'

s = P.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 4774, len(s.encode())
assert s.count('445,132') == 0
L = s.split('\n')
i = [k for k, l in enumerate(L) if l.startswith('| R344 |')]
assert len(i) == 1, i
j = i[0]
assert L[j].count('443,507') == 2
assert L[j + 1] == ''
L.insert(j + 1, ROW)
out = '\n'.join(L)
assert out.count('| R345 |') == 1
assert out.count('445,132') == 2, out.count('445,132')
assert out.count('443,507') == 2
assert out.endswith('\n')
print('sums-audit', 4774, '->', len(out.encode()), 'row', len(ROW.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

P.write_text(out)
