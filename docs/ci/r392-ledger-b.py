#!/usr/bin/env python3
"""Round 392 ledger payload B：阅读地图、导航审计、对账页推到 R391 截面。

A 载荷（publish-checks 134,867 / shortlink-inventory 78,258）先跑，本页引用那两个数。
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
assert rm_old == 120150, rm_old
assert na_old == 74608, na_old
assert su_old == 7110, su_old

# A 载荷跑完后的两个现量，本页只引用不重算
assert "（132,685 字节）" in rm and "（77,603 字节）" in rm

# ---------- 阅读地图 ----------
RM_PAIRS = [
    ("2027-01-02 当轮（Round 389）", "2027-01-02 当轮（Round 391）"),
    ("| 首页 | `index.html` | 74,343 | `0a728d0` |", "| 首页 | `index.html` | 74,962 | `9120db7` |"),
    ("| Map | `map.html` | 159,123 | `0a728d0` |", "| Map | `map.html` | 160,452 | `9120db7` |"),
    ("| Now | `now.html` | 21,668 | `0a728d0` |", "| Now | `now.html` | 21,668 | `9120db7` |"),
    ("| 188,626 字节 | 一轮一行，表体止于第 385 行 |", "| 189,590 字节 | 一轮一行，表体止于第 387 行 |"),
    (
        "| 194,961 字节，表行二百三十六条（含表头两行，数据 153–385，另有一行是第 225 行的归属订正） |",
        "| 196,896 字节，表行二百三十八条（含表头两行，数据 153–387，另有一行是第 225 行的归属订正） |",
    ),
    ("| 表体止于第 384 行 | 按页反查", "| 表体止于第 386 行 | 按页反查"),
    ("`docs/publish-checks.md`（132,685 字节）", "`docs/publish-checks.md`（134,867 字节）"),
    ("`docs/shortlink-inventory.md`（77,603 字节）", "`docs/shortlink-inventory.md`（78,258 字节）"),
]
for o, n in RM_PAIRS:
    assert rm.count(o) == 1, (o, rm.count(o))

RM_PARA = (
    "Round 391 索引与站点各一笔（索引 `7b6b4b9`、站点 `9120db7`）：补记页 194,961 → 196,896、主索引 188,626 → 189,590，份数句到三百五十二份；"
    "站点三页到 160,452 / 21,668 / 74,962，三页 255,134 → 257,082、十六页 493,068 → 495,016。"
    "`map.html` 接上第 385、386 两行（638 与 621 字节），同轮将表后那句的首句从「表已排到第 384 行」修到「第 386 行」、链尾又续 68 字节；"
    "`now.html` 四卡 390–387，换下与换上的卡片字节对等、台账句又全等长，整页净零仍在 21,668；`index.html` 的 `Latest` 续 R389 与 R390 两段 619 字节、尾句改指 `round-390`。"
    "这一轮份数句多了三字节、`now.html` 则是零增——两条都说明增量得现算，不能照上一轮的经验套。"
)

rm_new_text = rm
for o, n in RM_PAIRS:
    rm_new_text = rm_new_text.replace(o, n, 1)
assert rm_new_text.endswith("\n")
rm_new_text = rm_new_text + "\n" + RM_PARA + "\n"

# ---------- 导航审计 ----------
NA_PAIRS = [
    ("| `index.html` | 74,343 | 16 | — |", "| `index.html` | 74,962 | 16 | — |"),
    ("| `map.html` | 159,123 | 12 |", "| `map.html` | 160,452 | 12 |"),
    (
        "，R389 补第 383 行（记 R387）与第 384 行（记 R388）） |",
        "，R389 补第 383 行（记 R387）与第 384 行（记 R388），R391 补第 385 行（记 R389）与第 386 行（记 R390）） |",
    ),
    (
        "R389 复算 493,068（三页净涨 1,969：`map.html` 1,329、`now.html` 15、`index.html` 619）。",
        "R389 复算 493,068（三页净涨 1,969：`map.html` 1,329、`now.html` 15、`index.html` 619）。"
        "R391 复算 495,016（三页净涨 1,948：`map.html` 1,329、`now.html` 0、`index.html` 619）。",
    ),
]
for o, n in NA_PAIRS:
    assert na.count(o) == 1, (o, na.count(o))
    assert na.count(n) == 0, (n, na.count(n))
assert na.count("| `now.html` | 21,668 | 11 |") == 1

NA_PARA = (
    "Round 391 索引与站点两笔（索引 `7b6b4b9`、站点 `9120db7`）：`map.html` 接上第 385、386 两行（638 与 621 字节）到 160,452，"
    "表后那句的首句也从「表已排到第 384 行」修到「第 386 行」、链尾续 68 字节；`now.html` 换成 390–387 四卡，两张新卡（402 与 495）换掉列尾那两张（402 与 495），"
    "字节恰好对等、台账句又全等长，整页仍是 21,668；`index.html` 的 `Latest` 续 R389 与 R390 两段 619 字节、尾句改指 `round-390`，到 74,962；"
    "三页 255,134 → 257,082，十六页 493,068 → 495,016。`now.html` 那行字节不动，只换了它记的短号；`map.html` 那格的链尾也续上了第 385、386 两行。"
)

na_new_text = na
for o, n in NA_PAIRS:
    na_new_text = na_new_text.replace(o, n, 1)
assert na_new_text.endswith("\n")
na_new_text = na_new_text + "\n" + NA_PARA + "\n"

# ---------- 对账页 ----------
SU_ANCHOR = "| R389 | `0a728d0` | 74,343 | 159,123 | 21,668 | 493,068 | 493,068 | 0 |"
assert su.count(SU_ANCHOR) == 1, su.count(SU_ANCHOR)
SU_ROW = "| R391 | `9120db7` | 74,962 | 160,452 | 21,668 | 495,016 | 495,016 | 0 |"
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
