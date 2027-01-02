#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R441 索引笔：补记页与主索引各接第 436、437 两行，份数句推到四百零二份。

只在表体末尾追加，不改既有行。改前字节先取，任何写操作之前。
DRY=1 只打印不落盘。
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
MAIN = ROOT / 'docs/rounds/README.md'

EXPECT_TAIL = 240836
EXPECT_MAIN = 215273

OUT_TAIL = 242594
OUT_MAIN = 216348

NL = chr(10)

ROW436 = '| 436 | 站点 `map.html`、`now.html`、`index.html`、`ci/r439-site.py`、`.github/workflows/r439-site.yml`；主页 `docs/ci/r439-index.py`、`.github/workflows/r439-index.yml`、`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/rounds/round-439.md` | 这一轮将索引与站点两笔同做、末者建档：索引两页 239,141 / 214,204 → 240,836 / 215,273、份数句到四百份；站点三页 192,502 / 21,796 / 90,669 → 193,939 / 21,765 / 91,368，`map.html` 补第 433、434 两行并续链尾、`now.html` 四卡换 438–435、台账句到 `round-438.md`，`index.html` 的 `Latest` 续 R437、R438 两段 | 两支载荷 `5afd286`、`e1a5f0b` 各挂一支 runner，索引数据 `0f4428c`、站点数据 `d1619a8`；建档 6,156（`79f004c`）；`docs/rounds/` 到四百零四份；十六页合计 542,901 → 545,006。 |'

ROW437 = '| 437 | 主页 `docs/ci/r440-ledgers-a.py`、`docs/ci/r440-ledgers-b.py`、`.github/workflows/r440-ledgers-a.yml`、`.github/workflows/r440-ledgers-b.yml`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、`docs/rounds/round-440.md` | 这一轮将五份描述型台账对齐到 R439 截面：核对单 193,114 → 196,395（新起 `### Round 439` 章）、短链总账 92,340 → 92,968（时点句 Round 439／545,006）、阅读地图 134,176 → 134,770、导航审计 95,334 → 96,035、对账页 8,935 → 9,008 | 两支载荷 `58370b4`、`84da39c` 各挂一支 runner（前一支首次 `0080e5f` 把内容写成占位串、runner 未触发，随即订正），数据 `3ea1e22`、`1d69e0c`；建档 6,361（`9aa6f5a`，sha1 `b6f6993b3c`）；`docs/rounds/` 到四百零五份；十六页合计仍 545,006。 |'

B436 = '| 436 | 2027-01-02 | [round-439.md](round-439.md) | 将索引与站点两笔同做、末者建档：索引两页 239,141 / 214,204 → 240,836 / 215,273、份数句到四百份；站点三页 192,502 / 21,796 / 90,669 → 193,939 / 21,765 / 91,368，`map.html` 补第 433、434 行、`now.html` 四卡换 438–435，`index.html` 续 R437 与 R438 两段 | 两支载荷加两支 runner（`5afd286` / `e1a5f0b` → `0f4428c` / `d1619a8`）；建档 6,156（`79f004c`）；`docs/rounds/` 到四百零四份；十六页合计 542,901 → 545,006 |'

B437 = '| 437 | 2027-01-02 | [round-440.md](round-440.md) | 将五份描述型台账对齐到 R439 截面：核对单 193,114 → 196,395（新起 `### Round 439` 章）、短链总账 92,340 → 92,968、阅读地图 134,176 → 134,770、导航审计 95,334 → 96,035、对账页 8,935 → 9,008；五份合计 523,899 → 529,176 | 两支载荷各挂一支 runner（`58370b4` / `84da39c` → `3ea1e22` / `1d69e0c`）、建档 6,361（`9aa6f5a`，sha1 `b6f6993b3c`）；`docs/rounds/` 到四百零五份；十六页仍 545,006 |'

OLD_COUNT = 'Round 36 到 Round 434，共四百份'
NEW_COUNT = 'Round 36 到 Round 436，共四百零二份'


def edit_tail():
    text = TAIL.read_text()
    A = text.split(NL)
    assert len(A) == 324, len(A)
    assert A[292].startswith('| 433 |'), A[292][:20]
    assert A[293].startswith('| 434 |'), A[293][:20]
    assert A[294].startswith('| 435 |'), A[294][:20]
    assert A[295] == '', repr(A[295][:20])
    assert A[296].startswith('> 订正（Round 284）'), A[296][:20]
    new = A[:295] + [ROW436, ROW437] + A[295:]
    TAIL.write_text(NL.join(new))


def edit_main():
    text = MAIN.read_text()
    B = text.split(NL)
    assert len(B) == 545, len(B)
    assert B[419].startswith('| 433 |'), B[419][:20]
    assert B[420].startswith('| 434 |'), B[420][:20]
    assert B[421].startswith('| 435 |'), B[421][:20]
    assert B[422] == '', repr(B[422][:20])
    assert B[423].startswith('<p align="center"><img src="https://aka.doubaocdn.com/s/jjbeN5VBzH"'), B[423][:40]
    assert B[18].count(OLD_COUNT) == 1, B[18].count(OLD_COUNT)
    B[18] = B[18].replace(OLD_COUNT, NEW_COUNT)
    new = B[:422] + [B436, B437] + B[422:]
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
