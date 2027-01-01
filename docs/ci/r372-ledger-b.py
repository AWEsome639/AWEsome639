#!/usr/bin/env python3
"""Round 372 台账 B：对照表、导航审计、对账页一并推到 Round 371 截面。"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = (ROOT / "docs/publish-checks.md").stat().st_size
INV = (ROOT / "docs/shortlink-inventory.md").stat().st_size
print("A 落地现量：", PC, INV)
assert PC == 117586 and INV == 71631, (PC, INV)

PC_S = "{:,}".format(PC)
INV_S = "{:,}".format(INV)

# ---------- 三、站点与仓库对照 ----------
RM = ROOT / "docs/reading-map.md"
r = RM.read_text()
assert r.endswith("审计、对账页随后跟上。\n"), repr(r[-30:])
assert r.count("2027-01-02 当轮（Round 369）") == 1
r = r.replace("2027-01-02 当轮（Round 369）", "2027-01-02 当轮（Round 371）", 1)

R = r.split("\n")
assert R[12].startswith("| 首页 | `index.html` | 68,200 | `dd5412a` |"), R[12][:60]
assert R[19].startswith("| Map | `map.html` | 150,324 | `dd5412a` |"), R[19][:60]
assert R[20].startswith("| Now | `now.html` | 21,751 | `dd5412a` |"), R[20][:60]
R[12] = R[12].replace("68,200", "68,789").replace("`dd5412a`", "`d2ca104`")
R[19] = R[19].replace("150,324", "151,000").replace("`dd5412a`", "`d2ca104`")
R[20] = R[20].replace("21,751", "21,525").replace("`dd5412a`", "`d2ca104`")
r = "\n".join(R)

assert r.count("（116,469 字节）") == 1 and r.count("（70,980 字节）") == 1
r = r.replace("（116,469 字节）", "（" + PC_S + " 字节）", 1)
r = r.replace("（70,980 字节）", "（" + INV_S + " 字节）", 1)

PAR_RM = ("Round 371 索引与站点各一笔（索引 `388271d`、站点 `d2ca104`）：补记页 176,942 → 178,849、主索引 179,094 → 180,003，"
          "份数句到三百三十二份；站点三页到 151,000 / 21,525 / 68,789，三页 240,275 → 241,314、十六页 479,248。"
          "`map.html` 接上第 366 行（607 字节、连换行 608，两段表后句各续 34 并一起推到 366 与 365）；"
          "`now.html` 两张新卡（391 与 389）换掉第 366、365 两张，四卡 370–367、台账句等长仍在 409；"
          "`index.html` 的 `Latest` 续 R369 与 R370 两段 589 字节、尾句改指 `round-370`。"
          "五份描述型台账这一轮一并推到该截面：核对单到 " + PC_S + "、短链清单到 " + INV_S + "，本页与导航审计、对账页随后跟上。")
RM.write_text(r + PAR_RM + "\n")
print("reading-map", len(r.encode()), "->", len(RM.read_text().encode()))

# ---------- 四、导航审计 ----------
NA = ROOT / "docs/site-nav-audit.md"
a = NA.read_text()
assert a.endswith("十六页 476,438 → 478,209。\n"), repr(a[-30:])

A = a.split("\n")
assert A[10].startswith("| `index.html` | 68,200 | 16 | — |"), A[10][:60]
assert A[17].startswith("| `map.html` | 150,324 | 12 |"), A[17][:40]
assert A[20].startswith("| `now.html` | 21,751 | 11 |"), A[20][:40]
A[10] = A[10].replace("68,200", "68,789", 1)
A[17] = A[17].replace("150,324", "151,000", 1)
A[20] = A[20].replace("21,751", "21,525", 1)
OLD_CHAIN = "第 365 行） |"
assert A[17].count(OLD_CHAIN) == 1, A[17][-60:]
A[17] = A[17].replace(OLD_CHAIN, "第 365 行，R371 补第 366 行） |", 1)
a = "\n".join(A)

assert a.count("R369 复算 478,209。") == 1
a = a.replace("R369 复算 478,209。", "R369 复算 478,209。R371 复算 479,248。", 1)

PAR_NA = ("Round 371 索引与站点两笔（`388271d` / `d2ca104`）：`map.html` 接上第 366 行（607 字节、连换行 608，两段表后句各续 34 并一起推到 366 与 365），"
          "到 151,000；`now.html` 两张新卡（391 与 389）换掉第 366、365 两张，四卡 370–367、台账句等长仍在 409，到 21,525；"
          "`index.html` 的 `Latest` 续 R369 与 R370 两段 589 字节、尾句改指 `round-370`，到 68,789；"
          "三页 240,275 → 241,314，十六页 478,209 → 479,248。")
NA.write_text(a + PAR_NA + "\n")
print("site-nav-audit", len(a.encode()), "->", len(NA.read_text().encode()))

# ---------- 五、对账页 ----------
SU = ROOT / "docs/rounds/sums-audit.md"
u = SU.read_text()
U = u.split("\n")
assert U[62].startswith("| R369 | `dd5412a` | 68,200 | 150,324 | 21,751 | 478,209 | 478,209 | 0 |"), U[62]
assert U[63] == "", repr(U[63])
ROW = "| R371 | `d2ca104` | 68,789 | 151,000 | 21,525 | 479,248 | 479,248 | 0 |"
U.insert(63, ROW)
SU.write_text("\n".join(U))
print("sums-audit", len(u.encode()), "->", len(SU.read_text().encode()))

if os.environ.get("DRY"):
    sys.exit(0)
