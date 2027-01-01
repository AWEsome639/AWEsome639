import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

ROW = "| R335 | `8d90b1f` | 49,723 | 118,344 | 22,121 | 428,122 | 428,122 | 0 |"

P = ROOT / "docs/rounds/sums-audit.md"
s = P.read_text()
assert len(s.encode()) == 4044, len(s.encode())
L = s.split("\n")
i = [k for k, l in enumerate(L) if l.startswith("| R334 |")]
assert len(i) == 1, i
j = i[0]
assert L[j].count("426,473") == 2, L[j]
L.insert(j + 1, ROW)
out = "\n".join(L)
assert out.count("| R335 |") == 1
assert out.count("428,122") == 2, out.count("428,122")
assert out.count("426,473") == 2
assert out.endswith("\n")
print("sums-audit", len(s.encode()), "->", len(out.encode()), "row", len(ROW.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

P.write_text(out)
