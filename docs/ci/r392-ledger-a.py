#!/usr/bin/env python3
"""Round 392 ledger payload A：将 R391 那轮（索引+站点）记进两份描述型台账。

- docs/publish-checks.md：追加 `### Round 391` 章（R390 只动台账、站点正文未动，按惯例不立章）
- docs/shortlink-inventory.md：时点句换到 Round 391、页面合计换到 495,016，§一 三行换值，尾段续一段

写法照 r390-ledger-a.py：先断言现量，再改动，带 DRY=1 闸。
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
assert pc_old == 132685, pc_old
assert inv_old == 77603, inv_old

# ---- 核对单：现量基线 ----
assert pc.endswith("台账句又多三字，净 +15）。\n\n"), repr(pc[-80:])
assert pc.count("### Round 389") == 1
assert pc.count("### Round 391") == 0
assert pc.count("493,068") == 1
assert pc.count("495,016") == 0

CH = """### Round 391

索引两页 `7b6b4b9`（载荷 `53ffed7`：`docs/ci/r391-index.py` 与 runner 同笔提交，`paths` 指 runner 自身路径，一笔即触发）：补记页 194,961 → 196,896（第 386 行 1,032 字节、第 387 行 901 字节，各连换行 1,033 与 902，表体数据行二百三十五 → 二百三十七条），主索引 188,626 → 189,590（表体第 386 行 528 字节、第 387 行 431 字节，份数句「Round 36 到 Round 384，共三百五十份」→「Round 36 到 Round 386，共三百五十二份」，那一句 40,689 → 40,692 字节——三百五十到三百五十二多一个汉字，+3 字节，与上一轮那 −3 正好反向；份数句两侧是否等长仍要现算）。缺章的那一轮：Round 390 只动五份台账、站点正文一个字节未动，按惯例不立章，故本章从 R389 跨到 R391。

站点三页 `9120db7`（载荷 `5f137d8`：`ci/r391-site.py` 与 runner）：`map.html` 159,123 → 160,452（第 385 行 638 字节、第 386 行 621 字节，各连换行 639 与 622；另将表后那句的首句从「表已排到第 384 行」改到「第 386 行」，链尾续「第 385 行是 Round 389 补的，第 386 行是 Round 390 补的，」共 68 字节，那一句 4,242 → 4,310），`now.html` 21,668 → 21,668（新卡 402 与 495 两张换掉列尾那两张 402 与 495，四卡 390–387，换下与换上的卡片字节恰好对等、台账句换字又全等长，整页净零——「换卡必有净增」这条在本页这回不成立），`index.html` 74,343 → 74,962（`Latest` 段 56,720 → 57,339，续 R389 与 R390 两段 619 字节，尾句改指 `round-390`、那行等长仍在 133）。

结构数照旧现量：`map.html` 行首 `<tr><td>` 272 → 274（子串 396 → 398），`<table` 与 `</table>` 仍各四处，「表已排到第」仍只一处；`now.html` 卡片仍是四张，序为 390–387；十六页的页面数与短链处数这一轮一个没动。

十六页合计按现量相加：493,068 → 495,016（三页 255,134 → 257,082，增 1,948 全出在这两页：`map.html` 1,329、`index.html` 619，`now.html` 净零；其余十三页一个字节没动）。

"""
pc_new_text = pc + CH
pc_new = len(pc_new_text.encode())

# ---- 短链总账 ----
OLD_POINT = "时点：Round 389（2027-01-02）。"
NEW_POINT = "时点：Round 391（2027-01-02）。"
assert inv.count(OLD_POINT) == 1
OLD_TOTAL = "页面合计 493,068 字节"
NEW_TOTAL = "页面合计 495,016 字节"
assert inv.count(OLD_TOTAL) == 1
assert inv.count("493,068") == 2

ROWS = [
    ("| `map.html` | 159,123 | 24 | 22 |", "| `map.html` | 160,452 | 24 | 22 |"),
    ("| `now.html` | 21,668 | 26 | 24 |", "| `now.html` | 21,668 | 26 | 24 |"),
    ("| `index.html` | 74,343 | 19 | 18 |", "| `index.html` | 74,962 | 19 | 18 |"),
]
for o, n in ROWS:
    assert inv.count(o) == 1, o

PARA = """Round 391 索引与站点两笔先后落地后合到 495,016（索引 `7b6b4b9`、站点 `9120db7`）：`map.html` 接上第 385、386 两行（638 与 621 字节）到 160,452，同轮将表后那句的首句从「表已排到第 384 行」修到「第 386 行」、链尾又续 68 字节；`now.html` 新卡 402 与 495 两张换掉列尾那两张 402 与 495，四卡 390–387、台账句换字全等长，整页净零仍在 21,668；`index.html` 的 `Latest` 续 R389 与 R390 两段 619 字节、尾句改指 `round-390`，到 74,962。三页 255,134 → 257,082。短链处数这一轮没有动，仍是 267 处、逐页相加 232、去重 171。"""

inv_new_text = inv
for o, n in ROWS:
    if o != n:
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
