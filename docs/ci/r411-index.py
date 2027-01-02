# -*- coding: utf-8 -*-
"""Round 411 · 索引笔：补记页第 406、407 行与主索引表尾两行（记 R409、R410）。"""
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


ROW406 = ('| 406 | 站点 `map.html`、`now.html`、`index.html`、`ci/r409-site.py`、'
          '`.github/workflows/r409-site.yml`；主页 `docs/ci/r409-index.py`、'
          '`.github/workflows/r409-index.yml`、`docs/rounds/index-tail.md`、'
          '`docs/rounds/README.md`、`docs/rounds/round-409.md` | 这一轮将 R407、R408 欠下的索引与站点两笔补齐、'
          '末者建档：索引两页 212,183 / 197,551 → 214,047 / 198,549、份数句到三百七十份；'
          '站点三页 170,918 / 21,733 / 79,980 → 172,236 / 21,733 / 80,600，`map.html` 补第 403、404 行、'
          '表后句首数字与链尾一并推到第 404 行，`now.html` 四卡换 408–405、'
          '台账句到 `round-408.md` / 三百七十二份 / 第 405 行，`index.html` 的 `Latest` 续 R407、R408 两段 | '
          '两支载荷 `378898e`、`5d07940` 各挂一支 runner，索引数据 `11c6025`、站点数据 `03bd91e`；'
          '建档 4,805（`ef33362`，R410 订正后 4,939），`docs/rounds/` 到三百七十四份；'
          '十六页合计 510,565 → 512,503。 |')

ROW407 = ('| 407 | 主页 `docs/ci/r410-ledger-a.py`、`docs/ci/r410-ledger-b.py`、'
          '`.github/workflows/r410-ledgers.yml`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、'
          '`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/sums-audit.md`、'
          '`docs/rounds/round-410.md` | 这一轮将五份描述型台账对齐到 R409 截面，站点正文一个字节未动：'
          '核对单 151,753 → 153,925（新起 `### Round 409` 章，章头三十六到三十七）、'
          '短链总账 82,968 → 83,718、阅读地图 124,919 → 125,490、导航审计 82,415 → 83,188、'
          '对账页 7,767 → 7,840，另将时点句、页表三行短号 `03bd91e`、五层表与落点行一并推到现量 | '
          '两支载荷与一支 runner 同一笔 `2d08aa7`，五文件一笔落库 `f19ef80`（五份合计 449,822 → 454,161）；'
          '建档 4,571（`3cff89a`），`docs/rounds/` 到三百七十五份；十六页合计仍 512,503。 |')

M406 = ('| 406 | 2027-01-02 | [round-409.md](round-409.md) | 将 R407、R408 欠下的索引与站点两笔补齐：'
        '索引两页 212,183 / 197,551 → 214,047 / 198,549、份数句到三百七十份；'
        '站点三页 170,918 / 21,733 / 79,980 → 172,236 / 21,733 / 80,600，`map.html` 补第 403、404 行并续链尾、'
        '`now.html` 四卡换 408–405、`index.html` 续 R407 与 R408 两段 | 两支载荷加两支 runner，'
        '数据两笔落库（`11c6025` / `03bd91e`）；建档 4,805（`ef33362`，R410 订正后 4,939）；'
        '十六页合计 510,565 → 512,503 |')

M407 = ('| 407 | 2027-01-02 | [round-410.md](round-410.md) | 将五份描述型台账对齐到 R409 截面：'
        '核对单 151,753 → 153,925（章头三十六到三十七）、短链总账 82,968 → 83,718、阅读地图 124,919 → 125,490、'
        '导航审计 82,415 → 83,188、对账页 7,767 → 7,840 | 两支载荷与一支 runner 同一笔（`2d08aa7`），'
        '五文件一笔落库（`f19ef80`）；建档 4,571（`3cff89a`）；站点正文未动，十六页合计仍 512,503 |')

OLD_CNT = 'Round 36 到 Round 404，共三百七十份'
NEW_CNT = 'Round 36 到 Round 406，共三百七十二份'

HAS_406 = '| 406 | 站点 `map.html`'


def main():
    dry = os.environ.get('DRY') == '1'
    a = rd(TAIL)
    b = rd(IDX)
    assert nb(a) == 214047, nb(a)
    assert nb(b) == 198549, nb(b)
    A = a.split('\n')
    B = b.split('\n')
    assert len(A) == 294, len(A)
    assert A[264].startswith('| 405 | 主页 `docs/ci/r408-ledger-a.py`'), A[264][:40]
    assert A[265] == '' and A[266].startswith('> 订正（Round 284）'), (A[265], A[266][:20])
    assert A.count('') and nb(A[264]) == 908, nb(A[264])
    assert B[391].startswith('| 405 | 2027-01-02 | [round-408.md]'), B[391][:40]
    assert B[392] == ''
    assert B[18].count(OLD_CNT) == 1, B[18].count(OLD_CNT)
    assert a.count('| 406 |') == 0 and b.count('| 406 | 2027-') == 0

    A2 = A[:265] + [ROW406, ROW407] + A[265:]
    a2 = '\n'.join(A2)
    B2 = B[:392] + [M406, M407] + B[392:]
    b2 = '\n'.join(B2)
    b2 = b2.replace(OLD_CNT, NEW_CNT)

    nta = nb(a2)
    nidx = nb(b2)
    print('index-tail %d -> %d (%+d) rows %d -> %d' % (214047, nta, nta - 214047, len(A), len(A2)))
    print('README     %d -> %d (%+d) rows %d -> %d' % (198549, nidx, nidx - 198549, len(B), len(B2)))
    print('ROW406 %d, ROW407 %d, M406 %d, M407 %d' % (nb(ROW406), nb(ROW407), nb(M406), nb(M407)))
    print('check join: ' + ('OK' if a2.split('\n')[265] == ROW406 else 'BAD'))

    if dry:
        print('DRY, no write')
        return
    assert nta == EXPECT_TAIL, nta
    assert nidx == EXPECT_IDX, nidx
    wr(TAIL, a2)
    wr(IDX, b2)
    print('written')


EXPECT_TAIL = 215934
EXPECT_IDX = 199573

if __name__ == '__main__':
    main()
