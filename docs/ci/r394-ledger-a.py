#!/usr/bin/env python3
"""Round 394 · 台账 A：publish-checks.md 新起 ### Round 393 章，shortlink-inventory.md 推到 R393 截面。

干跑：DRY=1 python3 docs/ci/r394-ledger-a.py
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = ROOT / "docs/publish-checks.md"
INV = ROOT / "docs/shortlink-inventory.md"
DRY = os.environ.get("DRY") == "1"

pc = PC.read_text()
inv = INV.read_text()

pc_old = len(pc.encode())
inv_old = len(inv.encode())
assert pc_old == 134867, pc_old
assert inv_old == 78258, inv_old
assert pc.count("### Round 391") == 1
assert pc.count("### Round 393") == 0
assert pc.endswith("\n\n")

CHAPTER = """### Round 393

索引两页 `0b85195`（载荷 `d159a10`：`docs/ci/r393-index.py` 与 runner 同笔提交，`paths` 指 runner 自身路径，一笔即触发）：补记页 196,896 → 198,792（第 388 行 993 字节、第 389 行 901 字节，各连换行 994 与 902，表体数据行二百三十五 → 二百三十七条），主索引 189,590 → 190,554（表体第 388 行 531 字节、第 389 行 431 字节，份数句「Round 36 到 Round 386，共三百五十二份」→「Round 36 到 Round 388，共三百五十四份」，那一句 40,692 字节一字未动——三百五十二到三百五十四同数位、等长）。缺章的那一轮：Round 392 只动五份台账、站点正文一个字节未动，按惯例不立章，故本章从 R391 跨到 R393。

站点三页 `8bec050`（载荷 `55b5704`：`ci/r393-site.py` 与 runner）：`map.html` 160,452 → 161,784（第 387 行 641 字节、第 388 行 621 字节，各连换行 642 与 622；另修了一处错位——原先 `</table>` 落在第 385 行之前，第 385、386 两行其实挂在表外，这一轮将标签移到四行之后；表后那句的首句从「表已排到第 386 行」改到「第 388 行」，链尾续「第 387 行是 Round 391 补的，第 388 行是 Round 392 补的，」共 68 字节，那一句 4,310 → 4,378），`now.html` 21,668 → 21,668（新卡 402 与 495 换掉列尾那两张 402 与 495，四卡 392–389，换下与换上的卡片字节对等、台账句五处换字又全等长，整页又一次净零），`index.html` 74,962 → 75,581（`Latest` 段 57,339 → 57,958，续 R391 与 R392 两段 619 字节，尾句改指 `round-392`、那行等长仍在 133）。

结构数照旧现量：`map.html` 行首 `<tr><td>` 274 → 276，`<table` 与 `</table>` 各四处，「表已排到第」仍只一处；`now.html` 卡片仍是四张，序为 392–389；十六页的页面数与短链处数这一轮一个没动。

十六页合计按现量相加：495,016 → 496,967（三页 257,082 → 259,033，增 1,951 全出在这两页：`map.html` 1,332、`index.html` 619，`now.html` 净零；其余十三页一个字节没动）。

"""

pc_new = pc + CHAPTER

INV_PAIRS = [
    ("时点：Round 391（2027-01-02）。", "时点：Round 393（2027-01-02）。"),
    ("页面合计 495,016 字节", "页面合计 496,967 字节"),
    ("| `map.html` | 160,452 | 24 | 22 |", "| `map.html` | 161,784 | 24 | 22 |"),
    ("| `index.html` | 74,962 | 19 | 18 |", "| `index.html` | 75,581 | 19 | 18 |"),
]
for old, new in INV_PAIRS:
    assert inv.count(old) == 1, (old, inv.count(old))
    inv = inv.replace(old, new)

# now.html 这一轮字节不动，那一行原样在位
assert inv.count("| `now.html` | 21,668 | 26 | 24 |") == 1

INV_TAIL = """Round 393 索引与站点两笔先后落地后合到 496,967（索引 `0b85195`、站点 `8bec050`）：`map.html` 接上第 387、388 两行（641 与 621 字节）到 161,784，同轮将表后那句的首句从「表已排到第 386 行」修到「第 388 行」、链尾又续 68 字节，另将原先错位到第 385 行之前的 `</table>` 挪到四行之后；`now.html` 新卡 402 与 495 两张换掉列尾那两张 402 与 495，四卡 392–389、台账句换字全等长，整页第二次净零仍在 21,668；`index.html` 的 `Latest` 续 R391 与 R392 两段 619 字节、尾句改指 `round-392`，到 75,581。
"""

inv_new = inv.rstrip("\n") + "\n\n" + INV_TAIL + "\n"

pc2 = len(pc_new.encode())
inv2 = len(inv_new.encode())
print("publish-checks.md", pc_old, "->", pc2, pc2 - pc_old)
print("shortlink-inventory.md", inv_old, "->", inv2, inv2 - inv_old)
assert pc2 == 137026, pc2
assert inv2 == 78885, inv2

if DRY:
    print("dry run, nothing written")
    sys.exit(0)

PC.write_text(pc_new)
INV.write_text(inv_new)
print("written")
