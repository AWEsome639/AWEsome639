import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
P = ROOT / 'docs/rounds/sums-audit.md'

ROW = '| R338 | `67e1a14` | 51,727 | 121,342 | 22,185 | 433,188 | 433,188 | 0 |'

s = P.read_text()
assert len(s.encode()) == 4263, len(s.encode())
L = s.split('\n')
i = [k for k, l in enumerate(L) if l.startswith('| R337 |')]
assert len(i) == 1, i
j = i[0]
assert L[j].count('431,453') == 2, L[j]
assert L[j + 1] == ''
L.insert(j + 1, ROW)
out = '\n'.join(L)
assert out.count('| R338 |') == 1
assert out.count('433,188') == 2, out.count('433,188')
assert out.count('431,453') == 2
assert out.endswith('\n')

print('sums-audit', len(s.encode()), '->', len(out.encode()), 'row', len(ROW.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

P.write_text(out)
