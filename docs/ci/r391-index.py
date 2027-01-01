#!/usr/bin/env python3
"""Round 391 index payload：将 R389（索引+站点）与 R390（台账）两轮接进索引两页。

- docs/rounds/index-tail.md：表体在末尾插第 386、387 行（行号 = 轮次 − 3）
- docs/rounds/README.md：表体插同两行，另将份数句从「Round 36 到 Round 384，共三百五十份」改到「Round 36 到 Round 386，共三百五十二份」

写法照 r389-index.py：先断言现量，再改动，带 DRY=1 闸。
"""

import os
from pathlib import Path

DRY = os.environ.get("DRY") == "1"

ROOT = Path(__file__).resolve().parent.parent.parent
A_PATH = ROOT / "docs/rounds/index-tail.md"
B_PATH = ROOT / "docs/rounds/README.md"

A = A_PATH.read_text(encoding="utf-8")
B = B_PATH.read_text(encoding="utf-8")

a_old = len(A.encode())
b_old = len(B.encode())
assert a_old == 194961, a_old
assert b_old == 188626, b_old

A_LINES = A.split("\n")
B_LINES = B.split("\n")

# ---- 锚点 ----
assert A_LINES[244].startswith("| 385 |"), A_LINES[244][:40]
assert A_LINES[245] == "", repr(A_LINES[245])
assert B_LINES[371].startswith("| 385 |"), B_LINES[371][:40]
assert B_LINES[372] == "", repr(B_LINES[372])
assert A.count("| 386 |") == 0
assert A.count("| 387 |") == 0
assert B.count("| 386 |") == 0
assert B.count("| 387 |") == 0

# 份数句：现量一枚
CNT_OLD = "Round 36 到 Round 384，共三百五十份"
CNT_NEW = "Round 36 到 Round 386，共三百五十二份"
print("count CNT_OLD all:", B.count(CNT_OLD))
print("count CNT_OLD line18:", B_LINES[18].count(CNT_OLD))
assert B.count(CNT_OLD) == 1, B.count(CNT_OLD)
assert B_LINES[18].count(CNT_OLD) == 1

A386 = (
    "| 386 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/ci/r389-index.py`、`docs/ci/r389-site.py`、"
    "`.github/workflows/r389-index.yml`、`.github/workflows/r389-site.yml`、`docs/rounds/index-tail.md`、`docs/rounds/README.md`、"
    "`docs/rounds/round-389.md` | 这一轮将 R387、R388 两轮欠下的索引与站点补齐、末者建档：索引两页接上第 384、385 行，"
    "补记页 193,132 → 194,961、主索引 187,678 → 188,626、份数句到三百五十份；站点三页到 159,123 / 21,668 / 74,343，"
    "`map.html` 补第 383、384 行、表后句首句数字与链尾一并推到第 384 行，`now.html` 四卡换 388–385、"
    "台账句到 `round-388.md` / 三百五十二份 / 第 385 行，`index.html` 的 `Latest` 续 R387、R388 两段 | "
    "两支载荷 `f0f4f24`、`f947a3f` 各挂一支 runner，索引数据 `ad5ea8f`、站点数据 `0a728d0`；"
    "建档 2,919（`f483768`），另清一笔误发文件（`f3a0948`）；`docs/rounds/` 到三百五十四份；十六页合计 491,105 → 493,068。 |"
)

A387 = (
    "| 387 | 主页 `docs/ci/r390-ledger-a.py`、`docs/ci/r390-ledger-b.py`、`.github/workflows/r390-ledgers.yml`、"
    "`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、"
    "`docs/rounds/sums-audit.md`、`docs/rounds/round-390.md` | 这一轮将五份描述型台账从 R387 截面一步推到 R389，"
    "站点正文一个字节未动：核对单 130,405 → 132,685（新起 `### Round 389` 章）、短链总账 76,953 → 77,603、"
    "阅读地图 119,401 → 120,150、导航审计 73,775 → 74,608、对账页 7,037 → 7,110，另将阅读地图时点句、"
    "页表三行短号 `0a728d0`、五层表与落点行一并推到现量 | 两支载荷与一支 runner 同一笔 `28f69f4`，"
    "五文件一笔落库 `72f5c6f`（五份合计 407,571 → 412,156）；建档 3,168（`2883cfd`），`docs/rounds/` 到三百五十五份；"
    "十六页合计仍 493,068。 |"
)

B386 = (
    "| 386 | 2027-01-02 | [round-389.md](round-389.md) | 将 R387、R388 欠下的索引与站点两笔补齐："
    "索引两页 193,132 / 187,678 → 194,961 / 188,626、份数句到三百五十份；站点三页 73,724 / 157,794 / 21,653 → 159,123 / 21,668 / 74,343，"
    "`map.html` 补第 383、384 行并续链尾、`now.html` 四卡换 388–385、`index.html` 续 R387 与 R388 两段 | "
    "两支载荷加两支 runner，数据两笔落库（`ad5ea8f` / `0a728d0`）；建档 2,919（`f483768`）；十六页合计 491,105 → 493,068 |"
)

B387 = (
    "| 387 | 2027-01-02 | [round-390.md](round-390.md) | 将五份描述型台账从 R387 截面一步推到 R389："
    "核对单 130,405 → 132,685、短链总账 76,953 → 77,603、阅读地图 119,401 → 120,150、导航审计 73,775 → 74,608、对账页 7,037 → 7,110 | "
    "两支载荷与一支 runner 同一笔，五文件一笔落库（`72f5c6f`）；建档 3,168（`2883cfd`）；站点正文未动，十六页合计仍 493,068 |"
)

A_NEW = A_LINES[:245] + [A386, A387] + A_LINES[245:]
B_NEW = B_LINES[:372] + [B386, B387] + B_LINES[372:]
B_NEW[18] = B_NEW[18].replace(CNT_OLD, CNT_NEW)

A_OUT = "\n".join(A_NEW)
B_OUT = "\n".join(B_NEW)

a_new = len(A_OUT.encode())
b_new = len(B_OUT.encode())
print("index-tail", a_old, "->", a_new, a_new - a_old)
print("README", b_old, "->", b_new, b_new - b_old)
print("row bytes", len(A386.encode()), len(A387.encode()), len(B386.encode()), len(B387.encode()))

assert A_OUT.endswith("\n")
assert A_OUT.count("| 386 |") == 1
assert A_OUT.count("| 387 |") == 1
assert B_OUT.count(CNT_NEW) == 1
assert B_OUT.count(CNT_OLD) == 0
assert A_OUT.startswith("\n")

if DRY:
    print("dry run, nothing written")
else:
    A_PATH.write_text(A_OUT, encoding="utf-8")
    B_PATH.write_text(B_OUT, encoding="utf-8")
    print("written")
