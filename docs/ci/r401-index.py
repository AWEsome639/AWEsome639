#!/usr/bin/env python3
"""Round 401 index payload: append rows 396 (R399) and 397 (R400) to both index pages."""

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
assert a_old == 204596, a_old
assert b_old == 193524, b_old

AL = a.split("\n")
BL = b.split("\n")

# --- 补记页：末行 395 在 AL[254]，随后是空行 AL[255] ---
assert AL[253].startswith("| 394 | 站点 `map.html`"), AL[253][:60]
assert AL[254].startswith("| 395 | 主页 `docs/ci/r398-ledger-a.py`"), AL[254][:60]
assert AL[255] == "", repr(AL[255])
assert AL[0] == "", repr(AL[0])

ROW396 = (
    "| 396 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/ci/r399-index.py`、"
    "`docs/ci/r399-site.py`、`.github/workflows/r399-index.yml`、`.github/workflows/r399-site.yml`、"
    "`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/rounds/round-399.md` | "
    "这一轮将 R397、R398 欠下的索引与站点两笔补齐、末者建档：索引两页 202,640 / 192,497 → "
    "204,596 / 193,524、份数句到三百六十份；站点三页 164,316 / 21,662 / 76,825 → "
    "165,661 / 21,732 / 77,477，`map.html` 补第 393、394 行、表后句首句数字与链尾一并推到第 394 行，"
    "`now.html` 四卡换 398–395、台账句到 `round-398.md` / 三百六十二份 / 第 395 行，"
    "`index.html` 的 `Latest` 续 R397、R398 两段 | "
    "两支载荷 `d90da1d`、`e939299` 各挂一支 runner（站点那支先误置 `ci/`，"
    "补推 `.github/workflows/r399-site.yml` 才触发），索引数据 `2850687`、站点数据 `543aaa7`；"
    "建档 3,187（`bd65904`），`docs/rounds/` 到三百六十四份；十六页合计 500,737 → 502,804。 |"
)

ROW397 = (
    "| 397 | 主页 `docs/ci/r400-ledger-a.py`、`docs/ci/r400-ledger-b.py`、"
    "`.github/workflows/r400-ledgers.yml`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、"
    "`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、"
    "`docs/rounds/round-400.md` | "
    "这一轮将五份描述型台账从 R397 截面一步推到 R399，站点正文一个字节未动："
    "核对单 141,520 → 143,667（新起 `### Round 399` 章，章头三十一到三十二）、"
    "短链总账 80,075 → 80,541、阅读地图 122,317 → 122,776、导航审计 78,291 → 79,118、"
    "对账页 7,402 → 7,475，另将时点句、页表三行短号 `543aaa7`、五层表与落点行一并推到现量 | "
    "两支载荷与一支 runner 同一笔 `8b175f8`，五文件一笔落库 `d653989`（五份合计 429,605 → 433,577）；"
    "建档 3,231（`6cda9c9`），`docs/rounds/` 到三百六十五份；十六页合计仍 502,804。 |"
)

a_new = "\n".join(AL[:255] + [ROW396, ROW397] + AL[255:])

# --- 主索引：份数句与两行表体 ---
assert b.count("Round 36 到 Round 394，共三百六十份") == 1
b_new = b.replace(
    "Round 36 到 Round 394，共三百六十份",
    "Round 36 到 Round 396，共三百六十二份",
)

BN = b_new.split("\n")
rows = [i for i in range(len(BN)) if BN[i].startswith("| 395 | 2027-")]
assert len(rows) == 1, rows
last = rows[0]
assert BN[last].startswith("| 395 | 2027-01-02 | [round-398.md](round-398.md)"), BN[last][:60]
assert BN[last + 1] == "", repr(BN[last + 1])

BROW396 = (
    "| 396 | 2027-01-02 | [round-399.md](round-399.md) | "
    "将 R397、R398 欠下的索引与站点两笔补齐：索引两页 202,640 / 192,497 → 204,596 / 193,524、"
    "份数句到三百六十份；站点三页 164,316 / 21,662 / 76,825 → 165,661 / 21,732 / 77,477，"
    "`map.html` 补第 393、394 行并续链尾、`now.html` 四卡换 398–395、"
    "`index.html` 续 R397 与 R398 两段 | "
    "两支载荷加两支 runner，数据两笔落库（`2850687` / `543aaa7`）；建档 3,187（`bd65904`）；"
    "十六页合计 500,737 → 502,804 |"
)

BROW397 = (
    "| 397 | 2027-01-02 | [round-400.md](round-400.md) | "
    "将五份描述型台账从 R397 截面一步推到 R399：核对单 141,520 → 143,667（章头三十一到三十二）、"
    "短链总账 80,075 → 80,541、阅读地图 122,317 → 122,776、导航审计 78,291 → 79,118、"
    "对账页 7,402 → 7,475 | "
    "两支载荷与一支 runner 同一笔（`8b175f8`），五文件一笔落库（`d653989`）；"
    "建档 3,231（`6cda9c9`）；站点正文未动，十六页合计仍 502,804 |"
)

b_final = "\n".join(BN[:last + 1] + [BROW396, BROW397] + BN[last + 1:])

a_out = len(a_new.encode())
b_out = len(b_final.encode())

assert a_new.count("| 396 |") == 1
assert a_new.count("| 397 |") == 1
assert a_new.count("三百六十二份") == 2  # 旧文一枚 + 新行引旧值一枚
assert a_new.count("三百六十份") == 3  # 旧文两枚 + 新行引旧值一枚
assert b_final.count("三百六十二份") == 1  # 份数句自身
assert b_final.count("三百六十份") == 1  # 新行引旧值一枚
assert b_final.count("| 396 | 2027-01-02") == 1
assert b_final.count("| 397 | 2027-01-02") == 1
assert a_new.endswith("\n") and not a_new.endswith("\n\n")
assert b_final.endswith("\n") and not b_final.endswith("\n\n")

print("index-tail.md", a_old, "->", a_out, a_out - a_old)
print("rounds/README.md", b_old, "->", b_out, b_out - b_old)

assert a_out == 206573, a_out
assert b_out == 194536, b_out

if DRY:
    print("dry run, nothing written")
    sys.exit(0)

TAIL.write_text(a_new)
MAIN.write_text(b_final)
print("written")
