import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
RMAP = ROOT / 'docs/rounds/README.md'

TAIL_ROW = (
    '| 356 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 '
    '`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、'
    '`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、'
    '`docs/rounds/round-356.md`、`docs/rounds/sums-audit.md` | '
    '索引两页接上第 355 行（补记页表行二百零五 → 二百零六条、主索引份数句到'
    '「Round 36 到 Round 355，共三百二十份」）；站点三页一笔：map 补第 355 行、到 141,041，'
    '两段表后句一起推到 355 与 354，now 四卡换 355–352、台账句到 `round-355.md` / 三百二十份 / '
    '二百零六条 / 十六万五千零六十八字节 / 第 355 行、到 21,980，首页 `Latest` 补 R355 一段、到 63,101；'
    '四份描述型台账按现量口径收口到 464,056；末者建档 4,783，另在对账页表末补 R356 一行。'
    '这一轮的坑全在数枚数：索引新内容里 `462,524` 住三枚、核对单里住四枚、短链总账三页字节各住两枚、'
    '阅读地图 `49506a2` 住四枚，四处照一枚写都红；另记旧值在历史叙述里时不会归零。 |'
)

RM_TAIL = (
    ' Round 356 六笔数据、两仓：索引两页接上第 355 行、到 165,068 与 171,505（`4e26e44`），'
    '份数句到三百二十份；站点三页一笔到 141,041 / 21,980 / 63,101（`49506a2`），'
    'map 补第 355 行、两段表后句一起推到 355 与 354，now 四卡换 355–352；'
    '四份描述型台账按现量口径分两支收口到 464,056（`c8ea1ad` / `4cc4d5b`），'
    '建档 4,783（`e1ade29`），另在对账页表末补 R356 一行（`eb617b6`）。'
    '另记：这一轮四处红都是枚数——`462,524` 三枚与四枚、三页字节各两枚、`49506a2` 四枚；'
    '`62,556` 在导航审计里没有归零，因为历史条里还留着旧数。'
)

RM_ROW = (
    '| 356 | 2027-01-01 | [round-356.md](round-356.md) | '
    '索引两页接上第 355 行：补记页 163,981 → 165,068、主索引 170,472 → 171,505、份数句到三百二十份 | '
    '站点三页一笔：map 139,970 → 141,041、now 22,064 → 21,980、index 62,556 → 63,101；'
    '四份台账 102,718 / 65,216 / 107,962 / 62,055；十六页合计 464,056（现量口径） | '
    '`4e26e44` `49506a2` `c8ea1ad` `4cc4d5b` `e1ade29` `eb617b6` |'
)

# --- index-tail ---
s = TAIL.read_text()
b0 = len(s.encode())
assert b0 == 165068, b0
L = s.split('\n')
assert len(L) == 244
i = 214
assert L[i].startswith('| 355 | 站点 '), L[i][:20]
assert len(L[i].encode()) == 1086
assert L[i + 1] == ''
assert L[i + 2].startswith('> 订正')
assert TAIL_ROW.count('|') == 4, TAIL_ROW.count('|')
L.insert(i + 1, TAIL_ROW)
t = '\n'.join(L)
b1 = len(t.encode())
print('index-tail', b0, '->', b1, 'row', len(TAIL_ROW.encode()))
assert t.count('| 356 |') == 1
assert t.count('464,056') == 1
assert len(L) == 245

# --- rounds/README ---
r = RMAP.read_text()
c0 = len(r.encode())
assert c0 == 171505, c0
M = r.split('\n')
assert len(M) == 465
old = 'Round 36 到 Round 355，共三百二十份'
new = 'Round 36 到 Round 356，共三百二十一份'
assert M[18].count(old) == 1
M[18] = M[18].replace(old, new) + RM_TAIL
assert M[18].count('三百二十一份') == 1
assert M[18].count('三百二十份') == 1
j = 341
assert M[j].startswith('| 355 | 2027-01-01 |'), M[j][:20]
assert M[j - 1].startswith('| 354 |')
assert M[j + 1] == ''
assert RM_ROW.count('|') == 7, RM_ROW.count('|')
M.insert(j + 1, RM_ROW)
u = '\n'.join(M)
c1 = len(u.encode())
print('rounds/README', c0, '->', c1, 'row', len(RM_ROW.encode()), 'seg', len(RM_TAIL.encode()))
assert u.count('| 356 |') == 1
assert u.count('464,056') == 2
assert u.count('49506a2') == 3
assert len(M) == 466

if os.environ.get('DRY'):
    sys.exit(0)

TAIL.write_text(t)
RMAP.write_text(u)
