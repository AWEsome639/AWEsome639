#!/usr/bin/env python3
"""Round 381：补记页与主索引各接两行（第 376 行记 R379、第 377 行记 R380），份数句推到三百四十二份。"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
IT = ROOT / 'docs/rounds/index-tail.md'
RD = ROOT / 'docs/rounds/README.md'

ROW376 = ("| 376 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/ci/r379-index.py`、"
          "`docs/ci/r379-site.py`、`.github/workflows/r379-index.yml`、`.github/workflows/r379-site.yml`、"
          "`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/rounds/round-379.md` | "
          "这一轮将 R377、R378 两轮欠下的索引与站点补齐、末者建档：索引两页接上第 374、375 行，"
          "补记页 183,922 → 185,805、主索引 182,808 → 183,863、份数句到三百四十份；"
          "站点三页到 152,494 / 21,610 / 71,249，`map.html` 补第 373、374 行、表后句链尾推到第 374 行，"
          "`now.html` 四卡换 378–375、台账句到 `round-378.md` / 三百四十二份 / 第 375 行，"
          "`index.html` 的 `Latest` 续 R377、R378 两段 | "
          "两支载荷 `88bb34e`、`ee1a6e2` 各挂一支 runner `85e68bb`、`b978f56`，"
          "索引数据 `8189538`、站点数据 `5101dfd`；建档 2,823（`ca77a82`）；十六页合计 481,275 → 483,287。 |")

ROW377 = ("| 377 | 主页 `docs/ci/r380-ledger-a.py`、`docs/ci/r380-ledger-b.py`、`.github/workflows/r380-ledgers.yml`、"
          "`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、"
          "`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、`docs/rounds/round-380.md` | "
          "这一轮将五份描述型台账从 R377 截面一步推到 R379，站点正文一个字节未动："
          "核对单 121,581 → 123,110、短链总账 73,686 → 74,302、阅读地图 116,365 → 116,934、"
          "导航审计 69,599 → 70,363、对账页 6,672 → 6,745，另将阅读地图时点句、页表三行短号 `5101dfd`、"
          "五层表两行与落点行一并推到现量 | "
          "两支载荷 `dc8efbe`、`df87315` 加一支 runner `0eda5df`，五文件一笔落库 `674ae12`；"
          "建档 2,351（`52ee525`），`docs/rounds/` 到三百四十五份；十六页合计仍 483,287。 |")

ROW376_RD = ("| 376 | 2027-01-02 | [round-379.md](round-379.md) | 将 R377、R378 欠下的索引与站点两笔补齐："
             "索引两页 183,922 / 182,808 → 185,805 / 183,863、份数句到三百四十份；"
             "站点三页 151,198 / 21,536 / 70,607 → 152,494 / 21,610 / 71,249，"
             "`map.html` 补第 373、374 行并续链尾、`now.html` 四卡换 378–375、`index.html` 续 R377 与 R378 两段 | "
             "两支载荷加两支 runner，数据两笔落库（`8189538` / `5101dfd`）；建档 2,823（`ca77a82`）；"
             "十六页合计 481,275 → 483,287 |")

ROW377_RD = ("| 377 | 2027-01-02 | [round-380.md](round-380.md) | 将五份描述型台账从 R377 截面一步推到 R379："
             "核对单 121,581 → 123,110、短链总账 73,686 → 74,302、阅读地图 116,365 → 116,934、"
             "导航审计 69,599 → 70,363、对账页 6,672 → 6,745 | "
             "两支载荷加一支 runner，五文件一笔落库（`674ae12`）；建档 2,351（`52ee525`）；"
             "站点正文未动，十六页合计仍 483,287 |")

COUNT_OLD = 'Round 36 到 Round 374，共三百四十份'
COUNT_NEW = 'Round 36 到 Round 376，共三百四十二份'

it = IT.read_text()
A = it.split('\n')
assert it.endswith('\n'), '补记页尾不带换行'
k = next(i for i, l in enumerate(A) if l.startswith('| 375 |'))
assert A[k + 1] == '', f'第 375 行之后不是空行：{A[k + 1][:20]!r}'
A[k + 1:k + 1] = [ROW376, ROW377]
it_new = '\n'.join(A)
assert it_new.count('| 376 |') == 1 and it_new.count('| 377 |') == 1
IT.write_text(it_new)

rd = RD.read_text()
assert rd.count(COUNT_OLD) == 1, '份数句不是三百四十份那句'
rd = rd.replace(COUNT_OLD, COUNT_NEW)
B = rd.split('\n')
j = next(i for i, l in enumerate(B) if l.startswith('| 375 |'))
assert B[j + 1] == '' and B[j + 2].startswith('<p align'), f'第 375 行之后形状不对：{B[j + 1][:10]!r} {B[j + 2][:10]!r}'
B[j + 1:j + 1] = [ROW376_RD, ROW377_RD]
rd_new = '\n'.join(B)
RD.write_text(rd_new)

print('index-tail', len(it.encode()), '->', len(it_new.encode()))
print('README', len(rd.encode()), '->', len(rd_new.encode()))

if os.environ.get('DRY'):
    sys.exit(0)
