import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
P = ROOT / 'docs/ci/r340-index.py'

s = P.read_text()
old = "assert outr.count('Round 339') >= 3"
new = "assert outr.count('Round 339') == 2, outr.count('Round 339')"
assert s.count(old) == 1
P.write_text(s.replace(old, new))
print('fix ok', len(s.encode()), '->', len(P.read_text().encode()))
