import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
P = ROOT / 'docs/rounds/round-353.md'

OLD = '| `docs/rounds/sums-audit.md` | 5,358 | 5,430 | +72 |'
NEW = '| `docs/rounds/sums-audit.md` | 5,358 | 5,431 | +73 |'

s = P.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 4933, len(s.encode())
assert s.count(OLD) == 1
assert s.count('5,431') == 0
t = s.replace(OLD, NEW)
assert t.count(NEW) == 1
assert t.count('+72') == 0
assert len(t.encode()) == 4933
assert t.endswith('\n')
print('round-353 fix', len(s.encode()), '->', len(t.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

P.write_text(t)
