#!/usr/bin/env python3
"""Round 394 · 台账 B：reading-map.md、site-nav-audit.md、sums-audit.md 推到 R393 截面。

干跑：DRY=1 python3 docs/ci/r394-ledger-b.py
台账 A 落库后的两个数写死为常量：publish-checks 137,026、shortlink-inventory 78,885。
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / "docs/reading-map.md"
NA = ROOT / "docs/site-nav-audit.md"
SU = ROOT / "docs/rounds/sums-audit.md"
DRY = os.environ.get("DRY") == "1"

PC_NEW = "137,026"
INV_NEW = "78,885"

rm = RM.read_text()
na = NA.read_text()
su = SU.read_text()

assert len(rm.encode()) == 120952, len(rm.encode())
assert len(na.encode()) == 75486, len(na.encode())
assert len(su.encode()) == 7183, len(su.encode())

# ---------- reading-map ----------
RM_PAIRS = [
    ("当轮（Round 391）的 `wc -c` 实测值", "当轮（Round 393）的 `wc -c` 实测值"),
    ("| 首页 | `index.html` | 74,962 | `9120db7` |",
     "| 首页 | `index.html` | 75,581 | `8bec050` |"),
    ("| Map | `map.html` | 160,452 | `9120db7` |",
     "| Map | `map.html` | 161,784 | `8bec050` |"),
    ("| Now | `now.html` | 21,668 | `9120db7` |",
     "| Now | `now.html` | 21,668 | `8bec050` |"),
    ("| 主索引 | 同仓 `docs/rounds/README.md` | 189,590 字节 | 一轮一行，表体止于第 387 行 |",
     "| 主索引 | 同仓 `docs/rounds/README.md` | 190,554 字节 | 一轮一行，表体止于第 389 行 |"),
    ("| 补记 | 同仓 `docs/rounds/index-tail.md` | 196,896 字节，表行二百三十八条（含表头两行，数据 153–387，另有一行是第 225 行的归属订正） |",
     "| 补记 | 同仓 `docs/rounds/index-tail.md` | 198,792 字节，表行二百四十条（含表头两行，数据 153–389，另有一行是第 225 行的归属订正） |"),
    ("| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 386 行 |",
     "| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 388 行 |"),
    ("`docs/publish-checks.md`（134,867 字节）", "`docs/publish-checks.md`（" + PC_NEW + " 字节）"),
    ("`docs/shortlink-inventory.md`（78,258 字节）", "`docs/shortlink-inventory.md`（" + INV_NEW + " 字节）"),
]
for old, new in RM_PAIRS:
    assert rm.count(old) == 1, (old, rm.count(old))
    rm = rm.replace(old, new)

RM_TAIL = """Round 393 索引与站点各一笔（索引 `0b85195`、站点 `8bec050`）：补记页 196,896 → 198,792、主索引 189,590 → 190,554，份数句到三百五十四份；站点三页到 161,784 / 21,668 / 75,581，十六页 496,967；五份台账推到上一轮截面，`publish-checks.md` 与 `shortlink-inventory.md` 也就跟着长到 """ + PC_NEW + """ / """ + INV_NEW + """ 字节。
"""
rm_new = rm.rstrip("\n") + "\n\n" + RM_TAIL + "\n"

# ---------- site-nav-audit ----------
NA_PAIRS = [
    ("| `index.html` | 74,962 | 16 | — |", "| `index.html` | 75,581 | 16 | — |"),
    ("| `map.html` | 160,452 | 12 |", "| `map.html` | 161,784 | 12 |"),
]
for old, new in NA_PAIRS:
    assert na.count(old) == 1, (old, na.count(old))
    na = na.replace(old, new)

# now.html 这一轮字节不动，那一行原样在位
assert na.count("| `now.html` | 21,668 | 11 | — （首页写作 `./`） |") == 1

CHAIN_OLD = "，R391 补第 385 行（记 R389）与第 386 行（记 R390）） |"
CHAIN_NEW = "，R391 补第 385 行（记 R389）与第 386 行（记 R390），R393 补第 387 行（记 R391）与第 388 行（记 R392）） |"
assert na.count(CHAIN_OLD) == 1
na = na.replace(CHAIN_OLD, CHAIN_NEW)

SUM_OLD = "R391 复算 495,016（三页净涨 1,948：`map.html` 1,329、`now.html` 0、`index.html` 619）。"
SUM_NEW = SUM_OLD + "R393 复算 496,967（三页净涨 1,951：`map.html` 1,332、`now.html` 0、`index.html` 619）。"
assert na.count(SUM_OLD) == 1
na = na.replace(SUM_OLD, SUM_NEW)

NA_TAIL = """Round 393 索引与站点两笔（索引 `0b85195`、站点 `8bec050`）：`map.html` 接上第 387、388 两行（641 与 621 字节）到 161,784，表后那句的首句也从「表已排到第 386 行」修到「第 388 行」、链尾续 68 字节，另将错位到第 385 行之前的 `</table>` 挪到四行之后；`now.html` 换成 392–389 四卡，两张新卡（402 与 495）换掉列尾那两张（402 与 495），字节恰好对等、台账句又全等长，整页仍是 21,668；`index.html` 的 `Latest` 续 R391 与 R392 两段 619 字节、尾句改指 `round-392`，到 75,581；三页 257,082 → 259,033，十六页 495,016 → 496,967。`now.html` 那行字节不动，只换了它记的短号；`map.html` 那格的链尾也续上了第 387、388 两行。
"""
na_new = na.rstrip("\n") + "\n\n" + NA_TAIL + "\n"

# ---------- sums-audit ----------
ROW391 = "| R391 | `9120db7` | 74,962 | 160,452 | 21,668 | 495,016 | 495,016 | 0 |\n"
ROW393 = "| R393 | `8bec050` | 75,581 | 161,784 | 21,668 | 496,967 | 496,967 | 0 |\n"
assert su.count(ROW391) == 1
su = su.replace(ROW391, ROW391 + ROW393)
su_new = su

rm2, na2, su2 = len(rm_new.encode()), len(na_new.encode()), len(su_new.encode())
print("reading-map.md", 120952, "->", rm2, rm2 - 120952)
print("site-nav-audit.md", 75486, "->", na2, na2 - 75486)
print("sums-audit.md", 7183, "->", su2, su2 - 7183)
assert (rm2, na2, su2) == (121321, 76433, 7256), (rm2, na2, su2)

if DRY:
    print("dry run, nothing written")
    sys.exit(0)

RM.write_text(rm_new)
NA.write_text(na_new)
SU.write_text(su_new)
print("written")
