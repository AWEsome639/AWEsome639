import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
SUMS = ROOT / 'docs/rounds/sums-audit.md'
REC = ROOT / 'docs/rounds/round-354.md'

ROW = '| R354 | `0afd6d0` | 62,016 | 138,862 | 22,082 | 460,894 | 460,894 | 0 |'

# ---------- sums-audit ----------
s = SUMS.read_text()
assert s.endswith('\n')
b0 = len(s.encode())
assert b0 == 5431, b0
L = s.split('\n')
assert len(L) == 78
assert L[50].startswith('| R353 | `2a3ce53` |')
assert len(L[50].encode()) == 72
assert L[51] == ''
assert s.count('| R354 |') == 0
L.insert(51, ROW)
t = '\n'.join(L)
b1 = len(t.encode())
print('sums-audit', b0, '->', b1, 'row', len(ROW.encode()))
assert b1 == 5504, b1
assert t.count('| R354 |') == 1
assert t.count('460,894') == 2
assert len(L) == 79

# ---------- round-354 record fix ----------
r = REC.read_text()
assert r.endswith('\n')
c0 = len(r.encode())
assert c0 == 5113, c0
assert r.count('样拄') == 1
assert r.count('| `docs/rounds/sums-audit.md` | 5,431 | 5,503 | +72 |') == 1
v = r.replace('别照上一轮的样拄。', '别照上一轮的样抄。', 1)
v = v.replace('| `docs/rounds/sums-audit.md` | 5,431 | 5,503 | +72 |', '| `docs/rounds/sums-audit.md` | 5,431 | 5,504 | +73 |', 1)
c1 = len(v.encode())
print('round-354', c0, '->', c1)
assert c1 == 5113
assert v.count('样拄') == 0 and v.count('样抄') == 1
assert v.count('5,503') == 0 and v.count('5,504') == 1

if os.environ.get('DRY'):
    sys.exit(0)

SUMS.write_text(t)
REC.write_text(v)
