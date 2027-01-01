import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

TAIL_ROW = (
    '| 351 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、'
    '`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、'
    '`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-351.md`、'
    '`docs/rounds/sums-audit.md` | 索引两页接上第 350 行（补记页表行二百 → 二百零一条、'
    '主索引份数句到「Round 36 到 Round 350，共三百一十五份」）；站点三页一笔：map 补第 350 行、'
    '到 135,626，两段表后句一起推到 350 与 349，now 四卡换 350–347、台账句到 `round-350.md` / '
    '三百一十五份 / 二百零一条 / 159,003 字节 / 第 350 行、到 22,089，首页 `Latest` 补 R350 一段、'
    '到 60,371；四份描述型台账按现量口径收口到 456,020；末者建档 4,597，另在对账页表末补 R351 一行。'
    '这一轮的坑有一处：补记页的数据行自 R348 起改成三列写法、只住四个管道，表头仍是五个，'
    '照表头写断言必红。 |'
)

MAIN_ROW = (
    '| 351 | 2027-01-01 | [round-351.md](round-351.md) | 索引两页接上第 350 行：'
    '补记页 157,659 → 159,003、主索引 163,704 → 165,087、份数句到三百一十五份 | '
    '站点三页一笔：map 134,485 → 135,626、now 22,069 → 22,089、index 59,655 → 60,371；'
    '四份台账 94,741 / 62,534 / 105,614 / 59,699；十六页合计 456,020（现量口径） | '
    '`5c5286d` `8479ce2` `f2ad297` `41aa3ee` `aeb1f9d` `4332b62` |'
)

MAIN_TAIL = (
    ' Round 351 六笔数据、两仓：索引两页接上第 350 行、到 159,003 与 165,087（`5c5286d`），'
    '份数句到三百一十五份；站点三页一笔到 135,626 / 22,089 / 60,371（`8479ce2`），'
    'map 补第 350 行、两段表后句一起推到 350 与 349，now 四卡换 350–347；'
    '四份描述型台账按现量口径分两支收口到 456,020（`f2ad297` / `41aa3ee`），'
    '建档 4,597（`aeb1f9d`），另在对账页表末补 R351 一行（`4332b62`）。'
    '另记：补记页的数据行自 R348 起是三列写法、只住四个管道，表头仍是五个，'
    '计数断言照表头写必红；`map.html` 两段表后句本轮不同句（350 与 349），'
    '各续 34 字节合 68，对两段做「相等/不等」断言都不可靠，只能各验各的锚串。'
)

# ---- 1) index-tail.md
p = ROOT / 'docs/rounds/index-tail.md'
s = p.read_text()
assert s.endswith('\n')
old_tail = len(s.encode())
assert old_tail == 159003, old_tail
L = s.split('\n')
i = [k for k, l in enumerate(L) if l.startswith('| 350 | 站点 ')]
assert len(i) == 1, i
j = i[0]
assert L[j + 1] == ''
assert L[j + 2].startswith('> 订正（Round 284）')
assert L[j].count('|') == 4
L.insert(j + 1, TAIL_ROW)
assert TAIL_ROW.count('|') == 4
out = '\n'.join(L)
assert out.count('| 351 |') == 1
assert out.endswith('\n')
print('index-tail', old_tail, '->', len(out.encode()), 'row', len(TAIL_ROW.encode()))

# ---- 2) rounds/README.md
q = ROOT / 'docs/rounds/README.md'
t = q.read_text()
assert t.endswith('\n')
old_main = len(t.encode())
assert old_main == 165087, old_main
OLD = 'Round 36 到 Round 350，共三百一十五份'
NEW = 'Round 36 到 Round 351，共三百一十六份'
assert t.count(OLD) == 1
M = t.split('\n')
k = [x for x, l in enumerate(M) if OLD in l]
assert len(k) == 1, k
M[k[0]] = M[k[0]].replace(OLD, NEW) + MAIN_TAIL
r = [x for x, l in enumerate(M) if l.startswith('| 350 | 2027-01-01')]
assert len(r) == 1, r
assert M[r[0] + 1] == ''
assert M[r[0]].count('|') == 7
M.insert(r[0] + 1, MAIN_ROW)
out2 = '\n'.join(M)
assert out2.count('| 351 |') == 1
assert out2.count('三百一十六份') == 1
assert out2.count('三百一十五份') == 3
assert out2.endswith('\n')
print('rounds/README', old_main, '->', len(out2.encode()), 'tablerow', len(MAIN_ROW.encode()), 'tail', len(MAIN_TAIL.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

p.write_text(out)
q.write_text(out2)
