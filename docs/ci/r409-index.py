#!/usr/bin/env python3
"""Round 409 index payload: append rows 404 (R407) and 405 (R408) to both index pages."""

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
assert a_old == 212183, a_old
assert b_old == 197551, b_old

AL = a.split("\n")
BL = b.split("\n")

assert AL[260].startswith("| 401 | 主页 `docs/ci/r404-ledger-a.py`"), AL[260][:60]
assert AL[261].startswith("| 402 | 站点 `map.html`"), AL[261][:60]
assert AL[262].startswith("| 403 | 主页 `docs/ci/r406-ledger-a.py`"), AL[262][:60]
assert AL[263] == "", repr(AL[263])
assert AL[0] == "", repr(AL[0])
assert AL[264].startswith("> 订正（Round 284）"), AL[264][:40]

ROW404 = (
    "| 404 | 站点 `map.html`、`now.html`、`index.html`、`ci/r407-site.py`、"
    "`.github/workflows/r407-site.yml`；主页 `docs/ci/r407-index.py`、"
    "`.github/workflows/r407-index.yml`、`docs/rounds/index-tail.md`、`docs/rounds/README.md`、"
    "`docs/rounds/round-407.md` | "
    "这一轮将 R405、R406 欠下的索引与站点两笔补齐、末者建档：索引两页 210,318 / 196,549 → "
    "212,183 / 197,551、份数句到三百六十八份；站点三页 169,599 / 21,743 / 79,359 → "
    "170,918 / 21,733 / 79,980，`map.html` 补第 401、402 行、表后句首数字与链尾一并推到第 402 行，"
    "`now.html` 四卡换 406–403、台账句到 `round-406.md` / 三百七十份 / 第 403 行，"
    "`index.html` 的 `Latest` 续 R405、R406 两段 | "
    "两支载荷 `501f608`、`da204f8` 各挂一支 runner，索引数据 `a376353`、站点数据 `af87d57`；"
    "建档 3,225（`ba24c16`），`docs/rounds/` 到三百七十二份；十六页合计 508,635 → 510,565。 |"
)

ROW405 = (
    "| 405 | 主页 `docs/ci/r408-ledger-a.py`、`docs/ci/r408-ledger-b.py`、"
    "`.github/workflows/r408-ledgers.yml`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、"
    "`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、"
    "`docs/rounds/round-408.md` | "
    "这一轮将五份描述型台账对齐到 R407 截面，站点正文一个字节未动："
    "核对单 149,734 → 151,753（新起 `### Round 407` 章，章头三十五到三十六）、"
    "短链总账 82,335 → 82,968、阅读地图 124,364 → 124,919、导航审计 81,589 → 82,415、"
    "对账页 7,694 → 7,767，另将时点句、页表三行短号 `af87d57`、五层表与落点行一并推到现量 | "
    "两支载荷与一支 runner 同一笔 `708e4b9`，五文件一笔落库 `1881401`（五份合计 445,716 → 449,822）；"
    "建档 3,475（`bbe182b`），`docs/rounds/` 到三百七十三份；十六页合计仍 510,565。 |"
)

a_new = "\n".join(AL[:263] + [ROW404, ROW405] + AL[263:])

assert b.count("Round 36 到 Round 402，共三百六十八份") == 1
b_new = b.replace(
    "Round 36 到 Round 402，共三百六十八份",
    "Round 36 到 Round 404，共三百七十份",
)

BN = b_new.split("\n")
rows = [i for i in range(len(BN)) if BN[i].startswith("| 403 | 2027-")]
assert len(rows) == 1, rows
last = rows[0]
assert BN[last].startswith("| 403 | 2027-01-02 | [round-406.md](round-406.md)"), BN[last][:60]
assert BN[last + 1] == "", repr(BN[last + 1])

BROW404 = (
    "| 404 | 2027-01-02 | [round-407.md](round-407.md) | "
    "将 R405、R406 欠下的索引与站点两笔补齐：索引两页 210,318 / 196,549 → 212,183 / 197,551、"
    "份数句到三百六十八份；站点三页 169,599 / 21,743 / 79,359 → 170,918 / 21,733 / 79,980，"
    "`map.html` 补第 401、402 行并续链尾、`now.html` 四卡换 406–403、"
    "`index.html` 续 R405 与 R406 两段 | "
    "两支载荷加两支 runner，数据两笔落库（`a376353` / `af87d57`）；建档 3,225（`ba24c16`）；"
    "十六页合计 508,635 → 510,565 |"
)

BROW405 = (
    "| 405 | 2027-01-02 | [round-408.md](round-408.md) | "
    "将五份描述型台账对齐到 R407 截面：核对单 149,734 → 151,753（章头三十五到三十六）、"
    "短链总账 82,335 → 82,968、阅读地图 124,364 → 124,919、导航审计 81,589 → 82,415、"
    "对账页 7,694 → 7,767 | "
    "两支载荷与一支 runner 同一笔（`708e4b9`），五文件一笔落库（`1881401`）；"
    "建档 3,475（`bbe182b`）；站点正文未动，十六页合计仍 510,565 |"
)

b_final = "\n".join(BN[:last + 1] + [BROW404, BROW405] + BN[last + 1:])

a_out = len(a_new.encode())
b_out = len(b_final.encode())

assert a_new.count("| 404 |") == 1
assert a_new.count("| 405 |") == 1
assert b_final.count("| 404 | 2027-01-02") == 1
assert b_final.count("| 405 | 2027-01-02") == 1
assert a_new.endswith("\n") and not a_new.endswith("\n\n")
assert b_final.endswith("\n") and not b_final.endswith("\n\n")
assert b_final.count("Round 36 到 Round 404，共三百七十份") == 1

print("index-tail.md", a_old, "->", a_out, a_out - a_old)
print("rounds/README.md", b_old, "->", b_out, b_out - b_old)
print("data rows", sum(1 for x in a_new.split("\n") if x.startswith("| ") and " | " in x))

if DRY:
    print("dry run, nothing written")
    sys.exit(0)

TAIL.write_text(a_new)
MAIN.write_text(b_final)
print("written")
