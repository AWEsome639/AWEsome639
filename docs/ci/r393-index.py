#!/usr/bin/env python3
"""Round 393 index payload: append rows 388 (R391) and 389 (R392) to both index pages."""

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
assert a_old == 196896, a_old
assert b_old == 189590, b_old

AL = a.split("\n")
BL = b.split("\n")

# --- 补记页：末行 387 在 AL[246]，随后是空行 AL[247] ---
assert AL[246].startswith("| 387 | 主页 `docs/ci/r390-ledger-a.py`"), AL[246][:60]
assert AL[247] == "", repr(AL[247])
assert AL[245].startswith("| 386 | 站点 `map.html`"), AL[245][:60]
assert sum(1 for r in AL if r.startswith("| ")) > 200

ROW388 = (
    "| 388 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/ci/r391-index.py`、"
    "`docs/ci/r391-site.py`、`.github/workflows/r391-index.yml`、`.github/workflows/r391-site.yml`、"
    "`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/rounds/round-391.md` | "
    "这一轮将 R389、R390 两轮欠下的索引与站点补齐、末者建档：索引两页接上第 386、387 行，"
    "补记页 194,961 → 196,896、主索引 188,626 → 189,590、份数句到三百五十二份；"
    "站点三页到 160,452 / 21,668 / 74,962，`map.html` 补第 385、386 行、"
    "表后句首句数字与链尾一并推到第 386 行，`now.html` 四卡换 390–387、"
    "台账句到 `round-390.md` / 三百五十四份 / 第 387 行，`index.html` 的 `Latest` 续 R389、R390 两段 | "
    "两支载荷 `53ffed7`、`5f137d8` 各挂一支 runner，索引数据 `7b6b4b9`、站点数据 `9120db7`；"
    "建档 3,211（`ae68cbd`），`docs/rounds/` 到三百五十六份；十六页合计 493,068 → 495,016。 |"
)

ROW389 = (
    "| 389 | 主页 `docs/ci/r392-ledger-a.py`、`docs/ci/r392-ledger-b.py`、"
    "`.github/workflows/r392-ledgers.yml`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、"
    "`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、"
    "`docs/rounds/round-392.md` | "
    "这一轮将五份描述型台账从 R389 截面一步推到 R391，站点正文一个字节未动："
    "核对单 132,685 → 134,867（新起 `### Round 391` 章）、短链总账 77,603 → 78,258、"
    "阅读地图 120,150 → 120,952、导航审计 74,608 → 75,486、对账页 7,110 → 7,183，"
    "另将阅读地图时点句、页表三行短号 `9120db7`、五层表与落点行一并推到现量 | "
    "两支载荷与一支 runner 同一笔 `fa74f97`，五文件一笔落库 `14f7b8d`（五份合计 412,156 → 416,746）；"
    "建档 2,904（`4258ed3`），`docs/rounds/` 到三百五十七份；十六页合计仍 495,016。 |"
)

a_new = "\n".join(AL[:247] + [ROW388, ROW389] + AL[247:])

# --- 主索引：份数句与两行表体 ---
assert b.count("Round 36 到 Round 386，共三百五十二份") == 1
b_new = b.replace(
    "Round 36 到 Round 386，共三百五十二份",
    "Round 36 到 Round 388，共三百五十四份",
)

BN = b_new.split("\n")
rows = [i for i in range(len(BN)) if BN[i].startswith("| 387 | 2027-")]
assert len(rows) == 1, rows
last = rows[0]
assert BN[last].startswith("| 387 | 2027-01-02 | [round-390.md](round-390.md)"), BN[last][:60]
assert BN[last + 1].startswith("|") is False

BROW388 = (
    "| 388 | 2027-01-02 | [round-391.md](round-391.md) | "
    "将 R389、R390 欠下的索引与站点两笔补齐：索引两页 194,961 / 188,626 → 196,896 / 189,590、"
    "份数句到三百五十二份；站点三页 159,123 / 21,668 / 74,343 → 160,452 / 21,668 / 74,962，"
    "`map.html` 补第 385、386 行并续链尾、`now.html` 四卡换 390–387、"
    "`index.html` 续 R389 与 R390 两段 | "
    "两支载荷加两支 runner，数据两笔落库（`7b6b4b9` / `9120db7`）；建档 3,211（`ae68cbd`）；"
    "十六页合计 493,068 → 495,016 |"
)

BROW389 = (
    "| 389 | 2027-01-02 | [round-392.md](round-392.md) | "
    "将五份描述型台账从 R389 截面一步推到 R391：核对单 132,685 → 134,867、"
    "短链总账 77,603 → 78,258、阅读地图 120,150 → 120,952、导航审计 74,608 → 75,486、"
    "对账页 7,110 → 7,183 | "
    "两支载荷与一支 runner 同一笔，五文件一笔落库（`14f7b8d`）；建档 2,904（`4258ed3`）；"
    "站点正文未动，十六页合计仍 495,016 |"
)

b_final = "\n".join(BN[:last + 1] + [BROW388, BROW389] + BN[last + 1:])

a_out = len(a_new.encode())
b_out = len(b_final.encode())

assert a_new.count("| 388 |") == 1
assert a_new.count("| 389 |") == 1
assert a_new.count("三百五十二份") == 2  # 新行引了旧份数 + 主索引旧句已改
assert b_final.count("三百五十四份") == 1
assert b_final.count("| 388 | 2027-01-02") == 1
assert b_final.count("| 389 | 2027-01-02") == 1
assert b_final.endswith("的。外链为 30 天签名票据，到期需替换。</i></p>\n")
assert a_new.endswith("不看回执。\n")

print("index-tail.md", a_old, "->", a_out, a_out - a_old)
print("rounds/README.md", b_old, "->", b_out, b_out - b_old)

if DRY:
    print("dry run, nothing written")
    sys.exit(0)

TAIL.write_text(a_new)
MAIN.write_text(b_final)
print("written")
