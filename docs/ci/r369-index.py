#!/usr/bin/env python3
"""Round 369, index half: two rows (364 for R367, 365 for R368) into both index pages."""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
MAIN = ROOT / 'docs/rounds/README.md'

ROW364 = (
    '| 364 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 '
    '`docs/ci/r367-index.py`、`docs/ci/r367-site.py`、`.github/workflows/r367-index.yml`、'
    '`.github/workflows/r367-site.yml`、`docs/rounds/index-tail.md`、`docs/rounds/README.md`、'
    '`docs/rounds/round-367.md` | '
    '这一轮将 R366 之后欠下的索引与站点两笔补上、末者建档：索引两页接上第 363 行，'
    '补记页 173,520 → 174,923、主索引 177,624 → 178,221，份数句到三百二十八份；'
    '站点三页一笔到 149,165 / 21,785 / 67,554，`map.html` 补第 363 行、两段表后句一起推到 363 与 362，'
    '`now.html` 四卡换 366–363、台账句到 `round-366.md` / 三百三十一份 / 二百一十一条 / 174,923 字节 / 第 363 行，'
    '`index.html` 的 `Latest` 续 R366 一段；两支载荷 `2f5a118`、`072b54b` 各挂一支 runner，'
    '数据两笔落库 `801043d`、`0df2e3e`；建档 2,761（`70fccc3`，R368 订正为 3,039）。'
    '十六页合计 475,250 → 476,438。 |'
)

ROW365 = (
    '| 365 | 主页 `docs/ci/r368-ledger-a.py`、`docs/ci/r368-ledger-b.py`、'
    '`.github/workflows/r368-ledgers.yml`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、'
    '`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、'
    '`docs/rounds/round-368.md`；另订正 `docs/rounds/round-367.md` | '
    '这一轮只将五份描述型台账推到 R367 现量，站点正文一个字节未动：核对单 114,154 → 115,262、'
    '短链总账 69,736 → 70,317、阅读地图 112,134 → 112,694、导航审计 66,129 → 66,542、'
    '对账页 6,234 → 6,307；两支载荷 `975f36c` 加一支 runner `ed43bec`，五文件一笔落库 `7d59641`。'
    '另订正 `round-367.md` 两处从总账倒推的尺寸（`7308830`，2,761 → 3,039），末者建档 3,082（`c106a061`），'
    '`docs/rounds/` 到三百三十三份。三处坑：导航审计里三页字节各住两枚、全页替换会改到历史段，'
    '须按行号定点改；DRY 也会写文件，断言中断后须 `git checkout --` 复位；台账字节须 `stat` 现量。 |'
)

M364 = (
    '| 364 | 2027-01-02 | [round-367.md](round-367.md) | '
    '补上 R366 之后欠下的索引与站点两笔：索引两页 173,520 / 177,624 → 174,923 / 178,221、'
    '份数句到三百二十八份；站点三页 148,259 / 21,884 / 67,173 → 149,165 / 21,785 / 67,554，'
    '`map.html` 补第 363 行 | '
    '两支载荷加两支 runner，数据两笔落库（`801043d` / `0df2e3e`）；建档 2,761（`70fccc3`，'
    'R368 订正为 3,039）；十六页合计 475,250 → 476,438 |'
)

M365 = (
    '| 365 | 2027-01-02 | [round-368.md](round-368.md) | '
    '将五份描述型台账一次推到 R367 现量：核对单 114,154 → 115,262、短链总账 69,736 → 70,317、'
    '阅读地图 112,134 → 112,694、导航审计 66,129 → 66,542、对账页 6,234 → 6,307 | '
    '两支载荷加一支 runner，五文件一笔落库（`7d59641`）；另订正 R367 建档两处估数（`7308830`），'
    '建档 3,082（`c106a061`） |'
)

OLD_COUNT = 'Round 36 到 Round 362，共三百二十八份'
NEW_COUNT = 'Round 36 到 Round 364，共三百三十份'


def main():
    T = TAIL.read_text()
    assert T.count('| 364 |') == 0, 'tail already has row 364'
    assert T.count('| 365 |') == 0, 'tail already has row 365'
    L = T.split('\n')
    assert L[222].startswith('| 363 | '), L[222][:40]
    assert L[223] == '', 'blank line after row 363 expected'
    L.insert(223, ROW365)
    L.insert(223, ROW364)
    assert L[222].startswith('| 363 | ') and L[223].startswith('| 364 | ') and L[224].startswith('| 365 | ')
    assert L[225] == ''
    new_tail = '\n'.join(L)
    assert new_tail.count('| 364 |') == 1 and new_tail.count('| 365 |') == 1
    if os.environ.get('DRY'):
        print('DRY tail', len(T.encode()), '->', len(new_tail.encode()))
    else:
        TAIL.write_text(new_tail)

    M = MAIN.read_text()
    assert M.count('| 364 |') == 0, 'main already has row 364'
    assert M.count('| 365 |') == 0, 'main already has row 365'
    assert M.count(OLD_COUNT) == 1, M.count(OLD_COUNT)
    N = M.split('\n')
    assert N[349].startswith('| 363 | '), N[349][:40]
    N.insert(350, M365)
    N.insert(350, M364)
    assert N[349].startswith('| 363 | ') and N[350].startswith('| 364 | ') and N[351].startswith('| 365 | ')
    assert N[352] == '', 'blank line after row 365 expected'
    new_main = '\n'.join(N).replace(OLD_COUNT, NEW_COUNT)
    assert new_main.count(NEW_COUNT) == 1, new_main.count(NEW_COUNT)
    assert new_main.count(OLD_COUNT) == 0
    assert new_main.count('| 364 |') == 1 and new_main.count('| 365 |') == 1
    if os.environ.get('DRY'):
        print('DRY main', len(M.encode()), '->', len(new_main.encode()))
        print('DRY row364', len(ROW364.encode()), 'row365', len(ROW365.encode()))
        sys.exit(0)
    MAIN.write_text(new_main)


main()
