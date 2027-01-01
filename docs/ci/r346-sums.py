import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
P = ROOT / 'docs/rounds/sums-audit.md'
ROW = '| R346 | `6dadc28` | 56,853 | 130,035 | 22,079 | 446,901 | 446,901 | 0 |'

s = P.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 4847, len(s.encode())
assert s.count('446,901') == 0
L = s.split('\n')
i = [k for k, l in enumerate(L) if l.startswith('| R345 |')]
assert len(i) == 1, i
j = i[0]
assert L[j].count('445,132') == 2
assert L[j + 1] == ''
L.insert(j + 1, ROW)
out = '\n'.join(L)
assert out.count('| R346 |') == 1
assert out.count('446,901') == 2
assert out.endswith('\n')
print('sums-audit', 4847, '->', len(out.encode()), 'row', len(ROW.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

P.write_text(out)
