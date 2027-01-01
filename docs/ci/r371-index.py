import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
MAIN = ROOT / 'docs/rounds/README.md'

TAIL_A = (
    '| 366 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/ci/r369-index.py`、'
    '`docs/ci/r369-site.py`、`.github/workflows/r369-index.yml`、`.github/workflows/r369-site.yml`、'
    '`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/rounds/round-369.md` | '
    '这一轮将 R368 之后欠下的索引与站点两笔补上、末者建档：索引两页接上第 364 行，'
    '补记页 174,923 → 176,942、主索引 178,221 → 179,094，份数句到三百三十份；'
    '站点三页一笔到 150,324 / 21,751 / 68,200，`map.html` 补第 365 行、两段表后句一起推到 365 与 364，'
    '`now.html` 四卡换 368–365、台账句到 `round-368.md` / 三百三十三份 / 二百一十三条 / 176,942 字节 / 第 365 行，'
    '`index.html` 的 `Latest` 续 R368 一段；两支载荷 `22d5b598`、`ca78f022` 各挂一支 runner，'
    '数据两笔落库 `9dbe83b`、`dd5412a`；建档 3,284（`0fe2137` 经 `fc70709` 订正）。'
    '十六页合计 476,438 → 478,209。 |'
)

TAIL_B = (
    '| 367 | 主页 `docs/ci/r370-ledger-a.py`、`docs/ci/r370-ledger-b.py`、`.github/workflows/r370-ledgers.yml`、'
    '`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、'
    '`docs/rounds/sums-audit.md`、`docs/rounds/round-370.md` | '
    '这一轮只将五份描述型台账推到 R369 现量，站点正文一个字节未动：核对单 115,262 → 116,469、'
    '短链总账 70,317 → 70,980、阅读地图 112,694 → 113,336、导航审计 66,542 → 67,092、对账页 6,307 → 6,380；'
    '两支载荷 `d083e8b` 加一支 runner `84bbbb4`，五文件一笔落库 `a8b193c`，末者建档 3,145（`df88d43`），'
    '`docs/rounds/` 到三百三十五份。四条坑：`x in 列表` 判的是整行相等、须 `any(l.startswith(...))`；'
    '同一串在不同页的枚数差很多；行尾只去两位会留下旧右括号；字节数须 `\'{:,}\'' + ' 才带千分位。'
    '十六页合计仍 478,209。 |'
)

ROW_A = (
    '| 366 | 2027-01-02 | [round-369.md](round-369.md) | 补上 R368 之后欠下的索引与站点两笔：'
    '索引两页 174,923 / 178,221 → 176,942 / 179,094、份数句到三百三十份；'
    '站点三页 149,165 / 21,785 / 67,554 → 150,324 / 21,751 / 68,200，`map.html` 补第 365 行、'
    '`now.html` 四卡换 368–365、`index.html` 续 R368 一段 | 两支载荷加两支 runner，'
    '数据两笔落库（`9dbe83b` / `dd5412a`）；建档 3,284（`fc70709`）；十六页合计 476,438 → 478,209 |'
)

ROW_B = (
    '| 367 | 2027-01-02 | [round-370.md](round-370.md) | 将五份描述型台账推到 R369 现量：'
    '核对单 115,262 → 116,469、短链总账 70,317 → 70,980、阅读地图 112,694 → 113,336、'
    '导航审计 66,542 → 67,092、对账页 6,307 → 6,380 | 两支载荷加一支 runner，五文件一笔落库（`a8b193c`）；'
    '建档 3,145（`df88d43`）；站点正文未动，十六页合计仍 478,209 |'
)

L = TAIL.read_text().split('\n')
assert L[224].startswith('| 365 |'), L[224][:40]
assert L[225] == '', repr(L[225])
L[225:225] = [TAIL_A, TAIL_B]
assert L[225].startswith('| 366 |') and L[226].startswith('| 367 |') and L[227] == ''
new_tail = '\n'.join(L)
TAIL.write_text(new_tail)

M = MAIN.read_text().split('\n')
assert M[351].startswith('| 365 |'), M[351][:40]
OLD = 'Round 36 到 Round 364，共三百三十份'
NEW = 'Round 36 到 Round 366，共三百三十二份'
hits = [i for i, x in enumerate(M) if OLD in x]
assert len(hits) == 1, hits
k = hits[0]
M[k] = M[k].replace(OLD, NEW)
assert M[k].count('共三百三十二份') == 1, 'count sentence'
M[352:352] = [ROW_A, ROW_B]
assert M[352].startswith('| 366 |') and M[353].startswith('| 367 |') and M[354] == '' and M[355].startswith('<p align')
new_main = '\n'.join(M)
MAIN.write_text(new_main)

print('tail', 176942, '->', len(new_tail.encode()))
print('main', 179094, '->', len(new_main.encode()))
print('tail rows', len([1 for x in L if x.startswith('| 3')]))
if os.environ.get('DRY'):
    sys.exit(0)
