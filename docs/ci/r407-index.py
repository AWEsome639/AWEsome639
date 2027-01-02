#!/usr/bin/env python3
"""Round 407 index payload: append rows 402 (R405) and 403 (R406) to both index pages."""

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / "docs/rounds/index-tail.md"
MAIN = ROOT / "docs/rounds/README.md"
DRY = os.environ.get("DRY") == "1"

a = TAIL.read_text()
b = MAIN.read_text()

a_old = len(a.encode())
b_old = len(b.encode())
assert a_old == 210318, a_old
assert b_old == 196549, b_old

AL = a.split("\n")
BL = b.split("\n")

assert AL[259].startswith("| 400 | 站点 `map.html`"), AL[259][:60]
assert AL[260].startswith("| 401 | 主页 `docs/ci/r404-ledger-a.py`"), AL[260][:60]
assert AL[261] == "", repr(AL[261])
assert AL[0] == "", repr(AL[0])
assert AL[262].startswith("> 订正（Round 284）"), AL[262][:40]

ROW402 = (
    "| 402 | 站点 `map.html`、`now.html`、`index.html`、`ci/r405-site.py`、"
    "`.github/workflows/r405-site.yml`；主页 `docs/ci/r405-index.py`、"
    "`.github/workflows/r405-index.yml`、`docs/rounds/index-tail.md`、`docs/rounds/README.md`、"
    "`docs/rounds/round-405.md` | "
    "这一轮将 R403、R404 欠下的索引与站点两笔补齐、末者建档：索引两页 208,451 / 195,548 → "
    "210,318 / 196,549、份数句到三百六十六份；站点三页 168,281 / 21,754 / 78,739 → "
    "169,599 / 21,743 / 79,359，`map.html` 补第 399、400 行、表后句首数字与链尾一并推到第 400 行，"
    "`now.html` 四卡换 404–401、台账句到 `round-404.md` / 三百六十八份 / 第 401 行，"
    "`index.html` 的 `Latest` 续 R403、R404 两段 | "
    "两支载荷 `0f7dd8d`、`df10734` 各挂一支 runner，索引数据 `309fcc5`、站点数据 `2e7f673`；"
    "建档 3,142（`6ae6511`），`docs/rounds/` 到三百七十份；十六页合计 506,708 → 508,635。 |"
)

ROW403 = (
    "| 403 | 主页 `docs/ci/r406-ledger-a.py`、`docs/ci/r406-ledger-b.py`、"
    "`.github/workflows/r406-ledgers.yml`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、"
    "`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、"
    "`docs/rounds/round-406.md` | "
    "这一轮将五份描述型台账对齐到 R405 截面，站点正文一个字节未动："
    "核对单 147,742 → 149,734（新起 `### Round 405` 章，章头三十四到三十五）、"
    "短链总账 81,702 → 82,335、阅读地图 123,806 → 124,364、导航审计 80,763 → 81,589、"
    "对账页 7,621 → 7,694，另将时点句、页表三行短号 `2e7f673`、五层表与落点行一并推到现量 | "
    "两支载荷与一支 runner 同一笔 `a2929e6`，五文件一笔落库 `c2f4765`（五份合计 441,634 → 445,716）；"
    "建档 3,410（`039ab5af`），`docs/rounds/` 到三百七十一份；十六页合计仍 508,635。 |"
)

a_new = "\n".join(AL[:261] + [ROW402, ROW403] + AL[261:])

assert b.count("Round 36 到 Round 400，共三百六十六份") == 1
b_new = b.replace(
    "Round 36 到 Round 400，共三百六十六份",
    "Round 36 到 Round 402，共三百六十八份",
)

BN = b_new.split("\n")
rows = [i for i in range(len(BN)) if BN[i].startswith("| 401 | 2027-")]
assert len(rows) == 1, rows
last = rows[0]
assert BN[last].startswith("| 401 | 2027-01-02 | [round-404.md](round-404.md)"), BN[last][:60]
assert BN[last + 1] == "", repr(BN[last + 1])

BROW402 = (
    "| 402 | 2027-01-02 | [round-405.md](round-405.md) | "
    "将 R403、R404 欠下的索引与站点两笔补齐：索引两页 208,451 / 195,548 → 210,318 / 196,549、"
    "份数句到三百六十六份；站点三页 168,281 / 21,754 / 78,739 → 169,599 / 21,743 / 79,359，"
    "`map.html` 补第 399、400 行并续链尾、`now.html` 四卡换 404–401、"
    "`index.html` 续 R403 与 R404 两段 | "
    "两支载荷加两支 runner，数据两笔落库（`309fcc5` / `2e7f673`）；建档 3,142（`6ae6511`）；"
    "十六页合计 506,708 → 508,635 |"
)

BROW403 = (
    "| 403 | 2027-01-02 | [round-406.md](round-406.md) | "
    "将五份描述型台账对齐到 R405 截面：核对单 147,742 → 149,734（章头三十四到三十五）、"
    "短链总账 81,702 → 82,335、阅读地图 123,806 → 124,364、导航审计 80,763 → 81,589、"
    "对账页 7,621 → 7,694 | "
    "两支载荷与一支 runner 同一笔（`a2929e6`），五文件一笔落库（`c2f4765`）；"
    "建档 3,410（`039ab5af`）；站点正文未动，十六页合计仍 508,635 |"
)

b_final = "\n".join(BN[:last + 1] + [BROW402, BROW403] + BN[last + 1:])

a_out = len(a_new.encode())
b_out = len(b_final.encode())

assert a_new.count("| 402 |") == 1
assert a_new.count("| 403 |") == 1
assert b_final.count("| 402 | 2027-01-02") == 1
assert b_final.count("| 403 | 2027-01-02") == 1
assert a_new.endswith("\n") and not a_new.endswith("\n\n")
assert b_final.endswith("\n") and not b_final.endswith("\n\n")
assert b_final.count("Round 36 到 Round 402，共三百六十八份") == 1

print("index-tail.md", a_old, "->", a_out, a_out - a_old)
print("rounds/README.md", b_old, "->", b_out, b_out - b_old)
print("data rows", sum(1 for x in a_new.split("\n") if x.startswith("| ") and " | " in x))

if DRY:
    print("dry run, nothing written")
    sys.exit(0)

TAIL.write_text(a_new)
MAIN.write_text(b_final)
print("written")
