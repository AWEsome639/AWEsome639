#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R437 索引笔：补记页与主索引各接第 432、433 两行，份数句推到三百九十八份。

只在表体末尾追加，不改既有行。改前字节先取，任何写操作之前。
DRY=1 只打印不落盘。
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
MAIN = ROOT / 'docs/rounds/README.md'

EXPECT_TAIL = 237450
EXPECT_MAIN = 213132

OUT_TAIL = 239141
OUT_MAIN = 214204

NL = chr(10)

ROW432 = '| 432 | 站点 `map.html`、`now.html`、`index.html`、`ci/r435-site.py`、`.github/workflows/r435-site.yml`；主页 `docs/ci/r435-index.py`、`.github/workflows/r435-index.yml`、`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/rounds/round-435.md` | 这一轮将索引与站点两笔同做、末者建档：索引两页 235,716 / 212,025 → 237,450 / 213,132、份数句到三百九十六份；站点三页 189,600 / 21,793 / 89,243 → 191,065 / 21,824 / 89,970，`map.html` 补第 429、430 两行并续链尾、`now.html` 四卡换 434–431、台账句到 `round-434.md`，`index.html` 的 `Latest` 续 R433、R434 两段 | 两支载荷 `9380eed`、`17bedd7` 各挂一支 runner，索引数据 `93ed894`、站点数据 `149a4ab`；建档 6,969（`1cbbec6`，sha1 `8d26f99960`）；`docs/rounds/` 到四百份；十六页合计 538,570 → 540,793。 |'

ROW433 = '| 433 | 主页 `docs/ci/r436-ledgers-a.py`、`docs/ci/r436-ledgers-b.py`、`.github/workflows/r436-ledgers-a.yml`、`.github/workflows/r436-ledgers-b.yml`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、`docs/rounds/round-436.md` | 这一轮将五份描述型台账对齐到 R435 截面：核对单 186,938 → 189,981（新起 `### Round 435` 章）、短链总账 91,092 → 91,707（时点句 Round 435／540,793）、阅读地图 132,971 → 133,567、导航审计 93,943 → 94,628、对账页 8,789 → 8,862 | 两支载荷 `4803712`、`4e54338` 各挂一支 runner，数据 `9713065`、`440d8b9`；建档 6,432（`3c8cf69`，sha1 `66473b0065`）；`docs/rounds/` 到四百零一份；十六页合计仍 540,793。 |'

B432 = '| 432 | 2027-01-02 | [round-435.md](round-435.md) | 将索引与站点两笔同做、末者建档：索引两页 235,716 / 212,025 → 237,450 / 213,132、份数句到三百九十六份；站点三页 189,600 / 21,793 / 89,243 → 191,065 / 21,824 / 89,970，`map.html` 补第 429、430 行、`now.html` 四卡换 434–431，`index.html` 续 R433 与 R434 两段 | 两支载荷加两支 runner（`9380eed` / `17bedd7` → `93ed894` / `149a4ab`）；建档 6,969（`1cbbec6`）；`docs/rounds/` 到四百份；十六页合计 538,570 → 540,793 |'

B433 = '| 433 | 2027-01-02 | [round-436.md](round-436.md) | 将五份描述型台账对齐到 R435 截面：核对单 186,938 → 189,981（新起 `### Round 435` 章）、短链总账 91,092 → 91,707、阅读地图 132,971 → 133,567、导航审计 93,943 → 94,628、对账页 8,789 → 8,862；五份合计 513,733 → 518,745 | 两支载荷各挂一支 runner（`4803712` / `4e54338` → `9713065` / `440d8b9`）、建档 6,432（`3c8cf69`，sha1 `66473b0065`）；`docs/rounds/` 到四百零一份；十六页仍 540,793 |'

OLD_COUNT = 'Round 36 到 Round 430，共三百九十六份'
NEW_COUNT = 'Round 36 到 Round 432，共三百九十八份'


def edit_tail():
    text = TAIL.read_text()
    A = text.split(NL)
    assert len(A) == 320, len(A)
    assert A[286].startswith('| 427 |'), A[286][:20]
    assert A[287].startswith('| 428 |'), A[287][:20]
    assert A[288].startswith('| 429 |'), A[288][:20]
    assert A[289].startswith('| 430 |'), A[289][:20]
    assert A[290].startswith('| 431 |'), A[290][:20]
    assert A[291] == '', repr(A[291][:20])
    assert A[292].startswith('> 订正（Round 284）'), A[292][:20]
    new = A[:291] + [ROW432, ROW433] + A[291:]
    TAIL.write_text(NL.join(new))


def edit_main():
    text = MAIN.read_text()
    B = text.split(NL)
    assert len(B) == 541, len(B)
    assert B[413].startswith('| 427 |'), B[413][:20]
    assert B[414].startswith('| 428 |'), B[414][:20]
    assert B[415].startswith('| 429 |'), B[415][:20]
    assert B[416].startswith('| 430 |'), B[416][:20]
    assert B[417].startswith('| 431 |'), B[417][:20]
    assert B[418] == '', repr(B[418][:20])
    assert B[419].startswith('<p align="center"><img src="https://aka.doubaocdn.com/s/jjbeN5VBzH"'), B[419][:40]
    assert B[18].count(OLD_COUNT) == 1, B[18].count(OLD_COUNT)
    B[18] = B[18].replace(OLD_COUNT, NEW_COUNT)
    new = B[:418] + [B432, B433] + B[418:]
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
