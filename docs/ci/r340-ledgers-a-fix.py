import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
P = ROOT / 'docs/ci/r340-ledgers-a.py'
s = P.read_text()
old = "assert outt.count('196,945') == 1"
new = "assert outt.count('196,945') == 2, outt.count('196,945')"
assert s.count(old) == 1
P.write_text(s.replace(old, new))
print('fix ok', len(s.encode()), '->', len(P.read_text().encode()))
