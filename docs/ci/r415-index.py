# -*- coding: utf-8 -*-
"""Round 415 · 索引笔：补记页第 410、411 行与主索引表尾两行（记 R413、R414）。"""
import io
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
TAIL = os.path.join(ROOT, 'docs', 'rounds', 'index-tail.md')
IDX = os.path.join(ROOT, 'docs', 'rounds', 'README.md')


def rd(p):
    with io.open(p, encoding='utf-8') as f:
        return f.read()


def wr(p, s):
    with io.open(p, 'w', encoding='utf-8', newline='') as f:
        f.write(s)


def nb(s):
    return len(s.encode('utf-8'))


ROW410 = ('| 410 | 站点 `map.html`、`now.html`、`index.html`、`ci/r413-site.py`、'
          '`.github/workflows/r413-site.yml`；主页 `docs/ci/r413-index.py`、'
          '`.github/workflows/r413-index.yml`、`docs/rounds/index-tail.md`、'
          '`docs/rounds/README.md`、`docs/rounds/round-413.md` | 这一轮将 R411、R412 两轮欠下的索引与站点两笔补齐、'
          '末者建档：索引两页 215,934 / 199,573 → 217,839 / 200,612、份数句到三百七十四份；'
          '站点三页 173,575 / 21,756 / 81,272 → 174,848 / 21,774 / 81,947，`map.html` 补第 407、408 两行并续链尾、'
          '`now.html` 四卡换 412–409、台账句到 `round-412.md`，`index.html` 的 `Latest` 续 R411、R412 两段 | '
          '两支载荷 `bcd6f85`、`ef1fe2c` 各挂一支 runner，索引数据 `30d8464`、站点数据 `d8a025f`；'
          '建档 5,031（`7c10c60`），`docs/rounds/` 到三百七十八份；十六页合计 514,537 → 516,503。'
          '只是 `map.html` 表后句那一改，按插入前的行号取锚、插完两行后锚已走位，静默跳过，字节仍等于 174,848。 |')

ROW411 = ('| 411 | 主页 `docs/ci/r414-ledger-a.py`、`docs/ci/r414-ledger-b.py`、'
          '`.github/workflows/r414-ledgers.yml`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、'
          '`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、'
          '`docs/rounds/round-414.md`；站点 `ci/r414-mapfix.py`、`.github/workflows/r414-mapfix.yml`、`map.html` | '
          '这一轮将五份描述型台账对齐到 R413 截面，另补一支站点修正：核对单 156,156 → 158,558（新起 `### Round 413` 章）、'
          '短链总账 84,410 → 85,069、阅读地图 126,088 → 126,798、导航审计 83,964 → 84,960、对账页 7,913 → 8,059；'
          '`map.html` 表后句补到第 408 行、链尾续第 407、408 两行（174,848 → 174,916） | '
          '三笔数据：站点补丁 `4c043a1` → `dc93760`，台账甲乙 `082d817` → `7a1f46f`（五份合计 458,531 → 461,442），'
          '建档 5,666（`f1385c5`）；`docs/rounds/` 到三百七十九份；十六页合计 516,503 → 516,571，'
          '三页 278,569 → 278,637。 |')

M410 = ('| 410 | 2027-01-02 | [round-413.md](round-413.md) | 将 R411、R412 两轮欠下的索引与站点两笔补齐：'
        '索引两页 215,934 / 199,573 → 217,839 / 200,612、份数句到三百七十四份；'
        '站点三页 173,575 / 21,756 / 81,272 → 174,848 / 21,774 / 81,947，`map.html` 补第 407、408 两行、'
        '`now.html` 四卡换 412–409、`index.html` 续 R411 与 R412 两段 | 两支载荷加两支 runner，'
        '数据两笔落库（`30d8464` / `d8a025f`）；建档 5,031（`7c10c60`）；十六页合计 514,537 → 516,503；'
        '表后句因行号走位漏改，留到 R414 收口 |')

M411 = ('| 411 | 2027-01-02 | [round-414.md](round-414.md) | 将五份描述型台账对齐到 R413 截面，另补一支站点修正：'
        '核对单 156,156 → 158,558、短链总账 84,410 → 85,069、阅读地图 126,088 → 126,798、'
        '导航审计 83,964 → 84,960、对账页 7,913 → 8,059；`map.html` 174,848 → 174,916 | '
        '三笔数据：站点补丁（`4c043a1` → `dc93760`）、台账甲乙（`082d817` → `7a1f46f`，五份合计 458,531 → 461,442）、'
        '建档 5,666（`f1385c5`）；`docs/rounds/` 到三百七十九份；十六页 516,503 → 516,571 |')

OLD_CNT = 'Round 36 到 Round 408，共三百七十四份'
NEW_CNT = 'Round 36 到 Round 410，共三百七十六份'


def main():
    dry = os.environ.get('DRY') == '1'
    a = rd(TAIL)
    b = rd(IDX)
    assert nb(a) == 217839, nb(a)
    assert nb(b) == 200612, nb(b)
    A = a.split('\n')
    B = b.split('\n')
    assert len(A) == 298, len(A)
    assert len(B) == 519, len(B)
    assert A[267].startswith('| 408 | 站点 `map.html`'), A[267][:40]
    assert A[268].startswith('| 409 | 主页 `docs/ci/r412-ledger-a.py`'), A[268][:40]
    assert A[269] == '' and A[270].startswith('> 订正（Round 284）'), (A[269], A[270][:20])
    assert B[393].startswith('| 407 |'), B[393][:30]
    assert B[395].startswith('| 409 | 2027-01-02 | [round-412.md]'), B[395][:40]
    assert B[396] == ''
    assert b.count(OLD_CNT) == 1, b.count(OLD_CNT)
    assert a.count('| 410 |') == 0 and b.count('| 410 | 2027-') == 0
    assert A[-1] == '' and A[-2] != '', (A[-1], A[-2][:20])

    A2 = A[:269] + [ROW410, ROW411] + A[269:]
    a2 = '\n'.join(A2)
    B2 = B[:396] + [M410, M411] + B[396:]
    b2 = '\n'.join(B2)
    b2 = b2.replace(OLD_CNT, NEW_CNT)

    nta = nb(a2)
    nidx = nb(b2)
    print('index-tail %d -> %d (%+d) rows %d -> %d' % (217839, nta, nta - 217839, len(A), len(A2)))
    print('README     %d -> %d (%+d) rows %d -> %d' % (200612, nidx, nidx - 200612, len(B), len(B2)))
    print('ROW410 %d, ROW411 %d, M410 %d, M411 %d' % (nb(ROW410), nb(ROW411), nb(M410), nb(M411)))
    print('check join: ' + ('OK' if a2.split('\n')[269] == ROW410 else 'BAD'))
    print('check cnt: %d' % b2.count(NEW_CNT))

    if dry:
        print('DRY, no write')
        return
    assert nta == EXPECT_TAIL, nta
    assert nidx == EXPECT_IDX, nidx
    wr(TAIL, a2)
    wr(IDX, b2)
    print('written')


EXPECT_TAIL = 219875
EXPECT_IDX = 201755

if __name__ == '__main__':
    main()
