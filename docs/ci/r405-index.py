#!/usr/bin/env python3
"""Round 405 index payload: append rows 400 (R403) and 401 (R404) to both index pages."""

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
assert a_old == 208451, a_old
assert b_old == 195548, b_old

AL = a.split("\n")
BL = b.split("\n")

assert AL[257].startswith("| 398 | 站点 `map.html`"), AL[257][:60]
assert AL[258].startswith("| 399 | 主页 `docs/ci/r402-ledger-a.py`"), AL[258][:60]
assert AL[259] == "", repr(AL[259])
assert AL[0] == "", repr(AL[0])
assert AL[260].startswith("> 订正（Round 284）"), AL[260][:40]

ROW400 = (
    "| 400 | 站点 `map.html`、`now.html`、`index.html`、`ci/r403-site.py`、"
    "`.github/workflows/r403-site.yml`；主页 `docs/ci/r403-index.py`、"
    "`.github/workflows/r403-index.yml`、`docs/rounds/index-tail.md`、`docs/rounds/README.md`、"
    "`docs/rounds/round-403.md` | "
    "这一轮将 R401、R402 欠下的索引与站点两笔补齐、末者建档：索引两页 206,573 / 194,536 → "
    "208,451 / 195,548、份数句到三百六十四份；站点三页 166,952 / 21,775 / 78,108 → "
    "168,281 / 21,754 / 78,739，`map.html` 补第 397、398 行、表后句首数字与链尾一并推到第 398 行，"
    "`now.html` 四卡换 402–399、台账句到 `round-402.md` / 三百六十六份 / 第 399 行，"
    "`index.html` 的 `Latest` 续 R401、R402 两段 | "
    "两支载荷 `a5a9011`、`120785a` 各挂一支 runner，索引数据 `ed3d4ad`、站点数据 `251d378`；"
    "建档 3,443（`1b86b9b`），`docs/rounds/` 到三百六十八份；十六页合计 504,769 → 506,708。 |"
)

ROW401 = (
    "| 401 | 主页 `docs/ci/r404-ledger-a.py`、`docs/ci/r404-ledger-b.py`、"
    "`.github/workflows/r404-ledgers.yml`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、"
    "`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、"
    "`docs/rounds/round-404.md` | "
    "这一轮将五份描述型台账对齐到 R403 截面，站点正文一个字节未动："
    "核对单 145,743 → 147,742（新起 `### Round 403` 章，章头三十三到三十四）、"
    "短链总账 81,062 → 81,702、阅读地图 123,274 → 123,806、导航审计 79,937 → 80,763、"
    "对账页 7,548 → 7,621，另将时点句、页表三行短号 `251d378`、五层表与落点行一并推到现量 | "
    "两支载荷与一支 runner 同一笔 `616b81b`，五文件一笔落库 `23c6a17`（五份合计 437,564 → 441,634）；"
    "建档 3,532（`19f631c`），`docs/rounds/` 到三百六十九份；十六页合计仍 506,708。 |"
)

a_new = "\n".join(AL[:259] + [ROW400, ROW401] + AL[259:])

assert b.count("Round 36 到 Round 398，共三百六十四份") == 1
b_new = b.replace(
    "Round 36 到 Round 398，共三百六十四份",
    "Round 36 到 Round 400，共三百六十六份",
)

BN = b_new.split("\n")
rows = [i for i in range(len(BN)) if BN[i].startswith("| 399 | 2027-")]
assert len(rows) == 1, rows
last = rows[0]
assert BN[last].startswith("| 399 | 2027-01-02 | [round-402.md](round-402.md)"), BN[last][:60]
assert BN[last + 1] == "", repr(BN[last + 1])

BROW400 = (
    "| 400 | 2027-01-02 | [round-403.md](round-403.md) | "
    "将 R401、R402 欠下的索引与站点两笔补齐：索引两页 206,573 / 194,536 → 208,451 / 195,548、"
    "份数句到三百六十四份；站点三页 166,952 / 21,775 / 78,108 → 168,281 / 21,754 / 78,739，"
    "`map.html` 补第 397、398 行并续链尾、`now.html` 四卡换 402–399、"
    "`index.html` 续 R401 与 R402 两段 | "
    "两支载荷加两支 runner，数据两笔落库（`ed3d4ad` / `251d378`）；建档 3,443（`1b86b9b`）；"
    "十六页合计 504,769 → 506,708 |"
)

BROW401 = (
    "| 401 | 2027-01-02 | [round-404.md](round-404.md) | "
    "将五份描述型台账对齐到 R403 截面：核对单 145,743 → 147,742（章头三十三到三十四）、"
    "短链总账 81,062 → 81,702、阅读地图 123,274 → 123,806、导航审计 79,937 → 80,763、"
    "对账页 7,548 → 7,621 | "
    "两支载荷与一支 runner 同一笔（`616b81b`），五文件一笔落库（`23c6a17`）；"
    "建档 3,532（`19f631c`）；站点正文未动，十六页合计仍 506,708 |"
)

b_final = "\n".join(BN[:last + 1] + [BROW400, BROW401] + BN[last + 1:])

a_out = len(a_new.encode())
b_out = len(b_final.encode())

assert a_new.count("| 400 |") == 1
assert a_new.count("| 401 |") == 1
assert b_final.count("| 400 | 2027-01-02") == 1
assert b_final.count("| 401 | 2027-01-02") == 1
assert a_new.endswith("\n") and not a_new.endswith("\n\n")
assert b_final.endswith("\n") and not b_final.endswith("\n\n")
assert b_final.count("Round 36 到 Round 400，共三百六十六份") == 1

print("index-tail.md", a_old, "->", a_out, a_out - a_old)
print("rounds/README.md", b_old, "->", b_out, b_out - b_old)
print("data rows", sum(1 for x in a_new.split("\n") if x.startswith("| ") and " | " in x))

if DRY:
    print("dry run, nothing written")
    sys.exit(0)

TAIL.write_text(a_new)
MAIN.write_text(b_final)
print("written")
