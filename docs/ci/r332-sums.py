import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

ROW = "| R332 | `7a3814c` | 47,660 | 115,401 | 22,148 | 423,143 | 423,143 | 0 |"

p = ROOT / "docs/rounds/sums-audit.md"
s = p.read_text()
assert len(s.encode()) == 3825, len(s.encode())
L = s.split("\n")
i = [k for k, l in enumerate(L) if l.startswith("| R331 |")]
assert len(i) == 1, i
j = i[0]
assert L[j].count("9397ae5") == 1
assert L[j].count("421,498") == 2
L.insert(j + 1, ROW)
out = "\n".join(L)
assert out.count("| R332 |") == 1
assert out.count("423,143") == 2
assert out.count("421,498") == 2
assert out.endswith("\n")

print("sums-audit", len(s.encode()), "->", len(out.encode()), "delta", len(out.encode()) - len(s.encode()))
print("row", len(ROW.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

p.write_text(out)
