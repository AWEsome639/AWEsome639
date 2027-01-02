#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R433 索引笔：补记页与主索引各接第 428、429 两行，份数句推到三百九十四份。

只在表体末尾追加，不改既有行。改前字节先取，任何写操作之前。
DRY=1 只打印不落盘。
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
MAIN = ROOT / 'docs/rounds/README.md'

EXPECT_TAIL = 233745
EXPECT_MAIN = 210840

OUT_TAIL = 235716
OUT_MAIN = 212025

NL = chr(10)

ROW428 = (
    '| 428 | 站点 `map.html`、`now.html`、`index.html`、`ci/r431-site.py`、`ci/r431b-site.py`、'
    '`.github/workflows/r431-site.yml`、`.github/workflows/r431b-site.yml`；主页 `docs/ci/r431-index.py`、'
    '`.github/workflows/r431-index.yml`、`docs/rounds/index-tail.md`、`docs/rounds/README.md`、'
    '`docs/rounds/round-431.md` | '
    '这一轮将 R429、R430 两轮欠下的索引与站点两笔补齐、末者建档：索引两页 232,091 / 209,691 → '
    '233,745 / 210,840、份数句到三百九十二份；站点三页 186,634 / 21,827 / 87,812 → '
    '188,026 / 21,806 / 88,516，`map.html` 补第 425、426 两行并续链尾、`now.html` 四卡换 430–427、'
    '台账句到 `round-430.md`，`index.html` 的 `Latest` 续 R429、R430 两段；'
    '`now.html` 台账句手写多一枚「百」，订正载荷 `b0bc183` 拉回 21,806 | '
    '两支载荷 `80382bc`、`a7ee8c5` 各挂一支 runner，索引数据 `77b02d5`、站点数据 `6aa95b3`；'
    '订正 `b0bc183` → `f59ea1d`；建档 9,382（`1d89e1d`）后订正到 9,509（`84f5ee7`、`08edb61`），'
    '`docs/rounds/` 到三百九十六份；十六页合计 534,207 → 536,282。 |'
)

ROW429 = (
    '| 429 | 主页 `docs/ci/r432-ledgers-a.py`、`docs/ci/r432-ledgers-b.py`、'
    '`.github/workflows/r432-ledgers-a.yml`、`.github/workflows/r432-ledgers-b.yml`、'
    '`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、'
    '`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、`docs/rounds/round-432.md` | '
    '这一轮将五份描述型台账对齐到 R431 截面：核对单 180,034 → 183,694（新起 `### Round 431` 章）、'
    '短链总账 89,825 → 90,456（时点句 Round 431／536,282）、阅读地图 131,748 → 132,389、'
    '导航审计 92,571 → 93,255、对账页 8,643 → 8,716；五份合计 502,821 → 508,510 | '
    '两支载荷 `14fb987`、`3677977` 各自挂一支 runner，数据 `406b17c`、`a46b649`；'
    '建档 9,742（`543e2fd`，sha1 `b5647e8f01`）；`docs/rounds/` 到三百九十七份；'
    '十六页合计仍 536,282。 |'
)

B428 = (
    '| 428 | 2027-01-02 | [round-431.md](round-431.md) | '
    '将 R429、R430 两轮欠下的索引与站点两笔补齐、末者建档：索引两页 232,091 / 209,691 → '
    '233,745 / 210,840、份数句到三百九十二份；站点三页 186,634 / 21,827 / 87,812 → '
    '188,026 / 21,806 / 88,516，`map.html` 补第 425、426 行、`now.html` 四卡换 430–427，'
    '`index.html` 续 R429 与 R430 两段；`now.html` 台账句多一枚「百」经订正笔拉回 | '
    '两支载荷加两支 runner，数据两笔落库（`77b02d5` / `6aa95b3`），订正 `f59ea1d`；'
    '建档 9,509（`84f5ee7`），`docs/rounds/` 到三百九十六份；十六页合计 534,207 → 536,282 |'
)

B429 = (
    '| 429 | 2027-01-02 | [round-432.md](round-432.md) | '
    '将五份描述型台账对齐到 R431 截面：核对单 180,034 → 183,694（新起 `### Round 431` 章）、'
    '短链总账 89,825 → 90,456、阅读地图 131,748 → 132,389、导航审计 92,571 → 93,255、'
    '对账页 8,643 → 8,716；五份合计 502,821 → 508,510 | '
    '两支载荷各挂一支 runner（`14fb987` / `3677977` → `406b17c` / `a46b649`）、'
    '建档 9,742（`543e2fd`，sha1 `b5647e8f01`）；`docs/rounds/` 到三百九十七份；十六页仍 536,282 |'
)

OLD_COUNT = 'Round 36 到 Round 426，共三百九十二份'
NEW_COUNT = 'Round 36 到 Round 428，共三百九十四份'


def edit_tail():
    text = TAIL.read_text()
    A = text.split(NL)
    assert len(A) == 316, len(A)
    assert A[283].startswith('| 424 |'), A[283][:20]
    assert A[284].startswith('| 425 |'), A[284][:20]
    assert A[285].startswith('| 426 |'), A[285][:20]
    assert A[286].startswith('| 427 |'), A[286][:20]
    assert A[287] == '', repr(A[287][:20])
    assert A[288].startswith('> 订正（Round 284）'), A[288][:20]
    new = A[:287] + [ROW428, ROW429] + A[287:]
    TAIL.write_text(NL.join(new))


def edit_main():
    text = MAIN.read_text()
    B = text.split(NL)
    assert len(B) == 537, len(B)
    assert B[410].startswith('| 424 |'), B[410][:20]
    assert B[411].startswith('| 425 |'), B[411][:20]
    assert B[412].startswith('| 426 |'), B[412][:20]
    assert B[413].startswith('| 427 |'), B[413][:20]
    assert B[414] == '', repr(B[414][:20])
    assert B[415].startswith('<p align="center"><img src="https://aka.doubaocdn.com/s/jjbeN5VBzH"'), B[415][:40]
    assert B[18].count(OLD_COUNT) == 1, B[18].count(OLD_COUNT)
    B[18] = B[18].replace(OLD_COUNT, NEW_COUNT)
    new = B[:414] + [B428, B429] + B[414:]
    MAIN.write_text(NL.join(new))


def main():
    dry = os.environ.get('DRY') == '1'
    t0 = len(TAIL.read_bytes())
    m0 = len(MAIN.read_bytes())
    print('in tail/main', t0, m0)
    assert t0 == EXPECT_TAIL, (t0, EXPECT_TAIL)
    assert m0 == EXPECT_MAIN, (m0, EXPECT_MAIN)
    if dry:
        edit_tail()
        edit_main()
        t1 = len(TAIL.read_bytes())
        m1 = len(MAIN.read_bytes())
        print('out tail/main', t1, m1)
        print('delta', t1 - t0, m1 - m0)
        return
    edit_tail()
    edit_main()
    t1 = len(TAIL.read_bytes())
    m1 = len(MAIN.read_bytes())
    assert t1 == OUT_TAIL, (t1, OUT_TAIL)
    assert m1 == OUT_MAIN, (m1, OUT_MAIN)
    print('ok tail/main', t1, m1)


if __name__ == '__main__':
    main()
