#!/usr/bin/env python3
"""Round 403 index payload: append rows 398 (R401) and 399 (R402) to both index pages."""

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
assert a_old == 206573, a_old
assert b_old == 194536, b_old

AL = a.split("\n")
BL = b.split("\n")

# --- 补记页：末行 397 在 AL[256]，随后是空行 AL[257] ---
assert AL[255].startswith("| 396 | 站点 `map.html`"), AL[255][:60]
assert AL[256].startswith("| 397 | 主页 `docs/ci/r400-ledger-a.py`"), AL[256][:60]
assert AL[257] == "", repr(AL[257])
assert AL[0] == "", repr(AL[0])
assert AL[258].startswith("> 订正（Round 284）"), AL[258][:40]

ROW398 = (
    "| 398 | 站点 `map.html`、`now.html`、`index.html`、`ci/r401-site.py`、"
    "`.github/workflows/r401-site.yml`；主页 `docs/ci/r401-index.py`、"
    "`.github/workflows/r401-index.yml`、`docs/rounds/index-tail.md`、`docs/rounds/README.md`、"
    "`docs/rounds/round-401.md` | "
    "这一轮将 R399、R400 欠下的索引与站点两笔补齐、末者建档：索引两页 204,596 / 193,524 → "
    "206,573 / 194,536、份数句到三百六十二份；站点三页 165,661 / 21,732 / 77,477 → "
    "166,952 / 21,775 / 78,108，`map.html` 补第 395、396 行、表后句首数字与链尾一并推到第 396 行，"
    "`now.html` 四卡换 400–397、台账句到 `round-400.md` / 三百六十四份 / 第 397 行，"
    "`index.html` 的 `Latest` 续 R399、R400 两段 | "
    "两支载荷 `65a36d4`、`efd6917` 各挂一支 runner，索引数据 `731ca48`、站点数据 `3c4f348`；"
    "建档 3,428（`b5a5f81`），`docs/rounds/` 到三百六十六份；十六页合计 502,804 → 504,769。 |"
)

ROW399 = (
    "| 399 | 主页 `docs/ci/r402-ledger-a.py`、`docs/ci/r402-ledger-b.py`、"
    "`.github/workflows/r402-ledgers.yml`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、"
    "`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、"
    "`docs/rounds/round-402.md` | "
    "这一轮将五份描述型台账从 R399 截面一步推到 R401，站点正文一个字节未动："
    "核对单 143,667 → 145,743（新起 `### Round 401` 章，章头三十二到三十三）、"
    "短链总账 80,541 → 81,062、阅读地图 122,776 → 123,274、导航审计 79,118 → 79,937、"
    "对账页 7,475 → 7,548，另将时点句、页表三行短号 `3c4f348`、五层表与落点行一并推到现量 | "
    "两支载荷与一支 runner 同一笔 `f0de421`，五文件一笔落库 `7484ded`（五份合计 433,577 → 437,564）；"
    "建档 3,476（`847d207`），`docs/rounds/` 到三百六十七份；十六页合计仍 504,769。 |"
)

a_new = "\n".join(AL[:257] + [ROW398, ROW399] + AL[257:])

# --- 主索引：份数句与两行表体 ---
assert b.count("Round 36 到 Round 396，共三百六十二份") == 1
b_new = b.replace(
    "Round 36 到 Round 396，共三百六十二份",
    "Round 36 到 Round 398，共三百六十四份",
)

BN = b_new.split("\n")
rows = [i for i in range(len(BN)) if BN[i].startswith("| 397 | 2027-")]
assert len(rows) == 1, rows
last = rows[0]
assert BN[last].startswith("| 397 | 2027-01-02 | [round-400.md](round-400.md)"), BN[last][:60]
assert BN[last + 1] == "", repr(BN[last + 1])

BROW398 = (
    "| 398 | 2027-01-02 | [round-401.md](round-401.md) | "
    "将 R399、R400 欠下的索引与站点两笔补齐：索引两页 204,596 / 193,524 → 206,573 / 194,536、"
    "份数句到三百六十二份；站点三页 165,661 / 21,732 / 77,477 → 166,952 / 21,775 / 78,108，"
    "`map.html` 补第 395、396 行并续链尾、`now.html` 四卡换 400–397、"
    "`index.html` 续 R399 与 R400 两段 | "
    "两支载荷加两支 runner，数据两笔落库（`731ca48` / `3c4f348`）；建档 3,428（`b5a5f81`）；"
    "十六页合计 502,804 → 504,769 |"
)

BROW399 = (
    "| 399 | 2027-01-02 | [round-402.md](round-402.md) | "
    "将五份描述型台账从 R399 截面一步推到 R401：核对单 143,667 → 145,743（章头三十二到三十三）、"
    "短链总账 80,541 → 81,062、阅读地图 122,776 → 123,274、导航审计 79,118 → 79,937、"
    "对账页 7,475 → 7,548 | "
    "两支载荷与一支 runner 同一笔（`f0de421`），五文件一笔落库（`7484ded`）；"
    "建档 3,476（`847d207`）；站点正文未动，十六页合计仍 504,769 |"
)

b_final = "\n".join(BN[:last + 1] + [BROW398, BROW399] + BN[last + 1:])

a_out = len(a_new.encode())
b_out = len(b_final.encode())

assert a_new.count("| 398 |") == 1
assert a_new.count("| 399 |") == 1
assert b_final.count("| 398 | 2027-01-02") == 1
assert b_final.count("| 399 | 2027-01-02") == 1
assert a_new.endswith("\n") and not a_new.endswith("\n\n")
assert b_final.endswith("\n") and not b_final.endswith("\n\n")
assert b_final.count("Round 36 到 Round 398，共三百六十四份") == 1

print("index-tail.md", a_old, "->", a_out, a_out - a_old)
print("rounds/README.md", b_old, "->", b_out, b_out - b_old)
print("rows in tail", sum(1 for x in a_new.split("\n") if x.startswith("| ") and " | " in x))

if DRY:
    print("dry run, nothing written")
    sys.exit(0)

TAIL.write_text(a_new)
MAIN.write_text(b_final)
print("written")
