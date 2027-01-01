#!/usr/bin/env python3
"""Round 374 台账 B：对照表、导航审计、对账页一并推到 Round 373 截面。"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = (ROOT / "docs/publish-checks.md").stat().st_size
INV = (ROOT / "docs/shortlink-inventory.md").stat().st_size
print("A 落地现量：", PC, INV)
assert PC == 118841 and INV == 72279, (PC, INV)

PC_S = "{:,}".format(PC)
INV_S = "{:,}".format(INV)

# ---------- 三、站点与仓库对照 ----------
RM = ROOT / "docs/reading-map.md"
r = RM.read_text()
assert r.endswith("审计、对账页随后跟上。\n"), repr(r[-30:])
assert r.count("2027-01-02 当轮（Round 371）") == 1
r = r.replace("2027-01-02 当轮（Round 371）", "2027-01-02 当轮（Round 373）", 1)

R = r.split("\n")
assert R[12].startswith("| 首页 | `index.html` | 68,789 | `d2ca104` |"), R[12][:60]
assert R[19].startswith("| Map | `map.html` | 151,000 | `d2ca104` |"), R[19][:60]
assert R[20].startswith("| Now | `now.html` | 21,525 | `d2ca104` |"), R[20][:60]
R[12] = R[12].replace("68,789", "69,387").replace("`d2ca104`", "`4871260`")
R[19] = R[19].replace("151,000", "152,329").replace("`d2ca104`", "`4871260`")
R[20] = R[20].replace("21,525", "21,473").replace("`d2ca104`", "`4871260`")
r = "\n".join(R)

assert r.count("（117,586 字节）") == 1 and r.count("（71,631 字节）") == 1
r = r.replace("（117,586 字节）", "（" + PC_S + " 字节）", 1)
r = r.replace("（71,631 字节）", "（" + INV_S + " 字节）", 1)

PAR_RM = ("Round 373 索引与站点各一笔（索引 `3139bdd`、站点 `4871260`）：补记页 178,849 → 180,527、主索引 180,003 → 180,930，"
          "份数句到三百三十四份；站点三页到 152,329 / 21,473 / 69,387，三页 241,314 → 243,189、十六页 481,123。"
          "`map.html` 接上第 367、368 两行（576 与 615 字节，两段表后句各续 68 并一起推到 368 与 367）；"
          "`now.html` 两张新卡（399 与 423）换掉第 368、367 两张，四卡 372–369、台账句 409 → 406；"
          "`index.html` 的 `Latest` 续 R371 与 R372 两段 598 字节、尾句改指 `round-372`。"
          "五份描述型台账这一轮一并推到该截面：核对单到 " + PC_S + "、短链清单到 " + INV_S + "，本页与导航审计、对账页随后跟上。")
RM.write_text(r + PAR_RM + "\n")
print("reading-map", len(r.encode()), "->", len(RM.read_text().encode()))

# ---------- 四、导航审计 ----------
NA = ROOT / "docs/site-nav-audit.md"
a = NA.read_text()
assert a.endswith("十六页 478,209 → 479,248。\n"), repr(a[-30:])

A = a.split("\n")
assert A[10] == "| `index.html` | 68,789 | 16 | — |", A[10]
assert A[17].startswith("| `map.html` | 151,000 | 12 |"), A[17][:40]
assert A[20].startswith("| `now.html` | 21,525 | 11 |"), A[20][:40]
A[10] = A[10].replace("68,789", "69,387", 1)
A[17] = A[17].replace("151,000", "152,329", 1)
A[20] = A[20].replace("21,525", "21,473", 1)
OLD_CHAIN = "R371 补第 366 行） |"
assert A[17].count(OLD_CHAIN) == 1, A[17][-60:]
A[17] = A[17].replace(OLD_CHAIN, "R371 补第 366 行，R373 补第 367 行与第 368 行） |", 1)
a = "\n".join(A)

assert a.count("R369 复算 478,209。R371 复算 479,248。") == 1
a = a.replace("R369 复算 478,209。R371 复算 479,248。", "R369 复算 478,209。R371 复算 479,248。R373 复算 481,123。", 1)

PAR_NA = ("Round 373 索引与站点两笔（`3139bdd` / `4871260`）：`map.html` 接上第 367、368 两行（576 与 615 字节，两段表后句各续 68 并一起推到 368 与 367），"
          "到 152,329；`now.html` 两张新卡（399 与 423）换掉第 368、367 两张，四卡 372–369、台账句 409 → 406，到 21,473；"
          "`index.html` 的 `Latest` 续 R371 与 R372 两段 598 字节、尾句改指 `round-372`，到 69,387；"
          "三页 241,314 → 243,189，十六页 479,248 → 481,123。")
NA.write_text(a + PAR_NA + "\n")
print("site-nav-audit", len(a.encode()), "->", len(NA.read_text().encode()))

# ---------- 五、对账页 ----------
SU = ROOT / "docs/rounds/sums-audit.md"
u = SU.read_text()
U = u.split("\n")
assert U[63] == "| R371 | `d2ca104` | 68,789 | 151,000 | 21,525 | 479,248 | 479,248 | 0 |", U[63]
assert U[64] == "", repr(U[64])
ROW = "| R373 | `4871260` | 69,387 | 152,329 | 21,473 | 481,123 | 481,123 | 0 |"
U.insert(64, ROW)
SU.write_text("\n".join(U))
print("sums-audit", len(u.encode()), "->", len(SU.read_text().encode()))

if os.environ.get("DRY"):
    sys.exit(0)
