#!/usr/bin/env python3
"""Round 399 index payload: append rows 394 (R397) and 395 (R398) to both index pages."""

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
assert a_old == 202640, a_old
assert b_old == 192497, b_old

AL = a.split("\n")
BL = b.split("\n")

# --- 补记页：末行 393 在 AL[252]，随后是空行 AL[253] ---
assert AL[252].startswith("| 393 | 主页 `docs/ci/r396-ledger-a.py`"), AL[252][:60]
assert AL[253] == "", repr(AL[253])
assert AL[251].startswith("| 392 | 站点 `map.html`"), AL[251][:60]

ROW394 = (
    "| 394 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/ci/r397-index.py`、"
    "`docs/ci/r397-site.py`、`.github/workflows/r397-index.yml`、`.github/workflows/r397-site.yml`、"
    "`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/rounds/round-397.md` | "
    "这一轮将 R395、R396 欠下的索引与站点两笔补齐、末者建档：索引两页接上第 392、393 行，"
    "补记页 200,682 → 202,640、主索引 191,518 → 192,497、份数句到三百五十八份；"
    "站点三页 163,047 / 21,665 / 76,194 → 164,316 / 21,662 / 76,825，`map.html` 补第 391、392 行、"
    "表后句首句数字与链尾一并推到第 392 行，`now.html` 四卡换 396–393、"
    "台账句到 `round-396.md` / 三百六十份 / 第 393 行，`index.html` 的 `Latest` 续 R395、R396 两段 | "
    "两支载荷 `a4a05ff`、`f1b13f4` 各挂一支 runner，索引数据 `c00283a`、站点数据 `ced4258`；"
    "建档 3,143（`77fff27`），`docs/rounds/` 到三百六十二份；十六页合计 498,840 → 500,737，首次破五十万。 |"
)

ROW395 = (
    "| 395 | 主页 `docs/ci/r398-ledger-a.py`、`docs/ci/r398-ledger-b.py`、"
    "`.github/workflows/r398-ledgers.yml`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、"
    "`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、"
    "`docs/rounds/round-398.md` | "
    "这一轮将五份描述型台账从 R395 截面一步推到 R397，站点正文一个字节未动："
    "核对单 139,352 → 141,520（新起 `### Round 397` 章，章头三十到三十一）、短链总账 79,665 → 80,075、"
    "阅读地图 121,786 → 122,317、导航审计 77,399 → 78,291、对账页 7,329 → 7,402，"
    "另将时点句、页表三行短号 `ced4258`、五层表与落点行一并推到现量 | "
    "两支载荷与一支 runner 同一笔 `d81c4b5`，五文件一笔落库 `54910cf`（五份合计 426,531 → 429,605）；"
    "建档 3,709（`799c8ef`），`docs/rounds/` 到三百六十三份；十六页合计仍 500,737。 |"
)

a_new = "\n".join(AL[:253] + [ROW394, ROW395] + AL[253:])

# --- 主索引：份数句与两行表体 ---
assert b.count("Round 36 到 Round 392，共三百五十八份") == 1
b_new = b.replace(
    "Round 36 到 Round 392，共三百五十八份",
    "Round 36 到 Round 394，共三百六十份",
)

BN = b_new.split("\n")
rows = [i for i in range(len(BN)) if BN[i].startswith("| 393 | 2027-")]
assert len(rows) == 1, rows
last = rows[0]
assert BN[last].startswith("| 393 | 2027-01-02 | [round-396.md](round-396.md)"), BN[last][:60]
assert BN[last + 1] == "", repr(BN[last + 1])

BROW394 = (
    "| 394 | 2027-01-02 | [round-397.md](round-397.md) | "
    "将 R395、R396 欠下的索引与站点两笔补齐：索引两页 200,682 / 191,518 → 202,640 / 192,497、"
    "份数句到三百五十八份；站点三页 163,047 / 21,665 / 76,194 → 164,316 / 21,662 / 76,825，"
    "`map.html` 补第 391、392 行并续链尾、`now.html` 四卡换 396–393、"
    "`index.html` 续 R395 与 R396 两段 | "
    "两支载荷加两支 runner，数据两笔落库（`c00283a` / `ced4258`）；建档 3,143（`77fff27`）；"
    "十六页合计 498,840 → 500,737，首次破五十万 |"
)

BROW395 = (
    "| 395 | 2027-01-02 | [round-398.md](round-398.md) | "
    "将五份描述型台账从 R395 截面一步推到 R397：核对单 139,352 → 141,520（章头三十到三十一）、"
    "短链总账 79,665 → 80,075、阅读地图 121,786 → 122,317、导航审计 77,399 → 78,291、"
    "对账页 7,329 → 7,402 | "
    "两支载荷与一支 runner 同一笔（`d81c4b5`），五文件一笔落库（`54910cf`）；"
    "建档 3,709（`799c8ef`）；站点正文未动，十六页合计仍 500,737 |"
)

b_final = "\n".join(BN[:last + 1] + [BROW394, BROW395] + BN[last + 1:])

a_out = len(a_new.encode())
b_out = len(b_final.encode())

assert a_new.count("| 394 |") == 1
assert a_new.count("| 395 |") == 1
assert a_new.count("三百五十八份") == 3  # 旧文两枚 + 新行引旧份数一枚
assert b_final.count("三百六十份") == 1
assert b_final.count("| 394 | 2027-01-02") == 1
assert b_final.count("| 395 | 2027-01-02") == 1
assert b_final.endswith("的。外链为 30 天签名票据，到期需替换。</i></p>\n")
assert a_new.endswith("不看回执。\n")

print("index-tail.md", a_old, "->", a_out, a_out - a_old)
print("rounds/README.md", b_old, "->", b_out, b_out - b_old)

assert a_out == 204596, a_out
assert b_out == 193524, b_out

if DRY:
    print("dry run, nothing written")
    sys.exit(0)

TAIL.write_text(a_new)
MAIN.write_text(b_final)
print("written")
