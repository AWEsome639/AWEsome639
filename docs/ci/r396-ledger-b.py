#!/usr/bin/env python3
"""Round 396 · 台账 B：reading-map.md、site-nav-audit.md、sums-audit.md 推到 R395 截面。

干跑：DRY=1 python3 docs/ci/r396-ledger-b.py
台账 A 落库后的两个数写死为常量：publish-checks 139,352、shortlink-inventory 79,665。
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / "docs/reading-map.md"
NA = ROOT / "docs/site-nav-audit.md"
SU = ROOT / "docs/rounds/sums-audit.md"
DRY = os.environ.get("DRY") == "1"

PC_NEW = "139,352"
INV_NEW = "79,665"

rm = RM.read_text()
na = NA.read_text()
su = SU.read_text()

assert len(rm.encode()) == 121321, len(rm.encode())
assert len(na.encode()) == 76433, len(na.encode())
assert len(su.encode()) == 7256, len(su.encode())

# ---------- reading-map ----------
RM_PAIRS = [
    ("当轮（Round 393）的 `wc -c` 实测值", "当轮（Round 395）的 `wc -c` 实测值"),
    ("| 首页 | `index.html` | 75,581 | `8bec050` |",
     "| 首页 | `index.html` | 76,194 | `6c37a38` |"),
    ("| Map | `map.html` | 161,784 | `8bec050` |",
     "| Map | `map.html` | 163,047 | `6c37a38` |"),
    ("| Now | `now.html` | 21,668 | `8bec050` |",
     "| Now | `now.html` | 21,665 | `6c37a38` |"),
    ("| 主索引 | 同仓 `docs/rounds/README.md` | 190,554 字节 | 一轮一行，表体止于第 389 行 |",
     "| 主索引 | 同仓 `docs/rounds/README.md` | 191,518 字节 | 一轮一行，表体止于第 391 行 |"),
    ("| 补记 | 同仓 `docs/rounds/index-tail.md` | 198,792 字节，表行二百四十条（含表头两行，数据 153–389，另有一行是第 225 行的归属订正） |",
     "| 补记 | 同仓 `docs/rounds/index-tail.md` | 200,682 字节，表行二百四十二条（含表头两行，数据 153–391，另有一行是第 225 行的归属订正） |"),
    ("| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 388 行 |",
     "| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 390 行 |"),
    ("`docs/publish-checks.md`（137,026 字节）", "`docs/publish-checks.md`（" + PC_NEW + " 字节）"),
    ("`docs/shortlink-inventory.md`（78,885 字节）", "`docs/shortlink-inventory.md`（" + INV_NEW + " 字节）"),
]
for old, new in RM_PAIRS:
    assert rm.count(old) == 1, (old, rm.count(old))
    rm = rm.replace(old, new)

RM_TAIL = """Round 395 索引与站点各一笔（索引 `ed0cde0`、站点 `6c37a38`）：补记页 198,792 → 200,682、主索引 190,554 → 191,518，表体止于第 391 行、表行二百四十二条，份数句到三百五十六份；站点三页到 163,047 / 21,665 / 76,194（`now.html` 首次净减三字节），十六页 498,840；五份台账推到上一轮截面，`publish-checks.md` 与 `shortlink-inventory.md` 也就跟着长到 """ + PC_NEW + """ / """ + INV_NEW + """ 字节。
"""
rm_new = rm.rstrip("\n") + "\n\n" + RM_TAIL + "\n"

# ---------- site-nav-audit ----------
NA_PAIRS = [
    ("| `index.html` | 75,581 | 16 | — |", "| `index.html` | 76,194 | 16 | — |"),
    ("| `map.html` | 161,784 | 12 |", "| `map.html` | 163,047 | 12 |"),
    ("| `now.html` | 21,668 | 11 | — （首页写作 `./`） |", "| `now.html` | 21,665 | 11 | — （首页写作 `./`） |"),
]
for old, new in NA_PAIRS:
    assert na.count(old) == 1, (old, na.count(old))
    na = na.replace(old, new)

CHAIN_OLD = "，R393 补第 387 行（记 R391）与第 388 行（记 R392）） |"
CHAIN_NEW = "，R393 补第 387 行（记 R391）与第 388 行（记 R392），R395 补第 389 行（记 R393）与第 390 行（记 R394）） |"
assert na.count(CHAIN_OLD) == 1
na = na.replace(CHAIN_OLD, CHAIN_NEW)

SUM_OLD = "R393 复算 496,967（三页净涨 1,951：`map.html` 1,332、`now.html` 0、`index.html` 619）。"
SUM_NEW = SUM_OLD + "R395 复算 498,840（三页净涨 1,873：`map.html` 1,263、`now.html` −3、`index.html` 613）。"
assert na.count(SUM_OLD) == 1
na = na.replace(SUM_OLD, SUM_NEW)

NA_TAIL = """Round 395 索引与站点两笔（索引 `ed0cde0`、站点 `6c37a38`）：`map.html` 接上第 389、390 两行（572 与 621 字节）到 163,047，表后那句的首句也从「表已排到第 388 行」修到「第 390 行」、链尾续 68 字节，`</table>` 随两行下移到第 568 行；`now.html` 四张卡换到 394–391，402 与 495 交替、与被挤掉的四张逐位等长，差异只落在台账句 409 → 406（「十九万八千七百九十二」换「二十万零六百八十二」少一个汉字），整页首次净减到 21,665；`index.html` 的 `Latest` 续 R393 与 R394 两段 613 字节、尾句改指 `round-394`，到 76,194；三页 259,033 → 260,906，十六页 496,967 → 498,840。这一轮三行的字节全换了，`now.html` 那行第一次不是净零。
"""
na_new = na.rstrip("\n") + "\n\n" + NA_TAIL + "\n"

# ---------- sums-audit ----------
ROW393 = "| R393 | `8bec050` | 75,581 | 161,784 | 21,668 | 496,967 | 496,967 | 0 |\n"
ROW395 = "| R395 | `6c37a38` | 76,194 | 163,047 | 21,665 | 498,840 | 498,840 | 0 |\n"
assert su.count(ROW393) == 1
assert su.count(ROW395) == 0
su = su.replace(ROW393, ROW393 + ROW395)
su_new = su

rm2, na2, su2 = len(rm_new.encode()), len(na_new.encode()), len(su_new.encode())
print("reading-map.md", 121321, "->", rm2, rm2 - 121321)
print("site-nav-audit.md", 76433, "->", na2, na2 - 76433)
print("sums-audit.md", 7256, "->", su2, su2 - 7256)

if DRY:
    print("dry run, nothing written")
    sys.exit(0)

assert (rm2, na2, su2) == (121786, 77399, 7329), (rm2, na2, su2)

RM.write_text(rm_new)
NA.write_text(na_new)
SU.write_text(su_new)
print("written")
