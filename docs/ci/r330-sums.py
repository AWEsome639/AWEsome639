import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

ROW = "| R330 | `e41cd78` | 46,375 | 113,378 | 22,058 | 419,745 | 419,745 | 0 |"

p = ROOT / "docs/rounds/sums-audit.md"
s = p.read_text()
assert len(s.encode()) == 3679, len(s.encode())
L = s.split("\n")
i = [k for k, l in enumerate(L) if l.startswith("| R329 |")]
assert len(i) == 1, i
j = i[0]
assert L[j].count("a9d1db1") == 1
assert L[j].count("417,909") == 2
L.insert(j + 1, ROW)
out = "\n".join(L)
assert out.count("| R330 |") == 1
assert out.count("419,745") == 2
assert out.endswith("\n")

print("sums-audit", len(s.encode()), "->", len(out.encode()), "delta", len(out.encode()) - len(s.encode()))
print("row", len(ROW.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

p.write_text(out)
