import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

A = ROOT / "docs/rounds/round-334.md"
a = A.read_text()
bad = "，135,882… 不对，是 137,050 → 138,218"
good = "，137,050 → 138,218"
assert a.count(bad) == 1, a.count(bad)
a2 = a.replace(bad, good)
print("round-334", len(a.encode()), "->", len(a2.encode()))

ROW = "| R334 | `94ffe3d` | 49,012 | 117,367 | 22,160 | 426,473 | 426,473 | 0 |"

P = ROOT / "docs/rounds/sums-audit.md"
s = P.read_text()
assert len(s.encode()) == 3971, len(s.encode())
L = s.split("\n")
i = [k for k, l in enumerate(L) if l.startswith("| R333 |")]
assert len(i) == 1, i
j = i[0]
assert L[j].count("424,857") == 2, L[j]
L.insert(j + 1, ROW)
out = "\n".join(L)
assert out.count("| R334 |") == 1
assert out.count("426,473") == 2
assert out.count("424,857") == 2
assert out.endswith("\n")
print("sums-audit", len(s.encode()), "->", len(out.encode()), "row", len(ROW.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

A.write_text(a2)
P.write_text(out)
