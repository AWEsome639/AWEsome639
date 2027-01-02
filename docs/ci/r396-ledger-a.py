#!/usr/bin/env python3
"""Round 396 · 台账 A：publish-checks.md 新起 ### Round 395 章，shortlink-inventory.md 推到 R395 截面。

干跑：DRY=1 python3 docs/ci/r396-ledger-a.py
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
assert pc_old == 137026, pc_old
assert inv_old == 78885, inv_old
assert pc.count("### Round 393") == 1
assert pc.count("### Round 395") == 0
assert pc.endswith("\n\n")
assert inv.endswith("\n\n")

CHAPTER = """### Round 395

索引两页 `ed0cde0`（载荷 `de55947`：`docs/ci/r395-index.py` 与 runner 同笔提交，`paths` 指 runner 自身路径，一笔即触发）：补记页 198,792 → 200,682（第 390 行 987 字节、第 391 行 901 字节，各连换行 988 与 902，表体数据行二百三十七 → 二百三十九条），主索引 190,554 → 191,518（表体第 390 行 531 字节、第 391 行 431 字节，份数句「Round 36 到 Round 388，共三百五十四份」→「Round 36 到 Round 390，共三百五十六份」，那一句 40,692 字节一字未动——三百五十四到三百五十六同数位、等长）。缺章的那一轮：Round 394 只动五份台账、站点正文一个字节未动，按惯例不立章，故本章落在 R395。

站点三页 `6c37a38`（载荷 `f8ed4fd`：`ci/r395-site.py` 与 runner）：`map.html` 161,784 → 163,047（第 389 行 572 字节、第 390 行 621 字节，各连换行 573 与 622；两行插在 `</table>` 之前，标签随之下移到第 568 行，第 385–388 四行不再挂在表外；表后那句的首句从「表已排到第 388 行」改到「第 390 行」，链尾续「第 389 行是 Round 393 补的，第 390 行是 Round 394 补的，」共 68 字节，那一句 4,378 → 4,446），`now.html` 21,668 → 21,665（四卡换到 394–391，402 与 495 交替、与被挤掉的四张逐位等长；差异全在台账句 409 → 406——份数句「三百五十六→三百五十八」、条数句「二百三十七→二百三十九」、行号「389→391」三处同数位等长，只有字节数句「十九万八千七百九十二」换成「二十万零六百八十二」少一个汉字＝三字节，整页首次净减），`index.html` 75,581 → 76,194（`Latest` 段 57,958 → 58,571，续 R393 与 R394 两段 613 字节，尾句改指 `round-394`、那行等长仍在 133）。

结构数照旧现量：`map.html` 行首 `<tr><td>` 400 → 402，`<table` 与 `</table>` 各四处，「表已排到第」仍只一处；`now.html` 卡片仍是四张，序为 394–391；十六页的页面数与短链处数这一轮一个没动。

十六页合计按现量相加：496,967 → 498,840（三页 259,033 → 260,906，增 1,873：`map.html` 1,263、`index.html` 613、`now.html` −3；其余十三页一个字节没动）。

"""

pc_new = pc + CHAPTER

INV_PAIRS = [
    ("时点：Round 393（2027-01-02）。", "时点：Round 395（2027-01-02）。"),
    ("页面合计 496,967 字节", "页面合计 498,840 字节"),
    ("| `map.html` | 161,784 | 24 | 22 |", "| `map.html` | 163,047 | 24 | 22 |"),
    ("| `now.html` | 21,668 | 26 | 24 |", "| `now.html` | 21,665 | 26 | 24 |"),
    ("| `index.html` | 75,581 | 19 | 18 |", "| `index.html` | 76,194 | 19 | 18 |"),
]
for old, new in INV_PAIRS:
    assert inv.count(old) == 1, (old, inv.count(old))
    inv = inv.replace(old, new)

INV_TAIL = """Round 395 索引与站点两笔先后落地后合到 498,840（索引 `ed0cde0`、站点 `6c37a38`）：`map.html` 接上第 389、390 两行（572 与 621 字节）到 163,047，同轮将表后那句的首句从「表已排到第 388 行」修到「第 390 行」、链尾又续 68 字节，`</table>` 也随两行下移到第 568 行；`now.html` 四张卡换到 394–391、402 与 495 交替与被挤掉的四张逐位等长，差异全在台账句 409 → 406（字节数句少一个汉字），整页首次净减到 21,665；`index.html` 的 `Latest` 续 R393 与 R394 两段 613 字节、尾句改指 `round-394`，到 76,194。三页 259,033 → 260,906，十六页 496,967 → 498,840。短链处数这一轮没有动，仍是 267 处、逐页相加 232、去重 171。
"""

inv_new = inv.rstrip("\n") + "\n\n" + INV_TAIL + "\n"

pc2 = len(pc_new.encode())
inv2 = len(inv_new.encode())
print("publish-checks.md", pc_old, "->", pc2, pc2 - pc_old)
print("shortlink-inventory.md", inv_old, "->", inv2, inv2 - inv_old)

if DRY:
    print("dry run, nothing written")
    sys.exit(0)

assert pc2 == 139352, pc2
assert inv2 == 79665, inv2

PC.write_text(pc_new)
INV.write_text(inv_new)
print("written")
