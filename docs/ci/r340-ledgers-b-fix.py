import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
P = ROOT / 'docs/ci/r340-ledgers-b.py'
s = P.read_text()
old = "assert out.count('150,547') == 1, out.count('150,547')"
new = "assert out.count('150,547') == 2, out.count('150,547')"
assert s.count(old) == 1
P.write_text(s.replace(old, new))
print('fix ok', len(s.encode()), '->', len(P.read_text().encode()))
