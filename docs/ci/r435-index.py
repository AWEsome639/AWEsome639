#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R435 索引笔：补记页与主索引各接第 430、431 两行，份数句推到三百九十六份。

只在表体末尾追加，不改既有行。改前字节先取，任何写操作之前。
DRY=1 只打印不落盘。
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
MAIN = ROOT / 'docs/rounds/README.md'

EXPECT_TAIL = 235716
EXPECT_MAIN = 212025

OUT_TAIL = 237450
OUT_MAIN = 213132

NL = chr(10)

ROW430 = (
    '| 430 | 站点 `map.html`、`now.html`、`index.html`、`ci/r433-site.py`、'
    '`.github/workflows/r433-site.yml`；主页 `docs/ci/r433-index.py`、'
    '`.github/workflows/r433-index.yml`、`docs/rounds/index-tail.md`、'
    '`docs/rounds/README.md`、`docs/rounds/round-433.md` | '
    '这一轮将 R431、R432 两轮欠下的索引与站点两笔补齐、末者建档：索引两页 233,745 / 210,840 → '
    '235,716 / 212,025、份数句到三百九十四份；站点三页 188,026 / 21,806 / 88,516 → '
    '189,600 / 21,793 / 89,243，`map.html` 补第 429、430 两行并续链尾、`now.html` 四卡换 432–429、'
    '台账句到 `round-432.md`，`index.html` 的 `Latest` 续 R431、R432 两段 | '
    '两支载荷 `62c2685`、`00d5c1d` 各挂一支 runner，索引数据 `72fe243`、站点数据 `509d0cb`；'
    '建档 7,004（`0927523`，sha1 `8362d0b774`）；`docs/rounds/` 到三百九十八份；'
    '十六页合计 536,282 → 538,570。 |'
)

ROW431 = (
    '| 431 | 主页 `docs/ci/r434-ledgers-a.py`、`docs/ci/r434-ledgers-b.py`、'
    '`.github/workflows/r434-ledgers-a.yml`、`.github/workflows/r434-ledgers-b.yml`、'
    '`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、'
    '`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、`docs/rounds/round-434.md` | '
    '这一轮将五份描述型台账对齐到 R433 截面：核对单 183,694 → 186,938（新起 `### Round 433` 章）、'
    '短链总账 90,456 → 91,092（时点句 Round 433／538,570）、阅读地图 132,389 → 132,971、'
    '导航审计 93,255 → 93,943、对账页 8,716 → 8,789 | '
    '两支载荷 `59a2fd7`、`80186d8` 各自挂一支 runner，数据 `ed1a1b7`、`32cf6ee`；'
    '建档 6,924（`e5150e0`，sha1 `55d228b3af`）；`docs/rounds/` 到三百九十九份；'
    '十六页合计仍 538,570。 |'
)

B430 = (
    '| 430 | 2027-01-02 | [round-433.md](round-433.md) | '
    '将 R431、R432 两轮欠下的索引与站点两笔补齐、末者建档：索引两页 233,745 / 210,840 → '
    '235,716 / 212,025、份数句到三百九十四份；站点三页 188,026 / 21,806 / 88,516 → '
    '189,600 / 21,793 / 89,243，`map.html` 补第 429、430 行、`now.html` 四卡换 432–429，'
    '`index.html` 续 R431 与 R432 两段 | '
    '两支载荷加两支 runner，数据两笔落库（`72fe243` / `509d0cb`）；建档 7,004（`0927523`）；'
    '`docs/rounds/` 到三百九十八份；十六页合计 536,282 → 538,570 |'
)

B431 = (
    '| 431 | 2027-01-02 | [round-434.md](round-434.md) | '
    '将五份描述型台账对齐到 R433 截面：核对单 183,694 → 186,938（新起 `### Round 433` 章）、'
    '短链总账 90,456 → 91,092、阅读地图 132,389 → 132,971、导航审计 93,255 → 93,943、'
    '对账页 8,716 → 8,789；五份合计 508,510 → 513,733 | '
    '两支载荷各挂一支 runner（`59a2fd7` / `80186d8` → `ed1a1b7` / `32cf6ee`）、'
    '建档 6,924（`e5150e0`，sha1 `55d228b3af`）；`docs/rounds/` 到三百九十九份；十六页仍 538,570 |'
)

OLD_COUNT = 'Round 36 到 Round 428，共三百九十四份'
NEW_COUNT = 'Round 36 到 Round 430，共三百九十六份'


def edit_tail():
    text = TAIL.read_text()
    A = text.split(NL)
    assert len(A) == 318, len(A)
    assert A[284].startswith('| 425 |'), A[284][:20]
    assert A[285].startswith('| 426 |'), A[285][:20]
    assert A[286].startswith('| 427 |'), A[286][:20]
    assert A[287].startswith('| 428 |'), A[287][:20]
    assert A[288].startswith('| 429 |'), A[288][:20]
    assert A[289] == '', repr(A[289][:20])
    assert A[290].startswith('> 订正（Round 284）'), A[290][:20]
    new = A[:289] + [ROW430, ROW431] + A[289:]
    TAIL.write_text(NL.join(new))


def edit_main():
    text = MAIN.read_text()
    B = text.split(NL)
    assert len(B) == 539, len(B)
    assert B[411].startswith('| 425 |'), B[411][:20]
    assert B[412].startswith('| 426 |'), B[412][:20]
    assert B[413].startswith('| 427 |'), B[413][:20]
    assert B[414].startswith('| 428 |'), B[414][:20]
    assert B[415].startswith('| 429 |'), B[415][:20]
    assert B[416] == '', repr(B[416][:20])
    assert B[417].startswith('<p align="center"><img src="https://aka.doubaocdn.com/s/jjbeN5VBzH"'), B[417][:40]
    assert B[18].count(OLD_COUNT) == 1, B[18].count(OLD_COUNT)
    B[18] = B[18].replace(OLD_COUNT, NEW_COUNT)
    new = B[:416] + [B430, B431] + B[416:]
    MAIN.write_text(NL.join(new))


def main():
    dry = os.environ.get('DRY') == '1'
    t0 = len(TAIL.read_bytes())
    m0 = len(MAIN.read_bytes())
    print('in tail/main', t0, m0)
    assert t0 == EXPECT_TAIL, (t0, EXPECT_TAIL)
    assert m0 == EXPECT_MAIN, (m0, EXPECT_MAIN)
    edit_tail()
    edit_main()
    t1 = len(TAIL.read_bytes())
    m1 = len(MAIN.read_bytes())
    print('out tail/main', t1, m1)
    print('delta', t1 - t0, m1 - m0)
    if dry:
        return
    assert t1 == OUT_TAIL, (t1, OUT_TAIL)
    assert m1 == OUT_MAIN, (m1, OUT_MAIN)
    print('ok tail/main', t1, m1)


if __name__ == '__main__':
    main()
