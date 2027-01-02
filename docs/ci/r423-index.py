#!/usr/bin/env python3
# Round 423 index payload: rows 418 and 419 into index-tail.md and rounds/README.md,
# and the file-count sentence in README to Round 418 / 384.
import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve()
for _ in range(6):
    if (ROOT / 'docs').is_dir():
        break
    ROOT = ROOT.parent

TAIL = ROOT / 'docs/rounds/index-tail.md'
READ = ROOT / 'docs/rounds/README.md'

ROW418 = ('| 418 | 站点 `map.html`、`now.html`、`index.html`、`ci/r423-site.py`、`.github/workflows/r423-site.yml`；'
          '主页 `docs/ci/r423-index.py`、`.github/workflows/r423-index.yml`、`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/rounds/round-423.md` '
          '| 这一轮将 R419、R420 两轮欠下的索引与站点两笔补齐、末者建档：索引两页 223,703 / 203,968 → 225,382 / 205,093、份数句到三百八十二份；'
          '站点三页 179,651 / 21,979 / 84,274 → 181,061 / 21,897 / 84,963，`map.html` 补第 415、416 两行并续链尾、`now.html` 四卡换 420–417、台账句到 `round-420.md`，'
          '`index.html` 的 `Latest` 续 R419、R420 两段 '
          '| 两支载荷 `bd9de11`、`299e773` 各挂一支 runner，索引数据 `617ac37`、站点数据 `add2df1`；建档 5,824（`121e099`），`docs/rounds/` 到三百八十六份；十六页合计 523,838 → 525,855。 |')

ROW419 = ('| 419 | 主页 `docs/ci/r422-ledger-a.py`、`docs/ci/r422-ledger-b.py`、`.github/workflows/r422-ledgers.yml`、`docs/publish-checks.md`、'
          '`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、`docs/rounds/round-422.md` '
          '| 这一轮将五份描述型台账对齐到 R421 截面：核对单 165,464 → 167,476（新起 `### Round 421` 章）、短链总账 86,759 → 87,373（时点句 Round 421／525,855）、'
          '阅读地图 128,620 → 129,182、导航审计 87,603 → 88,443、对账页 8,278 → 8,351；五份合计 476,724 → 480,825 '
          '| 台账甲乙同 runner 同笔 `396726c` → 数据 `a075b8b`，建档 5,725（`b5d1c05`，sha1 与本机全等）；`docs/rounds/` 到三百八十七份；十六页合计仍 525,855。 |')

BROW418 = ('| 418 | 2027-01-02 | [round-421.md](round-421.md) '
           '| 将 R419、R420 两轮欠下的索引与站点两笔补齐：索引两页 223,703 / 203,968 → 225,382 / 205,093、份数句到三百八十二份；'
           '站点三页 179,651 / 21,979 / 84,274 → 181,061 / 21,897 / 84,963，`map.html` 补第 415、416 两行并续链尾、`now.html` 四卡换 420–417、台账句到 `round-420.md`，'
           '`index.html` 续 R419 与 R420 两段 '
           '| 两支载荷加两支 runner，数据两笔落库（`617ac37` / `add2df1`）；建档 5,824（`121e099`），`docs/rounds/` 到三百八十六份；十六页合计 523,838 → 525,855 |')

BROW419 = ('| 419 | 2027-01-02 | [round-422.md](round-422.md) '
           '| 将五份描述型台账对齐到 R421 截面：核对单 165,464 → 167,476（新起 `### Round 421` 章）、短链总账 86,759 → 87,373、阅读地图 128,620 → 129,182、'
           '导航审计 87,603 → 88,443、对账页 8,278 → 8,351；五份合计 476,724 → 480,825 '
           '| 一笔数据：台账甲乙同 runner（`396726c` → `a075b8b`）、建档 5,725（`b5d1c05`，sha1 与本机全等）；`docs/rounds/` 到三百八十七份；十六页仍 525,855 |')

EXPECT_TAIL = int(os.environ.get('EXPECT_TAIL', '227061'))
EXPECT_READ = int(os.environ.get('EXPECT_READ', '206215'))

a = TAIL.read_text(encoding='utf-8')
b = READ.read_text(encoding='utf-8')

A = a.split('\n')
B = b.split('\n')
assert len(A) == 306, len(A)
assert len(B) == 527, len(B)
assert A[274].startswith('| 415 | 主页 '), A[274][:40]
assert A[275].startswith('| 416 | 站点 '), A[275][:40]
assert A[276].startswith('| 417 | 主页 '), A[276][:40]
assert A[277] == '', repr(A[277])
assert A[278].startswith('> 订正（Round 284）'), A[278][:30]
assert B[402].startswith('| 416 | 2027-01-02 | [round-419.md]'), B[402][:50]
assert B[403].startswith('| 417 | 2027-01-02 | [round-420.md]'), B[403][:50]
assert B[404] == '', repr(B[404])
assert B[18].count('到 Round 416，共三百八十二份') == 1, B[18].count('到 Round 416，共三百八十二份')
assert a.count('| 418 |') == 0 and a.count('| 419 |') == 0
assert b.count('| 418 |') == 0 and b.count('| 419 |') == 0

A2 = A[:277] + [ROW418, ROW419] + A[277:]
B2 = B[:404] + [BROW418, BROW419] + B[404:]
B2[18] = B2[18].replace('到 Round 416，共三百八十二份', '到 Round 418，共三百八十四份')

na = '\n'.join(A2)
nb = '\n'.join(B2)
sa, sb = len(na.encode()), len(nb.encode())
print('tail %d -> %d (+%d) rows %d' % (len(a.encode()), sa, sa - len(a.encode()), len(A2)))
print('read %d -> %d (+%d) rows %d' % (len(b.encode()), sb, sb - len(b.encode()), len(B2)))
print('row lengths %d / %d / %d / %d' % (len(ROW418.encode()), len(ROW419.encode()), len(BROW418.encode()), len(BROW419.encode())))
assert na.count('| 418 |') == 1 and na.count('| 419 |') == 1
assert nb.count('| 418 |') == 1 and nb.count('| 419 |') == 1
assert nb.count('到 Round 418，共三百八十四份') == 1
assert A2[277].startswith('| 418 |') and A2[278].startswith('| 419 |')
assert A2[279] == '', repr(A2[279])
assert B2[404].startswith('| 418 |') and B2[405].startswith('| 419 |')
assert B2[406] == '', repr(B2[406])

if os.environ.get('DRY'):
    print('derive:', sa, sb)
else:
    assert sa == EXPECT_TAIL, (sa, EXPECT_TAIL)
    assert sb == EXPECT_READ, (sb, EXPECT_READ)
    TAIL.write_text(na, encoding='utf-8')
    READ.write_text(nb, encoding='utf-8')
    print('written', sa, sb)
