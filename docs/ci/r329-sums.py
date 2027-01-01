import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

ROW = "| R329 | `a9d1db1` | 45,660 | 112,332 | 21,983 | 417,909 | 417,909 | 0 |"

p = ROOT / "docs/rounds/sums-audit.md"
s = p.read_text()
assert len(s.encode()) == 3606, len(s.encode())
L = s.split("\n")
i = [k for k, l in enumerate(L) if l.startswith("| R328 |")]
assert len(i) == 1, i
j = i[0]
assert L[j].count("eda4410") == 1
assert L[j].count("416,048") == 2
L.insert(j + 1, ROW)
out = "\n".join(L)
assert out.count("| R329 |") == 1
assert out.count("| R328 |") == 1
assert out.endswith("\n")

print("sums-audit", len(s.encode()), "->", len(out.encode()), "delta", len(out.encode()) - len(s.encode()))
print("row", len(ROW.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

p.write_text(out)
