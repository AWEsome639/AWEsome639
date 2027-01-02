# -*- coding: utf-8 -*-
"""Round 413 · 索引笔：补记页第 408、409 行与主索引表尾两行（记 R411、R412）。"""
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


ROW408 = ('| 408 | 站点 `map.html`、`now.html`、`index.html`、`ci/r411-site.py`、'
          '`.github/workflows/r411-site.yml`；主页 `docs/ci/r411-index.py`、'
          '`.github/workflows/r411-index.yml`、`docs/rounds/index-tail.md`、'
          '`docs/rounds/README.md`、`docs/rounds/round-411.md` | 这一轮将 R409、R410 两轮欠下的索引与站点两笔补齐、'
          '末者建档：索引两页 214,047 / 198,549 → 215,934 / 199,573、份数句到三百七十四份；'
          '站点三页 172,236 / 21,733 / 80,600 → 173,575 / 21,756 / 81,272，`map.html` 补第 405、406 行、'
          '表后句首数字与链尾一并推到第 406 行，`now.html` 四卡换 410–407、'
          '台账句到 `round-410.md` / 三百七十四份 / 第 407 行，`index.html` 的 `Latest` 续 R409、R410 两段 | '
          '两支载荷 `657caf2`、`2ae5c49` 各挂一支 runner，索引数据 `484a76e`、站点数据 `03420be`；'
          '建档 5,005（`16da84f`，订正后 5,008 于 `7ce3b4b`），`docs/rounds/` 到三百七十六份；'
          '十六页合计 512,503 → 514,537。 |')

ROW409 = ('| 409 | 主页 `docs/ci/r412-ledger-a.py`、`docs/ci/r412-ledger-b.py`、'
          '`.github/workflows/r412-ledgers.yml`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、'
          '`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、'
          '`docs/rounds/round-412.md` | 这一轮将五份描述型台账对齐到 R411 截面，站点正文一个字节未动：'
          '核对单 153,925 → 156,156（新起 `### Round 411` 章，章头三十七到三十八）、'
          '短链总账 83,718 → 84,410、阅读地图 125,490 → 126,088、导航审计 83,188 → 83,964、'
          '对账页 7,840 → 7,913，另将时点句、页表三行短号 `03420be`、五层表与落点行一并推到现量 | '
          '两支载荷与一支 runner 同一笔 `1ead9d2`，五文件一笔落库 `2a9ae44`（五份合计 454,161 → 458,531）；'
          '建档 5,439（`0de563b`），`docs/rounds/` 到三百七十七份；十六页合计仍 514,537。 |')

M408 = ('| 408 | 2027-01-02 | [round-411.md](round-411.md) | 将 R409、R410 两轮欠下的索引与站点两笔补齐：'
        '索引两页 214,047 / 198,549 → 215,934 / 199,573、份数句到三百七十四份；'
        '站点三页 172,236 / 21,733 / 80,600 → 173,575 / 21,756 / 81,272，`map.html` 补第 405、406 行并续链尾、'
        '`now.html` 四卡换 410–407、`index.html` 续 R409 与 R410 两段 | 两支载荷加两支 runner，'
        '数据两笔落库（`484a76e` / `03420be`）；建档 5,005（`16da84f`，订正后 5,008 于 `7ce3b4b`）；'
        '十六页合计 512,503 → 514,537 |')

M409 = ('| 409 | 2027-01-02 | [round-412.md](round-412.md) | 将五份描述型台账对齐到 R411 截面：'
        '核对单 153,925 → 156,156（章头三十七到三十八）、短链总账 83,718 → 84,410、阅读地图 125,490 → 126,088、'
        '导航审计 83,188 → 83,964、对账页 7,840 → 7,913 | 两支载荷与一支 runner 同一笔（`1ead9d2`），'
        '五文件一笔落库（`2a9ae44`）；建档 5,439（`0de563b`）；站点正文未动，十六页合计仍 514,537 |')

OLD_CNT = 'Round 36 到 Round 406，共三百七十二份'
NEW_CNT = 'Round 36 到 Round 408，共三百七十四份'


def main():
    dry = os.environ.get('DRY') == '1'
    a = rd(TAIL)
    b = rd(IDX)
    assert nb(a) == 215934, nb(a)
    assert nb(b) == 199573, nb(b)
    A = a.split('\n')
    B = b.split('\n')
    assert len(A) == 296, len(A)
    assert A[266].startswith('| 407 | 主页 `docs/ci/r410-ledger-a.py`'), A[266][:40]
    assert A[267] == '' and A[268].startswith('> 订正（Round 284）'), (A[267], A[268][:20])
    assert nb(A[266]) == 908, nb(A[266])
    assert A[-1] == '' and A[-2] != '', (A[-1], A[-2][:20])
    assert B[393].startswith('| 407 | 2027-01-02 | [round-410.md]'), B[393][:40]
    assert B[394] == ''
    assert B[18].count(OLD_CNT) == 1, B[18].count(OLD_CNT)
    assert a.count('| 408 |') == 0 and b.count('| 408 | 2027-') == 0

    A2 = A[:267] + [ROW408, ROW409] + A[267:]
    a2 = '\n'.join(A2)
    B2 = B[:394] + [M408, M409] + B[394:]
    b2 = '\n'.join(B2)
    b2 = b2.replace(OLD_CNT, NEW_CNT)

    nta = nb(a2)
    nidx = nb(b2)
    print('index-tail %d -> %d (%+d) rows %d -> %d' % (215934, nta, nta - 215934, len(A), len(A2)))
    print('README     %d -> %d (%+d) rows %d -> %d' % (199573, nidx, nidx - 199573, len(B), len(B2)))
    print('ROW408 %d, ROW409 %d, M408 %d, M409 %d' % (nb(ROW408), nb(ROW409), nb(M408), nb(M409)))
    print('check join: ' + ('OK' if a2.split('\n')[267] == ROW408 else 'BAD'))

    if dry:
        print('DRY, no write')
        return
    assert nta == EXPECT_TAIL, nta
    assert nidx == EXPECT_IDX, nidx
    wr(TAIL, a2)
    wr(IDX, b2)
    print('written')


EXPECT_TAIL = 217839
EXPECT_IDX = 200612

if __name__ == '__main__':
    main()
