#!/usr/bin/env python3
"""Round 397 index payload: append rows 392 (R395) and 393 (R396) to both index pages."""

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
assert a_old == 200682, a_old
assert b_old == 191518, b_old

AL = a.split("\n")
BL = b.split("\n")

# --- 补记页：末行 391 在 AL[250]，随后是空行 AL[251] ---
assert AL[250].startswith("| 391 | 主页 `docs/ci/r394-ledger-a.py`"), AL[250][:60]
assert AL[251] == "", repr(AL[251])
assert AL[249].startswith("| 390 | 站点 `map.html`"), AL[249][:60]

ROW392 = (
    "| 392 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/ci/r395-index.py`、"
    "`docs/ci/r395-site.py`、`.github/workflows/r395-index.yml`、`.github/workflows/r395-site.yml`、"
    "`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/rounds/round-395.md` | "
    "这一轮将 R393、R394 欠下的索引与站点两笔补齐、末者建档：索引两页接上第 390、391 行，"
    "补记页 198,792 → 200,682、主索引 190,554 → 191,518、份数句到三百五十六份；"
    "站点三页到 163,047 / 21,665 / 76,194，`map.html` 补第 389、390 行、"
    "表后句首句数字与链尾一并推到第 390 行，`now.html` 四卡换 394–391、"
    "台账句到 `round-394.md` / 三百五十八份 / 第 391 行，`index.html` 的 `Latest` 续 R393、R394 两段 | "
    "两支载荷 `de55947`、`f8ed4fd` 各挂一支 runner，索引数据 `ed0cde0`、站点数据 `6c37a38`；"
    "建档 3,118（`60cbe04`），`docs/rounds/` 到三百六十份；十六页合计 496,967 → 498,840。 |"
)

ROW393 = (
    "| 393 | 主页 `docs/ci/r396-ledger-a.py`、`docs/ci/r396-ledger-b.py`、"
    "`.github/workflows/r396-ledgers.yml`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、"
    "`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、"
    "`docs/rounds/round-396.md` | "
    "这一轮将五份描述型台账从 R393 截面一步推到 R395，站点正文一个字节未动："
    "核对单 137,026 → 139,352（新起 `### Round 395` 章）、短链总账 78,885 → 79,665、"
    "阅读地图 121,321 → 121,786、导航审计 76,433 → 77,399、对账页 7,256 → 7,329，"
    "另将时点句、页表三行短号 `6c37a38`、五层表与落点行一并推到现量，"
    "`now.html` 那三字节净减（台账句少一个汉字）也记进章内 | "
    "两支载荷与一支 runner 同一笔 `89c1336`，五文件一笔落库 `6f1dcac`（五份合计 420,921 → 426,531）；"
    "建档 3,269（`581045b`），`docs/rounds/` 到三百六十一份；十六页合计仍 498,840。 |"
)

a_new = "\n".join(AL[:251] + [ROW392, ROW393] + AL[251:])

# --- 主索引：份数句与两行表体 ---
assert b.count("Round 36 到 Round 390，共三百五十六份") == 1
b_new = b.replace(
    "Round 36 到 Round 390，共三百五十六份",
    "Round 36 到 Round 392，共三百五十八份",
)

BN = b_new.split("\n")
rows = [i for i in range(len(BN)) if BN[i].startswith("| 391 | 2027-")]
assert len(rows) == 1, rows
last = rows[0]
assert BN[last].startswith("| 391 | 2027-01-02 | [round-394.md](round-394.md)"), BN[last][:60]
assert BN[last + 1] == "", repr(BN[last + 1])

BROW392 = (
    "| 392 | 2027-01-02 | [round-395.md](round-395.md) | "
    "将 R393、R394 欠下的索引与站点两笔补齐：索引两页 198,792 / 190,554 → 200,682 / 191,518、"
    "份数句到三百五十六份；站点三页 161,784 / 21,668 / 75,581 → 163,047 / 21,665 / 76,194，"
    "`map.html` 补第 389、390 行并续链尾、`now.html` 四卡换 394–391、"
    "`index.html` 续 R393 与 R394 两段 | "
    "两支载荷加两支 runner，数据两笔落库（`ed0cde0` / `6c37a38`）；建档 3,118（`60cbe04`）；"
    "十六页合计 496,967 → 498,840 |"
)

BROW393 = (
    "| 393 | 2027-01-02 | [round-396.md](round-396.md) | "
    "将五份描述型台账从 R393 截面一步推到 R395：核对单 137,026 → 139,352、"
    "短链总账 78,885 → 79,665、阅读地图 121,321 → 121,786、导航审计 76,433 → 77,399、"
    "对账页 7,256 → 7,329 | "
    "两支载荷与一支 runner 同一笔（`89c1336`），五文件一笔落库（`6f1dcac`）；"
    "建档 3,269（`581045b`）；站点正文未动，十六页合计仍 498,840 |"
)

b_final = "\n".join(BN[:last + 1] + [BROW392, BROW393] + BN[last + 1:])

a_out = len(a_new.encode())
b_out = len(b_final.encode())

assert a_new.count("| 392 |") == 1
assert a_new.count("| 393 |") == 1
assert a_new.count("三百五十六份") == 3  # 旧文两枚 + 新行引旧份数一枚
assert b_final.count("三百五十八份") == 1
assert b_final.count("| 392 | 2027-01-02") == 1
assert b_final.count("| 393 | 2027-01-02") == 1
assert b_final.endswith("的。外链为 30 天签名票据，到期需替换。</i></p>\n")

print("index-tail.md", a_old, "->", a_out, a_out - a_old)
print("rounds/README.md", b_old, "->", b_out, b_out - b_old)

assert a_out == 202640, a_out
assert b_out == 192497, b_out

if DRY:
    print("dry run, nothing written")
    sys.exit(0)

TAIL.write_text(a_new)
MAIN.write_text(b_final)
print("written")
