import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
MAIN = ROOT / 'docs/rounds/README.md'

ROW = (
    '| 352 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、'
    '`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、'
    '`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-352.md`、'
    '`docs/rounds/sums-audit.md` | 索引两页接上第 351 行（补记页表行二百零一 → 二百零二条、'
    '主索引份数句到「Round 36 到 Round 351，共三百一十六份」）；站点三页一笔：map 补第 351 行、'
    '到 136,669，两段表后句一起推到 351 与 350，now 四卡换 351–348、台账句到 `round-351.md` / '
    '三百一十六份 / 二百零二条 / 十六万零七字节 / 第 351 行、到 22,095，首页 `Latest` 补 R351 一段、'
    '到 60,762；四份描述型台账按现量口径收口到 457,460；末者建档 5,116，另在对账页表末补 R352 一行。'
    '这一轮的坑有四处：补记页的数据行只住四个管道、表头仍是五个，照表头写计数断言必红；首页新段'
    '自己引了一枚旧档案名，「旧名改指后全页归零」那条不再成立、真值是一；键入通道将「不照表头抄」'
    '的「抄」写成「拄」，两字同为三字节、只有 `cmp` 抓得到；台账里的旧短号漏换一处，靠 `git show` 读字才看见。 |'
)

SEG = (
    'Round 352 六笔数据、两仓：索引两页接上第 351 行、到 160,007 与 166,292（`6ea16b0`），份数句到'
    '三百一十六份；站点三页一笔到 136,669 / 22,095 / 60,762（`7f2579d`），map 补第 351 行、两段表后句'
    '一起推到 351 与 350，now 四卡换 351–348；四份描述型台账按现量口径分两支收口到 457,460'
    '（`d1c1ecb` / `71b095a`），建档 5,116（`8468478`），另在对账页表末补 R352 一行（`b7847b5`）。'
    '另记：首页末尾追加的新段自己引了旧档案名，于是「旧名改指后全页归零」这条老断言不再成立、真值是一，'
    '凡新段引用旧名，归零断言要先改数；键入通道将「抄」写成「拄」，两字同为三字节、`wc -c` 完全一样，'
    '只有 `cmp` 抓得到，处理是同路径带 blob sha 再推一笔改字形，不必重推整篇；补记页数据行自 R348 起'
    '只住四个管道、表头五个，份数句改到「三百一十六份」后「三百一十五份」仍住三枚，按一枚写必红。'
)

MROW = (
    '| 352 | 2027-01-01 | [round-352.md](round-352.md) | 索引两页接上第 351 行：补记页 159,003 → 160,007、'
    '主索引 165,087 → 166,292、份数句到三百一十六份 | 站点三页一笔：map 135,626 → 136,669、'
    'now 22,089 → 22,095、index 60,371 → 60,762；四份台账 96,171 / 63,120 / 106,268 / 60,164；'
    '十六页合计 457,460（现量口径） | `6ea16b0` `7f2579d` `d1c1ecb` `71b095a` `8468478` `b7847b5` |'
)

s = TAIL.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 160007, len(s.encode())
L = s.split('\n')
j = [k for k, l in enumerate(L) if l.startswith('| 351 | 站点 ')]
assert len(j) == 1, j
i = j[0]
assert L[i + 1] == ''
assert L[i + 2].startswith('> 订正')
assert len(ROW.encode()) > 900, len(ROW.encode())
L.insert(i + 1, ROW)
t = '\n'.join(L)
assert t.count('| 352 | 站点 ') == 1
assert t.endswith('\n')
print('tail', 160007, '->', len(t.encode()), 'row', len(ROW.encode()))

m = MAIN.read_text()
assert m.endswith('\n')
assert len(m.encode()) == 166292, len(m.encode())
assert m.count('三百一十六份') == 1
assert m.count('三百一十七份') == 0
M = m.split('\n')
assert M[18].startswith('Round 36 到 Round 351，共三百一十六份')
assert M[337].startswith('| 351 | 2027-01-01 |')
assert M[338] == ''
M[18] = M[18].replace('Round 351，共三百一十六份', 'Round 352，共三百一十七份')
M[18] = M[18] + ' ' + SEG
M.insert(338, MROW)
n = '\n'.join(M)
assert n.count('三百一十七份') == 1
assert n.count('三百一十六份') == 3, n.count('三百一十六份')
assert n.count('| 352 |') == 1
assert n.count('457,460') == 2, n.count('457,460')
assert n.endswith('\n')
print('main', 166292, '->', len(n.encode()), 'mrow', len(MROW.encode()), 'seg', len(SEG.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

TAIL.write_text(t)
MAIN.write_text(n)
