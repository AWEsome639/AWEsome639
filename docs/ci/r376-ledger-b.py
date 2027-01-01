#!/usr/bin/env python3
"""Round 376 台账 B：对照表、导航审计、对账页一并推到 Round 375 截面。"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = (ROOT / "docs/publish-checks.md").stat().st_size
INV = (ROOT / "docs/shortlink-inventory.md").stat().st_size
print("A 落地现量：", PC, INV)
assert PC == 120108 and INV == 72967, (PC, INV)

PC_S = "{:,}".format(PC)
INV_S = "{:,}".format(INV)

# ---------- 三、站点与仓库对照 ----------
RM = ROOT / "docs/reading-map.md"
r = RM.read_text()
assert r.endswith("审计、对账页随后跟上。\n"), repr(r[-30:])
assert r.count("2027-01-02 当轮（Round 373）") == 1
r = r.replace("2027-01-02 当轮（Round 373）", "2027-01-02 当轮（Round 375）", 1)

R = r.split("\n")
assert R[12].startswith("| 首页 | `index.html` | 69,387 | `4871260` |"), R[12][:60]
assert R[19].startswith("| Map | `map.html` | 152,329 | `4871260` |"), R[19][:60]
assert R[20].startswith("| Now | `now.html` | 21,473 | `4871260` |"), R[20][:60]
R[12] = R[12].replace("69,387", "69,997").replace("`4871260`", "`90b7df6`")
R[19] = R[19].replace("152,329", "153,664").replace("`4871260`", "`90b7df6`")
R[20] = R[20].replace("21,473", "21,530").replace("`4871260`", "`90b7df6`")
r = "\n".join(R)

assert r.count("（118,841 字节）") == 1 and r.count("（72,279 字节）") == 1
r = r.replace("（118,841 字节）", "（" + PC_S + " 字节）", 1)
r = r.replace("（72,279 字节）", "（" + INV_S + " 字节）", 1)

PAR_RM = ("Round 375 索引与站点各一笔（索引 `c5d30b0`、站点 `90b7df6`）：补记页 180,527 → 182,226、主索引 180,930 → 181,869，"
          "份数句到三百三十六份；站点三页到 153,664 / 21,530 / 69,997，三页 243,189 → 245,191、十六页 483,125。"
          "`map.html` 接上第 369、370 两行（576 与 621 字节，两段表后句各续 68 并分别推到 370 与 369）；"
          "`now.html` 两张新卡（405 与 429）换掉第 370、369 两张 391 与 389，四卡 374–371、台账句 406 → 409；"
          "`index.html` 的 `Latest` 续 R373 与 R374 两段 610 字节、尾句改指 `round-374`。"
          "五份描述型台账这一轮一并推到该截面：核对单到 " + PC_S + "、短链清单到 " + INV_S + "，本页与导航审计、对账页随后跟上。")
RM.write_text(r + PAR_RM + "\n")
print("reading-map", len(r.encode()), "->", len(RM.read_text().encode()))

# ---------- 四、导航审计 ----------
NA = ROOT / "docs/site-nav-audit.md"
a = NA.read_text()
assert a.endswith("十六页 479,248 → 481,123。\n"), repr(a[-30:])

A = a.split("\n")
assert A[10] == "| `index.html` | 69,387 | 16 | — |", A[10]
assert A[17].startswith("| `map.html` | 152,329 | 12 |"), A[17][:40]
assert A[20].startswith("| `now.html` | 21,473 | 11 |"), A[20][:40]
A[10] = A[10].replace("69,387", "69,997", 1)
A[17] = A[17].replace("152,329", "153,664", 1)
A[20] = A[20].replace("21,473", "21,530", 1)
OLD_CHAIN = "R373 补第 367 行与第 368 行） |"
assert A[17].count(OLD_CHAIN) == 1, A[17][-60:]
A[17] = A[17].replace(OLD_CHAIN, "R373 补第 367 行与第 368 行，R375 补第 369 行与第 370 行） |", 1)
a = "\n".join(A)

assert a.count("R373 复算 481,123。") == 1
a = a.replace("R373 复算 481,123。", "R373 复算 481,123。R375 复算 483,125。", 1)

PAR_NA = ("Round 375 索引与站点两笔（`c5d30b0` / `90b7df6`）：`map.html` 接上第 369、370 两行（576 与 621 字节，两段表后句各续 68 并分别推到 370 与 369），"
          "到 153,664；`now.html` 两张新卡（405 与 429）换掉第 370、369 两张 391 与 389，四卡 374–371、台账句 406 → 409，到 21,530；"
          "`index.html` 的 `Latest` 续 R373 与 R374 两段 610 字节、尾句改指 `round-374`，到 69,997；"
          "三页 243,189 → 245,191，十六页 481,123 → 483,125。")
NA.write_text(a + PAR_NA + "\n")
print("site-nav-audit", len(a.encode()), "->", len(NA.read_text().encode()))

# ---------- 五、对账页 ----------
SU = ROOT / "docs/rounds/sums-audit.md"
u = SU.read_text()
U = u.split("\n")
assert U[64] == "| R373 | `4871260` | 69,387 | 152,329 | 21,473 | 481,123 | 481,123 | 0 |", U[64]
assert U[65] == "", repr(U[65])
ROW = "| R375 | `90b7df6` | 69,997 | 153,664 | 21,530 | 483,125 | 483,125 | 0 |"
U.insert(65, ROW)
SU.write_text("\n".join(U))
print("sums-audit", len(u.encode()), "->", len(SU.read_text().encode()))

if os.environ.get("DRY"):
    sys.exit(0)
