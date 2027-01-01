#!/usr/bin/env python3
"""Round 372 台账 A：核对单追加 Round 371 节，短链总账推到 478,209 -> 479,248。"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

# ---------- 一、发布前核对单 ----------
CHECK = ROOT / "docs/publish-checks.md"
s = CHECK.read_text()
assert s.endswith("478,209。\n\n"), repr(s[-40:])
assert "### Round 371" not in s

SEC = """### Round 371

索引两页 `388271d`（载荷 `777f575` 4,311、runner `c7ac213` 628）：补记页 176,942 → 178,849（第 366 行 977 字节、第 367 行 928 字节，表行二百一十三 → 二百一十五条），主索引 179,094 → 180,003（表体第 366 行 500 字节、第 367 行 407 字节，份数句到「Round 36 到 Round 366，共三百三十二份」）。

站点三页 `d2ca104`（载荷 `e1f2f61` 6,208、runner `9552a4d` 602）：`map.html` 150,324 → 151,000（第 366 行 607 字节、连换行 608，两段表后句各续 34 字节并一起推到 366 与 365），`now.html` 21,751 → 21,525（新卡 391 与 389 两张换掉第 366、365 两张，四卡 370–367，台账句等长仍在 409），`index.html` 68,200 → 68,789（`Latest` 段 50,577 → 51,166，续 R369 与 R370 两段 589 字节）。

结构数照旧现量：`map.html` 行首 `<tr><td>` 253 → 254，`<table` 与 `</table>` 仍各四处；`now.html` 卡片仍是四张，序为 370–367；十六页的页面数与短链处数这一轮一个没动。

十六页合计按现量相加：478,209 → 479,248。

"""
CHECK.write_text(s + SEC)
print("publish-checks", len(s.encode()), "->", len(CHECK.read_text().encode()))

# ---------- 二、图床短链总账 ----------
INV = ROOT / "docs/shortlink-inventory.md"
t = INV.read_text()
assert t.endswith("名票据，到期需替换。\n\n"), repr(t[-30:])

t = t.replace("时点：Round 369（2027-01-02）", "时点：Round 371（2027-01-02）", 1)
t = t.replace("页面合计 478,209 字节", "页面合计 479,248 字节", 1)

L = t.split("\n")
assert L[10].startswith("| `map.html` | 150,324 | 24 | 22 |"), L[10]
L[10] = "| `map.html` | 151,000 | 24 | 22 |"
assert L[13].startswith("| `now.html` | 21,751 | 26 | 24 |"), L[13]
L[13] = "| `now.html` | 21,525 | 26 | 24 |"
assert L[15].startswith("| `index.html` | 68,200 | 19 | 18 |"), L[15]
L[15] = "| `index.html` | 68,789 | 19 | 18 |"
t = "\n".join(L)

assert t.count("时点：Round 371") == 1
assert t.count("页面合计 479,248") == 1

PAR = ("Round 371 索引与站点两笔先后落地后合到 479,248（索引 `388271d`、站点 `d2ca104`）："
       "`map.html` 接上第 366 行（607 字节、连换行 608，两段表后句各续 34）到 151,000；"
       "`now.html` 新卡 391 与 389 两张换掉第 366、365 两张，四卡 370–367，台账句等长仍在 409，到 21,525；"
       "`index.html` 的 `Latest` 续 R369 与 R370 两段 589 字节、尾句改指 `round-370`，到 68,789。"
       "三页 240,275 → 241,314。图床短链这一轮无增减，仍二百六十七处、逐页相加二百三十二、去重一百七十一个；"
       "页面所引图床短链皆为三十天签名票据，到期需替换。")
INV.write_text(t + PAR + "\n\n")
print("shortlink", len(t.encode()), "->", len(INV.read_text().encode()))

if os.environ.get("DRY"):
    sys.exit(0)
