import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

ROW = "| R333 | `cf29b36` | 48,364 | 116,384 | 22,175 | 424,857 | 424,857 | 0 |"

p = ROOT / "docs/rounds/sums-audit.md"
s = p.read_text()
assert len(s.encode()) == 3898, len(s.encode())
L = s.split("\n")
i = [k for k, l in enumerate(L) if l.startswith("| R332 |")]
assert len(i) == 1, i
j = i[0]
assert L[j].count("7a3814c") == 1
assert L[j].count("423,143") == 2
L.insert(j + 1, ROW)
out = "\n".join(L)
assert out.count("| R333 |") == 1
assert out.count("424,857") == 2
assert out.count("423,143") == 2
assert out.endswith("\n")

print("sums-audit", len(s.encode()), "->", len(out.encode()), "row", len(ROW.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

p.write_text(out)
