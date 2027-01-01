import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
RMAP = ROOT / 'docs/rounds/README.md'

TAIL_ROW = (
    '| 355 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 '
    '`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、'
    '`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、'
    '`docs/rounds/round-355.md`、`docs/rounds/sums-audit.md` | '
    '索引两页接上第 354 行（补记页表行二百零四 → 二百零五条、主索引份数句到'
    '「Round 36 到 Round 354，共三百一十九份」）；站点三页一笔：map 补第 354 行、到 139,970，'
    '两段表后句一起推到 354 与 353，now 四卡换 354–351、台账句到 `round-354.md` / 三百一十九份 / '
    '二百零五条 / 十六万三千九百八十一字节 / 第 354 行、到 22,064，首页 `Latest` 补 R354 一段、到 62,556；'
    '四份描述型台账按现量口径收口到 462,524；末者建档 4,566，另在对账页表末补 R355 一行。'
    '这一轮的坑只一处：短链总账里 `460,894` 与 `462,524` 改前各住两枚（一在上一轮末段、一在本轮新段），'
    '先按一枚写、再按三枚改都红，第三回现量才定数。 |'
)

RM_TAIL = (
    ' Round 355 六笔数据、两仓：索引两页接上第 354 行、到 163,981 与 170,472（`802dea9`），'
    '份数句到三百一十九份；站点三页一笔到 139,970 / 22,064 / 62,556（`32e4393`），'
    'map 补第 354 行、两段表后句一起推到 354 与 353，now 四卡换 354–351；'
    '四份描述型台账按现量口径分两支收口到 462,524（`5bf5bb2` / `3426e1b`），'
    '建档 4,566（`44b93c6`），另在对账页表末补 R355 一行（`5ce0dbc`）。'
    '另记：短链总账里 `460,894` 与 `462,524` 改前各住两枚，照一枚写、照三枚改都红；其余五笔一次过。'
)

RM_ROW = (
    '| 355 | 2027-01-01 | [round-355.md](round-355.md) | '
    '索引两页接上第 354 行：补记页 162,700 → 163,981、主索引 169,186 → 170,472、份数句到三百一十九份 | '
    '站点三页一笔：map 138,862 → 139,970、now 22,082 → 22,064、index 62,016 → 62,556；'
    '四份台账 101,095 / 64,604 / 107,541 / 61,572；十六页合计 462,524（现量口径） | '
    '`802dea9` `32e4393` `5bf5bb2` `3426e1b` `44b93c6` `5ce0dbc` |'
)

# --- index-tail ---
s = TAIL.read_text()
b0 = len(s.encode())
assert b0 == 163981, b0
L = s.split('\n')
assert len(L) == 243
i = 213
assert L[i].startswith('| 354 | 站点 '), L[i][:20]
assert len(L[i].encode()) == 1280
assert L[i + 1] == ''
assert L[i + 2].startswith('> 订正')
assert TAIL_ROW.count('|') == 4, TAIL_ROW.count('|')
L.insert(i + 1, TAIL_ROW)
t = '\n'.join(L)
b1 = len(t.encode())
print('index-tail', b0, '->', b1, 'row', len(TAIL_ROW.encode()))
assert t.count('| 355 |') == 1
assert len(L) == 244

# --- rounds/README ---
r = RMAP.read_text()
c0 = len(r.encode())
assert c0 == 170472, c0
M = r.split('\n')
assert len(M) == 464
old = 'Round 36 到 Round 354，共三百一十九份'
new = 'Round 36 到 Round 355，共三百二十份'
assert M[18].count(old) == 1
assert M[18].count('三百一十八份') == 1
M[18] = M[18].replace(old, new) + RM_TAIL
assert M[18].count('三百一十八份') == 1
assert M[18].count('三百一十九份') == 1
assert M[18].count('三百二十份') == 1
j = 340
assert M[j].startswith('| 355 |') is False
assert M[j].startswith('| 354 | 2027-01-01 |'), M[j][:20]
assert M[j - 1].startswith('| 353 |')
assert M[j + 1] == ''
assert RM_ROW.count('|') == 7, RM_ROW.count('|')
M.insert(j + 1, RM_ROW)
u = '\n'.join(M)
c1 = len(u.encode())
print('rounds/README', c0, '->', c1, 'row', len(RM_ROW.encode()), 'seg', len(RM_TAIL.encode()))
assert u.count('| 355 |') == 1
assert u.count('462,524') == 3
assert u.count('32e4393') == 2
assert len(M) == 465

if os.environ.get('DRY'):
    sys.exit(0)

TAIL.write_text(t)
RMAP.write_text(u)
