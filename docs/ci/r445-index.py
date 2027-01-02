#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R445 索引笔：补记页与主索引各接第 440、441 两行，份数句推到四百零六份。

只在表体末尾追加，不改既有行。改前字节先取，任何写操作之前。
DRY=1 只打印不落盘。
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
MAIN = ROOT / 'docs/rounds/README.md'

EXPECT_TAIL = 244281
EXPECT_MAIN = 217424

OUT_TAIL = 245991
OUT_MAIN = 218535

NL = chr(10)

ROW440 = '| 440 | 站点 `map.html`、`now.html`、`index.html`、`ci/r443-site.py`、`.github/workflows/r443-site.yml`；主页 `docs/ci/r443-index.py`、`.github/workflows/r443-index.yml`、`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/rounds/round-443.md` | 这一轮将索引与站点两笔同做、末者建档：索引两页 242,594 / 216,348 → 244,281 / 217,424、份数句到四百零四份；站点三页 195,367 / 21,765 / 92,067 → 196,802 / 21,768 / 92,766，`map.html` 补第 437、438 两行并续链尾、`now.html` 四卡换 442–439、台账句到 `round-442.md`，`index.html` 的 `Latest` 续 R441、R442 两段 | 两支载荷 `3802438`、`b2b0447` 各挂一支 runner，索引数据 `cdde548`、站点数据 `c4a194b`；建档 5,456（`7342c3c` 经 `00cac53` 订正）；`docs/rounds/` 到四百零八份；十六页合计 547,133 → 549,270。 |'

ROW441 = '| 441 | 主页 `docs/ci/r444-ledgers-a.py`、`docs/ci/r444-ledgers-b.py`、`.github/workflows/r444-ledgers-a.yml`、`.github/workflows/r444-ledgers-b.yml`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、`docs/rounds/round-444.md` | 这一轮将五份描述型台账对齐到 R443 截面：核对单 199,212 → 202,133（新起 `### Round 443` 章）、短链总账 93,648 → 94,334（时点句 Round 443／549,270）、阅读地图 135,353 → 135,929、导航审计 96,623 → 97,216、对账页 9,081 → 9,154 | 两支载荷 `7b07244`、`30ee8c4` 各挂一支 runner，数据 `ac489cc`、`86f66cf`；五份合计 533,917 → 538,766；建档 6,587（`08f30fb`）；`docs/rounds/` 到四百零九份；十六页合计仍 549,270。 |'

B440 = '| 440 | 2027-01-02 | [round-443.md](round-443.md) | 将索引与站点两笔同做、末者建档：索引两页 242,594 / 216,348 → 244,281 / 217,424、份数句到四百零四份；站点三页 195,367 / 21,765 / 92,067 → 196,802 / 21,768 / 92,766，`map.html` 补第 437、438 行、`now.html` 四卡换 442–439，`index.html` 续 R441 与 R442 两段 | 两支载荷加两支 runner（`3802438` / `b2b0447` → `cdde548` / `c4a194b`）；建档 5,456（`7342c3c` 经 `00cac53` 订正）；`docs/rounds/` 到四百零八份；十六页合计 547,133 → 549,270 |'

B441 = '| 441 | 2027-01-02 | [round-444.md](round-444.md) | 将五份描述型台账对齐到 R443 截面：核对单 199,212 → 202,133（新起 `### Round 443` 章）、短链总账 93,648 → 94,334（时点句 Round 443／549,270）、阅读地图 135,353 → 135,929、导航审计 96,623 → 97,216、对账页 9,081 → 9,154，五份合计 533,917 → 538,766 | 两支载荷各挂一支 runner（`7b07244` / `30ee8c4` → `ac489cc` / `86f66cf`）、建档 6,587（`08f30fb`）；`docs/rounds/` 到四百零九份；十六页仍 549,270 |'

OLD_COUNT = 'Round 36 到 Round 438，共四百零四份'
NEW_COUNT = 'Round 36 到 Round 440，共四百零六份'


def edit_tail():
    text = TAIL.read_text()
    A = text.split(NL)
    assert len(A) == 328, len(A)
    assert A[297].startswith('| 438 |'), A[297][:20]
    assert A[298].startswith('| 439 |'), A[298][:20]
    assert A[299] == '', repr(A[299][:20])
    assert A[300].startswith('> 订正（Round 284）'), A[300][:20]
    new = A[:299] + [ROW440, ROW441] + A[299:]
    TAIL.write_text(NL.join(new))


def edit_main():
    text = MAIN.read_text()
    B = text.split(NL)
    assert len(B) == 549, len(B)
    assert B[424].startswith('| 438 |'), B[424][:20]
    assert B[425].startswith('| 439 |'), B[425][:20]
    assert B[426] == '', repr(B[426][:20])
    assert B[18].count(OLD_COUNT) == 1, B[18].count(OLD_COUNT)
    B[18] = B[18].replace(OLD_COUNT, NEW_COUNT)
    new = B[:426] + [B440, B441] + B[426:]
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
