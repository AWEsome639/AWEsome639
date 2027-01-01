#!/usr/bin/env python3
"""Round 379：把 R377、R378 两行接上补记页与主索引，份数句推到三百四十份。"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
IT = ROOT / 'docs/rounds/index-tail.md'
RD = ROOT / 'docs/rounds/README.md'
DRY = os.environ.get('DRY') == '1'

ROW374 = ("| 374 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/ci/r377-index.py`、"
          "`docs/ci/r377-site.py`、`.github/workflows/r377-index.yml`、`.github/workflows/r377-site.yml`、"
          "`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/rounds/round-377.md` | "
          "这一轮将 R376 之后欠下的索引与站点两笔补齐、末者建档：索引两页接上第 372、373 行，"
          "补记页 182,226 → 183,922、主索引 181,869 → 182,808、份数句到三百三十八份；"
          "站点三页到 151,198 / 21,536 / 70,607，`map.html` 补第 371、372 行、表后句推到第 372 行并将两段并成一段，"
          "`now.html` 四卡换 376–373、台账句到 `round-376.md` / 三百四十份 / 第 373 行，"
          "`index.html` 的 `Latest` 续 R375、R376 两段 | "
          "两支载荷 `8965b08`、`9d2b418` 各挂一支 runner `afa9fb5`、`224ec38`，"
          "索引数据 `5f6217f`、站点数据 `853a365`；建档 3,257（`b62eed5`）；"
          "十六页合计 483,125 → 481,275（并段去重 −3,733，抵过链尾新增之后净落 1,850）。 |")

ROW375 = ("| 375 | 主页 `docs/ci/r378-ledger-a.py`、`docs/ci/r378-ledger-b.py`、`.github/workflows/r378-ledgers.yml`、"
          "`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、"
          "`docs/rounds/sums-audit.md`、`docs/rounds/round-378.md` | "
          "这一轮将五份描述型台账从 R375 截面一步推到 R377，站点正文一个字节未动："
          "核对单 120,108 → 121,581、短链总账 72,967 → 73,686、阅读地图 115,574 → 116,365、"
          "导航审计 68,722 → 69,599、对账页 6,599 → 6,672，"
          "另将阅读地图五层表里停在 R360 的主索引、补记、落点顺序三格一并拉到现量 | "
          "两支载荷 `6aed45e`、`56129db` 加一支 runner `ae2b40e`，五文件一笔落库 `93b589c`；"
          "建档 3,005（`6e218bc`），`docs/rounds/` 到三百四十三份；十六页合计仍 481,275。 |")

ROW374_RD = ("| 374 | 2027-01-02 | [round-377.md](round-377.md) | "
             "补上 R376 之后欠下的索引与站点两笔：索引两页 182,226 / 181,869 → 183,922 / 182,808、份数句到三百三十八份；"
             "站点三页 153,664 / 21,530 / 69,997 → 151,198 / 21,536 / 70,607，"
             "`map.html` 两段几乎相同的表后句并成一段（净短 3,733）、补第 371、372 行，"
             "`now.html` 四卡换 376–373、`index.html` 续 R375 与 R376 两段 | "
             "两支载荷加两支 runner，数据两笔落库（`5f6217f` / `853a365`）；建档 3,257（`b62eed5`）；"
             "十六页合计 483,125 → 481,275 |")

ROW375_RD = ("| 375 | 2027-01-02 | [round-378.md](round-378.md) | "
             "将五份描述型台账从 R375 截面一步推到 R377：核对单 120,108 → 121,581、短链总账 72,967 → 73,686、"
             "阅读地图 115,574 → 116,365、导航审计 68,722 → 69,599、对账页 6,599 → 6,672，"
             "并将阅读地图里停在 R360 的三格拉到现量 | "
             "两支载荷加一支 runner，五文件一笔落库（`93b589c`）；建档 3,005（`6e218bc`）；"
             "站点正文未动，十六页合计仍 481,275 |")

COUNT_OLD = 'Round 36 到 Round 372，共三百三十八份'
COUNT_NEW = 'Round 36 到 Round 374，共三百四十份'


def main():
    it = IT.read_text()
    rd = RD.read_text()
    assert it.count('| 373 | ') == 1, 'it 旧行锚不唯一'
    assert rd.count('| 373 | ') == 1, 'rd 旧行锚不唯一'
    assert rd.count(COUNT_OLD) == 1, '份数句锚不唯一'

    L = it.split('\n')
    k = next(i for i, l in enumerate(L) if l.startswith('| 373 | '))
    assert L[k + 1] == '', '补记页旧行之后不是空行'
    L[k + 1:k + 1] = [ROW374, ROW375]
    it_new = '\n'.join(L)

    M = rd.split('\n')
    j = next(i for i, l in enumerate(M) if l.startswith('| 373 | '))
    assert M[j + 1] == '', '主索引旧行之后不是空行'
    assert M[j + 2].startswith('<p align'), '主索引旧行之后不是图块'
    M[j + 1:j + 1] = [ROW374_RD, ROW375_RD]
    rd_new = '\n'.join(M).replace(COUNT_OLD, COUNT_NEW)

    assert it_new.count('| 374 | ') == 1 and it_new.count('| 375 | ') == 1, '补记页新行未落'
    assert rd_new.count('| 374 | ') == 1 and rd_new.count('| 375 | ') == 1, '主索引新行未落'
    assert rd_new.count(COUNT_NEW) == 1 and rd_new.count(COUNT_OLD) == 0, '份数句未换'
    assert it_new.count('| 373 | ') == 1, '补记页旧行被带走了'
    assert it_new.endswith('\n') and rd_new.endswith('\n'), '尾换行丢了'
    assert len(it_new.encode()) > len(it.encode()) and len(rd_new.encode()) > len(rd.encode()), '两页没长'

    print('index-tail %d -> %d (+%d)' % (len(it.encode()), len(it_new.encode()), len(it_new.encode()) - len(it.encode())))
    print('README     %d -> %d (+%d)' % (len(rd.encode()), len(rd_new.encode()), len(rd_new.encode()) - len(rd.encode())))
    print('rows 374 %d / 375 %d / rd 374 %d / 375 %d' % (len(ROW374.encode()), len(ROW375.encode()), len(ROW374_RD.encode()), len(ROW375_RD.encode())))

    if not DRY:
        IT.write_text(it_new)
        RD.write_text(rd_new)


main()
