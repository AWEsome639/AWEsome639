#!/usr/bin/env python3
"""Round 390 ledger payload B：阅读地图、导航审计、对账页推到 R389 截面。

A 载荷（publish-checks 132,685 / shortlink-inventory 77,603）先跑，本页引用那两个数。
"""

import os
import sys
from pathlib import Path

DRY = os.environ.get("DRY") == "1"

ROOT = Path(__file__).resolve().parent.parent.parent
RM_PATH = ROOT / "docs/reading-map.md"
NA_PATH = ROOT / "docs/site-nav-audit.md"
SU_PATH = ROOT / "docs/rounds/sums-audit.md"

rm = RM_PATH.read_text(encoding="utf-8")
na = NA_PATH.read_text(encoding="utf-8")
su = SU_PATH.read_text(encoding="utf-8")

rm_old, na_old, su_old = (len(x.encode()) for x in (rm, na, su))
assert rm_old == 119401, rm_old
assert na_old == 73775, na_old
assert su_old == 7037, su_old

# A 载荷跑完后的两个现量，本页只引用不重算
assert "（130,405 字节）" in rm and "（76,953 字节）" in rm

# ---------- 阅读地图 ----------
RM_PAIRS = [
    ("2027-01-02 当轮（Round 387）", "2027-01-02 当轮（Round 389）"),
    ("| 首页 | `index.html` | 73,724 | `c62cc14` |", "| 首页 | `index.html` | 74,343 | `0a728d0` |"),
    ("| Map | `map.html` | 157,794 | `c62cc14` |", "| Map | `map.html` | 159,123 | `0a728d0` |"),
    ("| Now | `now.html` | 21,653 | `c62cc14` |", "| Now | `now.html` | 21,668 | `0a728d0` |"),
    ("| 187,678 字节 | 一轮一行，表体止于第 383 行 |", "| 188,626 字节 | 一轮一行，表体止于第 385 行 |"),
    (
        "| 193,132 字节，表行二百三十四条（含表头两行，数据 153–383，另有一行是第 225 行的归属订正） |",
        "| 194,961 字节，表行二百三十六条（含表头两行，数据 153–385，另有一行是第 225 行的归属订正） |",
    ),
    ("| 表体止于第 382 行 | 按页反查", "| 表体止于第 384 行 | 按页反查"),
    ("`docs/publish-checks.md`（130,405 字节）", "`docs/publish-checks.md`（132,685 字节）"),
    ("`docs/shortlink-inventory.md`（76,953 字节）", "`docs/shortlink-inventory.md`（77,603 字节）"),
]
for o, n in RM_PAIRS:
    assert rm.count(o) == 1, (o, rm.count(o))
    assert rm.count(n) == 0, (n, rm.count(n))

RM_PARA = (
    "Round 389 索引与站点各一笔（索引 `ad5ea8f`、站点 `0a728d0`）：补记页 193,132 → 194,961、主索引 187,678 → 188,626，份数句到三百五十份；"
    "站点三页到 159,123 / 21,668 / 74,343，三页 253,171 → 255,140、十六页 491,105 → 493,068。"
    "`map.html` 接上第 383、384 两行（638 与 621 字节），同轮将表后那句的首句从「表已排到第 382 行」修到「第 384 行」、链尾又续 68 字节；"
    "`now.html` 四卡 388–385、台账句 406 → 409、整页净 +15；`index.html` 的 `Latest` 续 R387 与 R388 两段 619 字节、尾句改指 `round-388`。"
    "这一轮份数句换了五个字、少了三字节——往后写补记页那行的断言要现算，不能再默认两侧等长。"
)

rm_new_text = rm
for o, n in RM_PAIRS:
    rm_new_text = rm_new_text.replace(o, n, 1)
assert rm_new_text.endswith("\n")
rm_new_text = rm_new_text + "\n" + RM_PARA + "\n"

# ---------- 导航审计 ----------
NA_PAIRS = [
    ("| `index.html` | 73,724 | 16 | — |", "| `index.html` | 74,343 | 16 | — |"),
    ("| `map.html` | 157,794 | 12 |", "| `map.html` | 159,123 | 12 |"),
    ("| `now.html` | 21,653 | 11 |", "| `now.html` | 21,668 | 11 |"),
    (
        "，R387 补第 381 行（记 R385）与第 382 行（记 R386）） |",
        "，R387 补第 381 行（记 R385）与第 382 行（记 R386），R389 补第 383 行（记 R387）与第 384 行（记 R388）） |",
    ),
    (
        "R387 复算 491,105（三页净涨 1,964：`map.html` 1,332、`now.html` 13、`index.html` 619）。",
        "R387 复算 491,105（三页净涨 1,964：`map.html` 1,332、`now.html` 13、`index.html` 619）。"
        "R389 复算 493,068（三页净涨 1,969：`map.html` 1,329、`now.html` 15、`index.html` 619）。",
    ),
]
for o, n in NA_PAIRS:
    assert na.count(o) == 1, (o, na.count(o))
    assert na.count(n) == 0, (n, na.count(n))

NA_PARA = (
    "Round 389 索引与站点两笔（索引 `ad5ea8f`、站点 `0a728d0`）：`map.html` 接上第 383、384 两行（638 与 621 字节）到 159,123，"
    "表后那句的首句也从「表已排到第 382 行」修到「第 384 行」、链尾续 68 字节；`now.html` 两张新卡（402 与 495）换掉列尾那两张（402 与 483），"
    "四卡 388–385、台账句 406 → 409，整页净 +15 到 21,668；`index.html` 的 `Latest` 续 R387 与 R388 两段 619 字节、尾句改指 `round-388`，到 74,343；"
    "三页 253,171 → 255,140，十六页 491,105 → 493,068。上面表里 `map.html` 那格的链尾也续上了第 383、384 两行，字节涨到 159,123。"
)

na_new_text = na
for o, n in NA_PAIRS:
    na_new_text = na_new_text.replace(o, n, 1)
assert na_new_text.endswith("\n")
na_new_text = na_new_text + "\n" + NA_PARA + "\n"

# ---------- 对账页 ----------
SU_ANCHOR = "| R387 | `c62cc14` | 73,724 | 157,794 | 21,653 | 491,105 | 491,105 | 0 |"
assert su.count(SU_ANCHOR) == 1, su.count(SU_ANCHOR)
SU_ROW = "| R389 | `0a728d0` | 74,343 | 159,123 | 21,668 | 493,068 | 493,068 | 0 |"
assert su.count(SU_ROW) == 0
su_new_text = su.replace(SU_ANCHOR, SU_ANCHOR + "\n" + SU_ROW, 1)

rm_new, na_new, su_new = (len(x.encode()) for x in (rm_new_text, na_new_text, su_new_text))
print(f"reading-map.md {rm_old} -> {rm_new} ({rm_new - rm_old:+d})")
print(f"site-nav-audit.md {na_old} -> {na_new} ({na_new - na_old:+d})")
print(f"sums-audit.md {su_old} -> {su_new} ({su_new - su_old:+d})")

if DRY:
    print("DRY: 不写盘")
    sys.exit(0)

RM_PATH.write_text(rm_new_text, encoding="utf-8")
NA_PATH.write_text(na_new_text, encoding="utf-8")
SU_PATH.write_text(su_new_text, encoding="utf-8")
print("written")
