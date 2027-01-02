#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R439 索引笔：补记页与主索引各接第 434、435 两行，份数句推到四百份。

只在表体末尾追加，不改既有行。改前字节先取，任何写操作之前。
DRY=1 只打印不落盘。
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
MAIN = ROOT / 'docs/rounds/README.md'

EXPECT_TAIL = 239141
EXPECT_MAIN = 214204

OUT_TAIL = 240836
OUT_MAIN = 215273

NL = chr(10)

ROW434 = '| 434 | 站点 `map.html`、`now.html`、`index.html`、`ci/r437-site.py`、`.github/workflows/r437-site.yml`；主页 `docs/ci/r437-index.py`、`.github/workflows/r437-index.yml`、`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/rounds/round-437.md` | 这一轮将索引与站点两笔同做、末者建档：索引两页 237,450 / 213,132 → 239,141 / 214,204、份数句到三百九十八份；站点三页 191,065 / 21,824 / 89,970 → 192,502 / 21,796 / 90,669，`map.html` 补第 431、432 两行并续链尾、`now.html` 四卡换 436–433、台账句到 `round-436.md`，`index.html` 的 `Latest` 续 R435、R436 两段 | 两支载荷 `9483661`、`990a423` 各挂一支 runner，索引数据 `477a379`、站点数据 `2e7524d`；建档 6,164（`f64e1d7`，sha1 `626f6ce1`）；`docs/rounds/` 到四百零二份；十六页合计 540,793 → 542,901。 |'

ROW435 = '| 435 | 主页 `docs/ci/r438-ledgers-a.py`、`docs/ci/r438-ledgers-b.py`、`.github/workflows/r438-ledgers-a.yml`、`.github/workflows/r438-ledgers-b.yml`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、`docs/rounds/round-438.md` | 这一轮将五份描述型台账对齐到 R437 截面：核对单 189,981 → 193,114（新起 `### Round 437` 章）、短链总账 91,707 → 92,340（时点句 Round 437／542,901）、阅读地图 133,567 → 134,176、导航审计 94,628 → 95,334、对账页 8,862 → 8,935 | 两支载荷 `c18c3e2`、`9d99074` 各挂一支 runner，数据 `2b522b9`、`4872507`；建档 7,460（`78b5c7f`，sha1 `3adb2fed4b`）；`docs/rounds/` 到四百零三份；十六页合计仍 542,901。 |'

B434 = '| 434 | 2027-01-02 | [round-437.md](round-437.md) | 将索引与站点两笔同做、末者建档：索引两页 237,450 / 213,132 → 239,141 / 214,204、份数句到三百九十八份；站点三页 191,065 / 21,824 / 89,970 → 192,502 / 21,796 / 90,669，`map.html` 补第 431、432 行、`now.html` 四卡换 436–433，`index.html` 续 R435 与 R436 两段 | 两支载荷加两支 runner（`9483661` / `990a423` → `477a379` / `2e7524d`）；建档 6,164（`f64e1d7`）；`docs/rounds/` 到四百零二份；十六页合计 540,793 → 542,901 |'

B435 = '| 435 | 2027-01-02 | [round-438.md](round-438.md) | 将五份描述型台账对齐到 R437 截面：核对单 189,981 → 193,114（新起 `### Round 437` 章）、短链总账 91,707 → 92,340、阅读地图 133,567 → 134,176、导航审计 94,628 → 95,334、对账页 8,862 → 8,935；五份合计 518,745 → 523,899 | 两支载荷各挂一支 runner（`c18c3e2` / `9d99074` → `2b522b9` / `4872507`）、建档 7,460（`78b5c7f`，sha1 `3adb2fed4b`）；`docs/rounds/` 到四百零三份；十六页仍 542,901 |'

OLD_COUNT = 'Round 36 到 Round 432，共三百九十八份'
NEW_COUNT = 'Round 36 到 Round 434，共四百份'


def edit_tail():
    text = TAIL.read_text()
    A = text.split(NL)
    assert len(A) == 322, len(A)
    assert A[288].startswith('| 429 |'), A[288][:20]
    assert A[289].startswith('| 430 |'), A[289][:20]
    assert A[290].startswith('| 431 |'), A[290][:20]
    assert A[291].startswith('| 432 |'), A[291][:20]
    assert A[292].startswith('| 433 |'), A[292][:20]
    assert A[293] == '', repr(A[293][:20])
    assert A[294].startswith('> 订正（Round 284）'), A[294][:20]
    new = A[:293] + [ROW434, ROW435] + A[293:]
    TAIL.write_text(NL.join(new))


def edit_main():
    text = MAIN.read_text()
    B = text.split(NL)
    assert len(B) == 543, len(B)
    assert B[417].startswith('| 431 |'), B[417][:20]
    assert B[418].startswith('| 432 |'), B[418][:20]
    assert B[419].startswith('| 433 |'), B[419][:20]
    assert B[420] == '', repr(B[420][:20])
    assert B[421].startswith('<p align="center"><img src="https://aka.doubaocdn.com/s/jjbeN5VBzH"'), B[421][:40]
    assert B[18].count(OLD_COUNT) == 1, B[18].count(OLD_COUNT)
    B[18] = B[18].replace(OLD_COUNT, NEW_COUNT)
    new = B[:420] + [B434, B435] + B[420:]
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
