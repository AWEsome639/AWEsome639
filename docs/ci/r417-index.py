# -*- coding: utf-8 -*-
"""Round 417 · 索引笔：补记页第 412、413 行与主索引表尾两行（记 R415、R416）。"""
import io
import os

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


ROW412 = ('| 412 | 站点 `map.html`、`now.html`、`index.html`、`ci/r415-site.py`、'
          '`.github/workflows/r415-site.yml`；主页 `docs/ci/r415-index.py`、'
          '`.github/workflows/r415-index.yml`、`docs/rounds/index-tail.md`、'
          '`docs/rounds/README.md`、`docs/rounds/round-415.md` | 这一轮将 R413、R414 两轮欠下的索引与站点两笔补齐、'
          '末者建档：索引两页 217,839 / 200,612 → 219,875 / 201,755、份数句到三百七十六份；'
          '站点三页 174,916 / 21,774 / 81,947 → 176,498 / 21,849 / 82,701，`map.html` 补第 409、410 两行并续链尾、'
          '`now.html` 四卡换 414–411、台账句到 `round-414.md`，`index.html` 的 `Latest` 续 R413、R414 两段 | '
          '两支载荷 `b673bfa`、`5e511ec` 各挂一支 runner，索引数据 `1699682`、站点数据 `c30ca6c`；'
          '建档 4,266（`92da7f7`），`docs/rounds/` 到三百八十份；十六页合计 516,571 → 518,982。'
          '头版站点载荷断言表里已有一行 409（`M.count("<tr><td>409</td>") == 1`），'
          '可这一轮正是来补它的、真值 0，干跑当场红。 |')

ROW413 = ('| 413 | 主页 `docs/ci/r416-ledger-a.py`、`docs/ci/r416-ledger-b.py`、'
          '`.github/workflows/r416-ledgers.yml`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、'
          '`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、'
          '`docs/ci/r416-fix.py`、`.github/workflows/r416-fix.yml`、`docs/rounds/round-415.md`、'
          '`docs/rounds/round-416.md` | 这一轮将五份描述型台账对齐到 R415 截面，另补一支档案订正：'
          '核对单 158,558 → 160,728（新起 `### Round 415` 章）、短链总账 85,069 → 85,611、'
          '阅读地图 126,798 → 127,418、导航审计 84,960 → 85,839、对账页 8,059 → 8,132；'
          '`round-415.md` 两处「415–412」等长改为「414–411」并尾加订正段，4,266 → 4,668 | '
          '台账甲乙 `6324b5a` → `9f9f0a1`（五份合计 463,444 → 467,728）、订正 `e09ebed` → `b1a1c00`，'
          '建档 4,201（`bd439e7`）；`docs/rounds/` 到三百八十一份；十六页合计仍 518,982。 |')

M412 = ('| 412 | 2027-01-02 | [round-415.md](round-415.md) | 将 R413、R414 两轮欠下的索引与站点两笔补齐：'
        '索引两页 217,839 / 200,612 → 219,875 / 201,755、份数句到三百七十六份；'
        '站点三页 174,916 / 21,774 / 81,947 → 176,498 / 21,849 / 82,701，`map.html` 补第 409、410 两行、'
        '`now.html` 四卡换 414–411、`index.html` 续 R413 与 R414 两段 | 两支载荷加两支 runner，'
        '数据两笔落库（`1699682` / `c30ca6c`）；建档 4,266（`92da7f7`）；十六页合计 516,571 → 518,982 |')

M413 = ('| 413 | 2027-01-02 | [round-416.md](round-416.md) | 将五份描述型台账对齐到 R415 截面，另补一支档案订正：'
        '核对单 158,558 → 160,728、短链总账 85,069 → 85,611、阅读地图 126,798 → 127,418、'
        '导航审计 84,960 → 85,839、对账页 8,059 → 8,132；`round-415.md` 卡片表述订正到 414–411'
        '（4,266 → 4,668） | 三笔数据：台账甲乙（`6324b5a` → `9f9f0a1`，五份合计 463,444 → 467,728）、'
        '订正（`e09ebed` → `b1a1c00`）、建档 4,201（`bd439e7`）；`docs/rounds/` 到三百八十一份；'
        '十六页仍 518,982 |')

OLD_CNT = 'Round 36 到 Round 410，共三百七十六份'
NEW_CNT = 'Round 36 到 Round 412，共三百七十八份'


def main():
    dry = os.environ.get('DRY') == '1'
    a = rd(TAIL)
    b = rd(IDX)
    assert nb(a) == 219875, nb(a)
    assert nb(b) == 201755, nb(b)
    A = a.split('\n')
    B = b.split('\n')
    assert len(A) == 300, len(A)
    assert len(B) == 521, len(B)
    assert A[269].startswith('| 410 | 站点 `map.html`'), A[269][:40]
    assert A[270].startswith('| 411 | 主页 `docs/ci/r414-ledger-a.py`'), A[270][:40]
    assert A[271] == '' and A[272].startswith('> 订正（Round 284）'), (A[271], A[272][:20])
    assert B[396].startswith('| 410 |'), B[396][:30]
    assert B[397].startswith('| 411 | 2027-01-02 | [round-414.md]'), B[397][:40]
    assert B[398] == '', B[398][:20]
    assert b.count(OLD_CNT) == 1, b.count(OLD_CNT)
    assert a.count('| 412 |') == 0 and b.count('| 412 | 2027-') == 0
    assert a.count('| 413 |') == 0 and b.count('| 413 | 2027-') == 0
    assert A[-1] == '' and A[-2] != '', (A[-1], A[-2][:20])

    A2 = A[:271] + [ROW412, ROW413] + A[271:]
    a2 = '\n'.join(A2)
    B2 = B[:398] + [M412, M413] + B[398:]
    b2 = '\n'.join(B2)
    b2 = b2.replace(OLD_CNT, NEW_CNT)

    nta = nb(a2)
    nidx = nb(b2)
    print('index-tail %d -> %d (%+d) rows %d -> %d' % (219875, nta, nta - 219875, len(A), len(A2)))
    print('README     %d -> %d (%+d) rows %d -> %d' % (201755, nidx, nidx - 201755, len(B), len(B2)))
    print('ROW412 %d, ROW413 %d, M412 %d, M413 %d' % (nb(ROW412), nb(ROW413), nb(M412), nb(M413)))
    print('check join: ' + ('OK' if a2.split('\n')[271] == ROW412 else 'BAD'))
    print('check cnt: %d' % b2.count(NEW_CNT))
    print('check head: ' + b2.split('\n')[18][:40])

    if dry:
        print('DRY, no write')
        return
    assert nta == EXPECT_TAIL, nta
    assert nidx == EXPECT_IDX, nidx
    wr(TAIL, a2)
    wr(IDX, b2)
    print('written')


EXPECT_TAIL = 221873
EXPECT_IDX = 202866

if __name__ == '__main__':
    main()
