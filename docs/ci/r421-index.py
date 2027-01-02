#!/usr/bin/env python3
# Round 421 index payload: rows 416 and 417 into index-tail.md and rounds/README.md,
# and the file-count sentence in README to Round 416 / 382.
import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve()
for _ in range(6):
    if (ROOT / 'docs').is_dir():
        break
    ROOT = ROOT.parent

TAIL = ROOT / 'docs/rounds/index-tail.md'
READ = ROOT / 'docs/rounds/README.md'

ROW416 = ('| 416 | 站点 `map.html`、`now.html`、`index.html`、`ci/r419-site.py`、`.github/workflows/r419-site.yml`；'
          '主页 `docs/ci/r419-index.py`、`.github/workflows/r419-index.yml`、`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/rounds/round-419.md` '
          '| 这一轮将 R417、R418 两轮欠下的索引与站点两笔补齐、末者建档：索引两页 221,873 / 202,866 → 223,703 / 203,968、份数句到三百八十二份；'
          '站点三页 178,090 / 21,936 / 83,455 → 179,651 / 21,979 / 84,274，`map.html` 补第 413、414 两行并续链尾、`now.html` 四卡换 418–415、台账句到 `round-418.md`，'
          '`index.html` 的 `Latest` 续 R417、R418 两段 '
          '| 两支载荷 `c919d5e`、`bf83180` 各挂一支 runner，索引数据 `effabba`、站点数据 `f511aec`；建档 4,787（`b04a0b7`），`docs/rounds/` 到三百八十四份；十六页合计 521,415 → 523,838。 |')

ROW417 = ('| 417 | 主页 `docs/ci/r420-ledger-a.py`、`docs/ci/r420-ledger-b.py`、`.github/workflows/r420-ledgers.yml`、`docs/publish-checks.md`、'
          '`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、`docs/rounds/round-420.md` '
          '| 这一轮将五份描述型台账对齐到 R419 截面：核对单 163,053 → 165,464（新起 `### Round 419` 章）、短链总账 86,152 → 86,759（时点句 Round 419／523,838）、'
          '阅读地图 128,038 → 128,620、导航审计 86,709 → 87,603、对账页 8,205 → 8,278；五份合计 472,157 → 476,724 '
          '| 台账甲乙同 runner 同笔 `9664283` → 数据 `2a13152`，建档 5,085（`febcd23`，sha1 与本机全等）；`docs/rounds/` 到三百八十五份；十六页合计仍 523,838。 |')

BROW416 = ('| 416 | 2027-01-02 | [round-419.md](round-419.md) '
           '| 将 R417、R418 两轮欠下的索引与站点两笔补齐：索引两页 221,873 / 202,866 → 223,703 / 203,968、份数句到三百八十二份；'
           '站点三页 178,090 / 21,936 / 83,455 → 179,651 / 21,979 / 84,274，`map.html` 补第 413、414 两行并续链尾、`now.html` 四卡换 418–415、台账句到 `round-418.md`，'
           '`index.html` 续 R417 与 R418 两段 '
           '| 两支载荷加两支 runner，数据两笔落库（`effabba` / `f511aec`）；建档 4,787（`b04a0b7`），`docs/rounds/` 到三百八十四份；十六页合计 521,415 → 523,838 |')

BROW417 = ('| 417 | 2027-01-02 | [round-420.md](round-420.md) '
           '| 将五份描述型台账对齐到 R419 截面：核对单 163,053 → 165,464（新起 `### Round 419` 章）、短链总账 86,152 → 86,759、阅读地图 128,038 → 128,620、'
           '导航审计 86,709 → 87,603、对账页 8,205 → 8,278；五份合计 472,157 → 476,724 '
           '| 一笔数据：台账甲乙同 runner（`9664283` → `2a13152`）、建档 5,085（`febcd23`，sha1 与本机全等）；`docs/rounds/` 到三百八十五份；十六页仍 523,838 |')

EXPECT_TAIL = int(os.environ.get('EXPECT_TAIL', '225382'))
EXPECT_READ = int(os.environ.get('EXPECT_READ', '205093'))

a = TAIL.read_text(encoding='utf-8')
b = READ.read_text(encoding='utf-8')

A = a.split('\n')
B = b.split('\n')
assert len(A) == 304, len(A)
assert len(B) == 525, len(B)
assert A[273].startswith('| 414 | 站点 '), A[273][:40]
assert A[274].startswith('| 415 | 主页 '), A[274][:40]
assert A[275] == '', repr(A[275])
assert A[276].startswith('> 订正（Round 284）'), A[276][:30]
assert B[400].startswith('| 414 | 2027-01-02 | [round-417.md]'), B[400][:50]
assert B[401].startswith('| 415 | 2027-01-02 | [round-418.md]'), B[401][:50]
assert B[402] == '', repr(B[402])
assert B[18].count('到 Round 414，共三百八十份') == 1, B[18].count('到 Round 414，共三百八十份')
assert a.count('| 416 |') == 0 and a.count('| 417 |') == 0
assert b.count('| 416 |') == 0 and b.count('| 417 |') == 0

A2 = A[:275] + [ROW416, ROW417] + A[275:]
B2 = B[:402] + [BROW416, BROW417] + B[402:]
B2[18] = B2[18].replace('到 Round 414，共三百八十份', '到 Round 416，共三百八十二份')

na = '\n'.join(A2)
nb = '\n'.join(B2)
sa, sb = len(na.encode()), len(nb.encode())
print('tail %d -> %d (+%d) rows %d' % (len(a.encode()), sa, sa - len(a.encode()), len(A2)))
print('read %d -> %d (+%d) rows %d' % (len(b.encode()), sb, sb - len(b.encode()), len(B2)))
print('row lengths %d / %d / %d / %d' % (len(ROW416.encode()), len(ROW417.encode()), len(BROW416.encode()), len(BROW417.encode())))
assert na.count('| 416 |') == 1 and na.count('| 417 |') == 1
assert nb.count('| 416 |') == 1 and nb.count('| 417 |') == 1
assert nb.count('到 Round 416，共三百八十二份') == 1

if os.environ.get('DRY'):
    print('derive:', sa, sb)
else:
    assert sa == EXPECT_TAIL, (sa, EXPECT_TAIL)
    assert sb == EXPECT_READ, (sb, EXPECT_READ)
    TAIL.write_text(na, encoding='utf-8')
    READ.write_text(nb, encoding='utf-8')
    print('written', sa, sb)
