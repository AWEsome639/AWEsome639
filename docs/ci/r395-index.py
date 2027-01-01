#!/usr/bin/env python3
"""Round 395 index payload: append rows 390 (R393) and 391 (R394) to both index pages."""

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
assert a_old == 198792, a_old
assert b_old == 190554, b_old

AL = a.split("\n")
BL = b.split("\n")

# --- 补记页：末行 389 在 AL[248]，随后是空行 AL[249] ---
assert AL[248].startswith("| 389 | 主页 `docs/ci/r392-ledger-a.py`"), AL[248][:60]
assert AL[249] == "", repr(AL[249])
assert AL[247].startswith("| 388 | 站点 `map.html`"), AL[247][:60]

ROW390 = (
    "| 390 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/ci/r393-index.py`、"
    "`docs/ci/r393-site.py`、`.github/workflows/r393-index.yml`、`.github/workflows/r393-site.yml`、"
    "`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/rounds/round-393.md` | "
    "这一轮将 R391、R392 欠下的索引与站点补齐、末者建档：索引两页接上第 388、389 行，"
    "补记页 196,896 → 198,792、主索引 189,590 → 190,554、份数句到三百五十四份；"
    "站点三页到 161,784 / 21,668 / 75,581，`map.html` 补第 387、388 行、"
    "表后句首句数字与链尾一并推到第 388 行，`now.html` 四卡换 392–389、"
    "台账句到 `round-392.md` / 三百五十六份 / 第 389 行，`index.html` 的 `Latest` 续 R391、R392 两段 | "
    "两支载荷 `d159a10`、`55b5704` 各挂一支 runner，索引数据 `0b85195`、站点数据 `8bec050`；"
    "建档 3,305（`6062f57`），`docs/rounds/` 到三百五十八份；十六页合计 495,016 → 496,967。 |"
)

ROW391 = (
    "| 391 | 主页 `docs/ci/r394-ledger-a.py`、`docs/ci/r394-ledger-b.py`、"
    "`.github/workflows/r394-ledgers.yml`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、"
    "`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、"
    "`docs/rounds/round-394.md` | "
    "这一轮将五份描述型台账从 R391 截面一步推到 R393，站点正文一个字节未动："
    "核对单 134,867 → 137,026（新起 `### Round 393` 章）、短链总账 78,258 → 78,885、"
    "阅读地图 120,952 → 121,321、导航审计 75,486 → 76,433、对账页 7,183 → 7,256，"
    "另将阅读地图时点句、页表三行短号 `8bec050`、五层表与落点行一并推到现量 | "
    "两支载荷与一支 runner 同一笔 `d89af2c`，五文件一笔落库 `d896b81`（五份合计 416,746 → 420,921）；"
    "建档 3,714（`0945dae`），`docs/rounds/` 到三百五十九份；十六页合计仍 496,967。 |"
)

a_new = "\n".join(AL[:249] + [ROW390, ROW391] + AL[249:])

# --- 主索引：份数句与两行表体 ---
assert b.count("Round 36 到 Round 388，共三百五十四份") == 1
b_new = b.replace(
    "Round 36 到 Round 388，共三百五十四份",
    "Round 36 到 Round 390，共三百五十六份",
)

BN = b_new.split("\n")
rows = [i for i in range(len(BN)) if BN[i].startswith("| 389 | 2027-")]
assert len(rows) == 1, rows
last = rows[0]
assert BN[last].startswith("| 389 | 2027-01-02 | [round-392.md](round-392.md)"), BN[last][:60]
assert BN[last + 1] == "", repr(BN[last + 1])

BROW390 = (
    "| 390 | 2027-01-02 | [round-393.md](round-393.md) | "
    "将 R391、R392 欠下的索引与站点两笔补齐：索引两页 196,896 / 189,590 → 198,792 / 190,554、"
    "份数句到三百五十四份；站点三页 160,452 / 21,668 / 74,962 → 161,784 / 21,668 / 75,581，"
    "`map.html` 补第 387、388 行并续链尾、`now.html` 四卡换 392–389、"
    "`index.html` 续 R391 与 R392 两段 | "
    "两支载荷加两支 runner，数据两笔落库（`0b85195` / `8bec050`）；建档 3,305（`6062f57`）；"
    "十六页合计 495,016 → 496,967 |"
)

BROW391 = (
    "| 391 | 2027-01-02 | [round-394.md](round-394.md) | "
    "将五份描述型台账从 R391 截面一步推到 R393：核对单 134,867 → 137,026、"
    "短链总账 78,258 → 78,885、阅读地图 120,952 → 121,321、导航审计 75,486 → 76,433、"
    "对账页 7,183 → 7,256 | "
    "两支载荷与一支 runner 同一笔，五文件一笔落库（`d896b81`）；建档 3,714（`0945dae`）；"
    "站点正文未动，十六页合计仍 496,967 |"
)

b_final = "\n".join(BN[:last + 1] + [BROW390, BROW391] + BN[last + 1:])

a_out = len(a_new.encode())
b_out = len(b_final.encode())

assert a_new.count("| 390 |") == 1
assert a_new.count("| 391 |") == 1
assert a_new.count("三百五十四份") == 3  # 旧文两枚 + 新行引旧份数一枚
assert b_final.count("三百五十六份") == 1
assert b_final.count("| 390 | 2027-01-02") == 1
assert b_final.count("| 391 | 2027-01-02") == 1
assert b_final.endswith("的。外链为 30 天签名票据，到期需替换。</i></p>\n")
assert a_new.endswith("不看回执。\n")

print("index-tail.md", a_old, "->", a_out, a_out - a_old)
print("rounds/README.md", b_old, "->", b_out, b_out - b_old)

assert a_out == 200682, a_out
assert b_out == 191518, b_out

if DRY:
    print("dry run, nothing written")
    sys.exit(0)

TAIL.write_text(a_new)
MAIN.write_text(b_final)
print("written")
