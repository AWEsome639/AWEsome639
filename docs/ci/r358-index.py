import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
RMAP = ROOT / 'docs/rounds/README.md'

TAIL_ROW = (
    '| 357 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 '
    '`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、'
    '`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、'
    '`docs/rounds/round-357.md`、`docs/rounds/sums-audit.md` | '
    '索引两页接上第 356 行（补记页表行二百零六 → 二百零七条、主索引份数句到'
    '「Round 36 到 Round 356，共三百二十一份」）；站点三页一笔：map 补第 356 行、到 142,092，'
    '两段表后句一起推到 356 与 355，now 四卡换 356–353、台账句到 `round-356.md` / 三百二十一份 / '
    '二百零七条 / 十六万六千一百八十八字节 / 第 356 行、到 21,932，首页 `Latest` 补 R356 一段、到 63,672；'
    '四份描述型台账按现量口径收口到 465,630；末者建档 4,576，另在对账页表末补 R357 一行。'
    '这一轮两处红：索引新段自己又提了一次「三百二十份」，归零断言真值是一；主索引里 `49506a2` '
    '真值三（段里两处、表行一处）。 |'
)

RM_TAIL = (
    ' Round 357 六笔数据、两仓：索引两页接上第 356 行、到 166,188 与 172,602（`a576243`），'
    '份数句到三百二十一份；站点三页一笔到 142,092 / 21,932 / 63,672（`905f6b6`），'
    'map 补第 356 行、两段表后句一起推到 356 与 355，now 四卡换 356–353；'
    '四份描述型台账按现量口径分两支收口到 465,630（`96ab4e0` / `717d576`），'
    '建档 4,576（`3f4ad646`），另在对账页表末补 R357 一行（`68c9b54`）。'
    '另记：这一轮两处红都是「新段自己复述旧常数」——`三百二十份` 归零断言不成立、`49506a2` 住三枚；'
    '写归零断言前先把新段算进去。'
)

RM_ROW = (
    '| 357 | 2027-01-01 | [round-357.md](round-357.md) | '
    '索引两页接上第 356 行：补记页 165,068 → 166,188、主索引 171,505 → 172,602、份数句到三百二十一份 | '
    '站点三页一笔：map 141,041 → 142,092、now 21,980 → 21,932、index 63,101 → 63,672；'
    '四份台账 104,162 / 65,824 / 108,386 / 62,534；十六页合计 465,630（现量口径） | '
    '`a576243` `905f6b6` `96ab4e0` `717d576` `3f4ad646` `68c9b54` |'
)

# --- index-tail ---
s = TAIL.read_text()
b0 = len(s.encode())
assert b0 == 166188, b0
L = s.split('\n')
assert len(L) == 245
i = 215
assert L[i].startswith('| 356 | 站点 '), L[i][:20]
assert len(L[i].encode()) == 1119
assert L[i + 1] == ''
assert L[i + 2].startswith('> 订正')
assert TAIL_ROW.count('|') == 4, TAIL_ROW.count('|')
L.insert(i + 1, TAIL_ROW)
t = '\n'.join(L)
b1 = len(t.encode())
print('index-tail', b0, '->', b1, 'row', len(TAIL_ROW.encode()))
assert t.count('| 357 |') == 1
assert t.count('465,630') == 1
assert len(L) == 246

# --- rounds/README ---
r = RMAP.read_text()
c0 = len(r.encode())
assert c0 == 172602, c0
M = r.split('\n')
assert len(M) == 466
old = 'Round 36 到 Round 356，共三百二十一份'
new = 'Round 36 到 Round 357，共三百二十二份'
assert M[18].count(old) == 1
M[18] = M[18].replace(old, new) + RM_TAIL
j = 342
assert M[j].startswith('| 356 | 2027-01-01 |'), M[j][:20]
assert M[j - 1].startswith('| 355 |')
assert M[j + 1] == ''
assert RM_ROW.count('|') == 7, RM_ROW.count('|')
M.insert(j + 1, RM_ROW)
u = '\n'.join(M)
c1 = len(u.encode())
print('rounds/README', c0, '->', c1, 'row', len(RM_ROW.encode()), 'seg', len(RM_TAIL.encode()))
assert u.count('| 357 |') == 1
assert u.count('465,630') == 2
assert u.count('905f6b6') == 2
assert u.count('三百二十二份') == 1
assert u.count('三百二十一份') == 2
assert u.count('三百二十份') == 3
assert len(M) == 467

if os.environ.get('DRY'):
    sys.exit(0)

TAIL.write_text(t)
RMAP.write_text(u)
