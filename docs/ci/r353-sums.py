import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
P = ROOT / 'docs/rounds/sums-audit.md'
ROW = '| R353 | `2a3ce53` | 61,387 | 137,768 | 22,083 | 459,172 | 459,172 | 0 |'

s = P.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 5358, len(s.encode())
assert s.count('459,172') == 0
assert s.count('457,460') == 2
L = s.split('\n')
i = [k for k, l in enumerate(L) if l.startswith('| R352 |')]
assert len(i) == 1, i
j = i[0]
assert L[j].count('457,460') == 2
assert L[j + 1] == ''
assert len(ROW.encode()) == 72, len(ROW.encode())
L.insert(j + 1, ROW)
out = '\n'.join(L)
assert out.count('459,172') == 2
assert out.count('| R353 |') == 1
assert out.count('| R352 |') == 1
assert out.endswith('\n')
print('sums', 5358, '->', len(out.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

P.write_text(out)
