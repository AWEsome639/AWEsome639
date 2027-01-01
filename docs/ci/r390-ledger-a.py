#!/usr/bin/env python3
"""Round 390 ledger payload A：将 R389 那轮（索引+站点）记进两份描述型台账。

- docs/publish-checks.md：追加 `### Round 389` 章（R388 只动台账、站点正文未动，按惯例不立章）
- docs/shortlink-inventory.md：时点句换到 Round 389、页面合计换到 493,068，§一 三行换值，尾段续一段

写法照 r388-ledger-a.py：先断言现量，再改动，带 DRY=1 闸。
"""

import os
import sys
from pathlib import Path

DRY = os.environ.get("DRY") == "1"

ROOT = Path(__file__).resolve().parent.parent.parent
PC_PATH = ROOT / "docs/publish-checks.md"
INV_PATH = ROOT / "docs/shortlink-inventory.md"

pc = PC_PATH.read_text(encoding="utf-8")
inv = INV_PATH.read_text(encoding="utf-8")

pc_old = len(pc.encode())
inv_old = len(inv.encode())
assert pc_old == 130405, pc_old
assert inv_old == 76953, inv_old

# ---- 核对单：现量基线 ----
assert pc.endswith("这一轮 `now.html` 不是净零——两张新卡不等长，净 +13）。\n\n"), repr(pc[-80:])
assert pc.count("### Round 387") == 1, pc.count("### Round 387")
assert pc.count("### Round 389") == 0
assert pc.count("491,105") == 1

CH = """### Round 389

索引两页 `ad5ea8f`（载荷 `f0f4f24`：`docs/ci/r389-index.py` 4,746 与 runner 同笔提交，`paths` 指 runner 自身路径，一笔即触发）：补记页 193,132 → 194,961（第 384 行 948 字节、第 385 行 879 字节，各连换行 949 与 880，表体数据行二百三十一 → 二百三十三条），主索引 187,678 → 188,626（表体第 384 行 528 字节、第 385 行 421 字节，份数句「Round 36 到 Round 382，共三百四十八份」→「Round 36 到 Round 384，共三百五十份」，那一句 40,692 → 40,689 字节——三百四十八到三百五十少一个汉字，−3 字节；这是本页头一回份数句两侧不等长，往后写断言都得现算字节，不能沿用「等长」的经验）。缺章的那一轮：Round 388 只动五份台账、站点正文一个字节未动，按惯例不立章，故本章从 R387 跨到 R389。

站点三页 `0a728d0`（载荷 `f947a3f`：`ci/r389-site.py` 与 runner）：`map.html` 157,794 → 159,123（第 383 行 638 字节、第 384 行 621 字节，各连换行 639 与 622；另将表后那句的首句从「表已排到第 382 行」改到「第 384 行」，链尾续「第 383 行是 Round 387 补的，第 384 行是 Round 388 补的，」共 68 字节，那一句 4,174 → 4,242），`now.html` 21,653 → 21,668（新卡 402 与 495 两张换掉列尾那两张 402 与 483，四卡 388–385，换下换上新卡净 +12；台账句 406 → 409，三字之差出在轮次号与「三百五十二份」），`index.html` 73,724 → 74,343（`Latest` 段 56,101 → 56,720，续 R387 与 R388 两段 619 字节，尾句改指 `round-388`、那行等长仍在 133）。

结构数照旧现量：`map.html` 行首 `<tr><td>` 270 → 272（子串 394 → 396），`<table` 与 `</table>` 仍各四处，「表已排到第」仍只一处；`now.html` 卡片仍是四张，序为 388–385；十六页的页面数与短链处数这一轮一个没动。

十六页合计按现量相加：491,105 → 493,068（三页 253,171 → 255,140，增 1,969 全出在这三页：`map.html` 1,329、`now.html` 15、`index.html` 619，其余十三页一个字节没动；这一轮 `now.html` 不是净零——两张新卡不等长、台账句又多三字，净 +15）。

"""
pc_new_text = pc + CH
pc_new = len(pc_new_text.encode())

# ---- 短链总账 ----
OLD_POINT = "时点：Round 387（2027-01-02）。"
NEW_POINT = "时点：Round 389（2027-01-02）。"
assert inv.count(OLD_POINT) == 1
OLD_TOTAL = "页面合计 491,105 字节"
NEW_TOTAL = "页面合计 493,068 字节"
assert inv.count(OLD_TOTAL) == 1
assert inv.count("491,105") == 2

ROWS = [
    ("| `map.html` | 157,794 | 24 | 22 |", "| `map.html` | 159,123 | 24 | 22 |"),
    ("| `now.html` | 21,653 | 26 | 24 |", "| `now.html` | 21,668 | 26 | 24 |"),
    ("| `index.html` | 73,724 | 19 | 18 |", "| `index.html` | 74,343 | 19 | 18 |"),
]
for o, n in ROWS:
    assert inv.count(o) == 1, o
    assert inv.count(n) == 0, n

PARA = """Round 389 索引与站点两笔先后落地后合到 493,068（索引 `ad5ea8f`、站点 `0a728d0`）：`map.html` 接上第 383、384 两行（638 与 621 字节）到 159,123，同轮将表后那句的首句从「表已排到第 382 行」修到「第 384 行」、链尾又续 68 字节；`now.html` 新卡 402 与 495 两张换掉列尾那两张 402 与 483，四卡 388–385、台账句 406 → 409 多了三字，到 21,668；`index.html` 的 `Latest` 续 R387 与 R388 两段 619 字节、尾句改指 `round-388`，到 74,343。三页 253,171 → 255,140。短链处数这一轮没有动，仍是 267 处、逐页相加 232、去重 171。"""

inv_new_text = inv
for o, n in ROWS:
    inv_new_text = inv_new_text.replace(o, n, 1)
inv_new_text = inv_new_text.replace(OLD_POINT, NEW_POINT, 1)
inv_new_text = inv_new_text.replace(OLD_TOTAL, NEW_TOTAL, 1)
assert inv_new_text.endswith("\n\n"), repr(inv_new_text[-20:])
inv_new_text = inv_new_text + PARA + "\n\n"
inv_new = len(inv_new_text.encode())

print(f"publish-checks.md {pc_old} -> {pc_new} ({pc_new - pc_old:+d})")
print(f"shortlink-inventory.md {inv_old} -> {inv_new} ({inv_new - inv_old:+d})")

if DRY:
    print("DRY: 不写盘")
    sys.exit(0)

PC_PATH.write_text(pc_new_text, encoding="utf-8")
INV_PATH.write_text(inv_new_text, encoding="utf-8")
print("written")
