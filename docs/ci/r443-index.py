#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R443 索引笔：补记页与主索引各接第 438、439 两行，份数句推到四百零四份。

只在表体末尾追加，不改既有行。改前字节先取，任何写操作之前。
DRY=1 只打印不落盘。
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
MAIN = ROOT / 'docs/rounds/README.md'

EXPECT_TAIL = 242594
EXPECT_MAIN = 216348

OUT_TAIL = 244281
OUT_MAIN = 217424

NL = chr(10)

ROW438 = '| 438 | 站点 `map.html`、`now.html`、`index.html`、`ci/r441-site.py`、`.github/workflows/r441-site.yml`；主页 `docs/ci/r441-index.py`、`.github/workflows/r441-index.yml`、`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/rounds/round-441.md` | 这一轮将索引与站点两笔同做、末者建档：索引两页 240,836 / 215,273 → 242,594 / 216,348、份数句到四百零二份；站点三页 193,939 / 21,765 / 91,368 → 195,367 / 21,765 / 92,067，`map.html` 补第 435、436 两行并续链尾、`now.html` 四卡换 440–437、台账句到 `round-440.md`，`index.html` 的 `Latest` 续 R439、R440 两段 | 两支载荷 `96fb638`、`394dc3a` 各挂一支 runner，索引数据 `de7a442`、站点数据 `c85f8be`；建档 5,838（`73439ca`）；`docs/rounds/` 到四百零六份；十六页合计 545,006 → 547,133。 |'

ROW439 = '| 439 | 主页 `docs/ci/r442-ledgers-a.py`、`docs/ci/r442-ledgers-b.py`、`.github/workflows/r442-ledgers-a.yml`、`.github/workflows/r442-ledgers-b.yml`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、`docs/rounds/round-442.md` | 这一轮将五份描述型台账对齐到 R441 截面：核对单 196,395 → 199,212（新起 `### Round 441` 章）、短链总账 92,968 → 93,648（时点句 Round 441／547,133）、阅读地图 134,770 → 135,353、导航审计 96,035 → 96,623、对账页 9,008 → 9,081 | 两支载荷 `ec4efad`、`b9679b2` 各挂一支 runner，数据 `3ae51e5`、`f99d331`；建档 5,977 经订正到 5,923（`9bf8524` → `fee035d`）；`docs/rounds/` 到四百零七份；十六页合计仍 547,133。 |'

B438 = '| 438 | 2027-01-02 | [round-441.md](round-441.md) | 将索引与站点两笔同做、末者建档：索引两页 240,836 / 215,273 → 242,594 / 216,348、份数句到四百零二份；站点三页 193,939 / 21,765 / 91,368 → 195,367 / 21,765 / 92,067，`map.html` 补第 435、436 行、`now.html` 四卡换 440–437，`index.html` 续 R439 与 R440 两段 | 两支载荷加两支 runner（`96fb638` / `394dc3a` → `de7a442` / `c85f8be`）；建档 5,838（`73439ca`）；`docs/rounds/` 到四百零六份；十六页合计 545,006 → 547,133 |'

B439 = '| 439 | 2027-01-02 | [round-442.md](round-442.md) | 将五份描述型台账对齐到 R441 截面：核对单 196,395 → 199,212（新起 `### Round 441` 章）、短链总账 92,968 → 93,648、阅读地图 134,770 → 135,353、导航审计 96,035 → 96,623、对账页 9,008 → 9,081；五份合计 529,176 → 533,917 | 两支载荷各挂一支 runner（`ec4efad` / `b9679b2` → `3ae51e5` / `f99d331`）、建档 5,923（`9bf8524` 经 `fee035d` 订正）；`docs/rounds/` 到四百零七份；十六页仍 547,133 |'

OLD_COUNT = 'Round 36 到 Round 436，共四百零二份'
NEW_COUNT = 'Round 36 到 Round 438，共四百零四份'


def edit_tail():
    text = TAIL.read_text()
    A = text.split(NL)
    assert len(A) == 326, len(A)
    assert A[295].startswith('| 436 |'), A[295][:20]
    assert A[296].startswith('| 437 |'), A[296][:20]
    assert A[297] == '', repr(A[297][:20])
    assert A[298].startswith('> 订正（Round 284）'), A[298][:20]
    new = A[:297] + [ROW438, ROW439] + A[297:]
    TAIL.write_text(NL.join(new))


def edit_main():
    text = MAIN.read_text()
    B = text.split(NL)
    assert len(B) == 547, len(B)
    assert B[421].startswith('| 435 |'), B[421][:20]
    assert B[422].startswith('| 436 |'), B[422][:20]
    assert B[423].startswith('| 437 |'), B[423][:20]
    assert B[424] == '', repr(B[424][:20])
    assert B[18].count(OLD_COUNT) == 1, B[18].count(OLD_COUNT)
    B[18] = B[18].replace(OLD_COUNT, NEW_COUNT)
    new = B[:424] + [B438, B439] + B[424:]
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
    if OUT_TAIL:
        assert t1 == OUT_TAIL, (t1, OUT_TAIL)
    if OUT_MAIN:
        assert m1 == OUT_MAIN, (m1, OUT_MAIN)
    print('ok tail/main', t1, m1)


if __name__ == '__main__':
    main()
