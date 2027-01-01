import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
MAIN = ROOT / 'docs/rounds/README.md'

ROW = ('| 346 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、'
       '`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、'
       '`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-346.md`、'
       '`docs/rounds/sums-audit.md` | 索引两页接上第 345 行（补记页表行一百九十六 → 一百九十七条、'
       '主索引份数句推到 Round 346 / 三百一十一份）；站点三页一笔：map 补第 345 行、到 130,035，'
       '两段表后句一起推到 345 与 344，now 四卡换 345–342、台账句到 `round-345.md` / 三百一十份 / '
       '一百九十六条 / 152,244 字节 / 第 345 行、到 22,079，首页 `Latest` 补 R345 一段、到 56,853；'
       '四份描述型台账按现量口径收口到 446,901；末者建档 3,514，另在对账页表末补 R346 一行。'
       '这一轮的坑有四处：补记页那行又长了四十九字节（1,325 对 1,276），行宽须现量；'
       'map 两段表后句尾锚仍落在同一句「落点与一句话都取自」上、两段各住一枚，按行号分开改后各验一枚；'
       'now 台账句这回反过来朝长里走、「十五万二千二百四十四」比「十五万零九百一十八」多一个汉字，'
       '净短七里有三字节出自它；「三百一十份」在主索引住两枚、补记页那行还住一枚，按一枚写会红。')

PARA = (' Round 346 六笔数据、两仓：索引两页接上第 345 行、到 152,244 与 158,689（`15bc61b`），'
        '份数句到三百一十份；站点三页一笔到 130,035 / 22,079 / 56,853（`6dadc28`），'
        'map 补第 345 行、两段表后句一起推到 345 与 344，now 四卡换 345–342；'
        '四份描述型台账按现量口径分两支收口到 446,901（`0520c51` / `d89fda0`），'
        '建档 3,514（`b6054d5`），另在对账页表末补 R346 一行（`4a748e4`）。'
        '另记：补记页那行又长四十九字节（1,325 对 1,276），行宽须现量；'
        'map 两段表后句尾锚同句、按行号分开改后各验一枚；'
        'now 台账句反过来朝长里走、净短七里有三字节出自它；'
        '「三百一十份」在主索引住两枚、补记页那行还住一枚。')

TROW = ('| 346 | 2027-01-01 | [round-346.md](round-346.md) | '
        '索引两页接上第 345 行：补记页 150,918 → 152,244、主索引 157,529 → 158,689、份数句到三百一十一份 | '
        '站点三页一笔：map 128,947 → 130,035、now 22,086 → 22,079、index 56,165 → 56,853；'
        '四份台账 86,083 / 59,507 / 102,340 / 56,163；十六页合计 446,901（现量口径） | '
        '`15bc61b` `6dadc28` `0520c51` `d89fda0` `b6054d5` `4a748e4` |')

t = TAIL.read_text()
assert t.endswith('\n')
assert len(t.encode()) == 152244, len(t.encode())
assert t.count('| 346 |') == 0
T = t.split('\n')
j = [k for k, l in enumerate(T) if l.startswith('| 345 | 站点 ')][0]
assert T[j + 1] == ''
assert T[j + 2].startswith('> 订正')
T.insert(j + 1, ROW)
t2 = '\n'.join(T)
assert t2.count('| 346 | 站点 ') == 1
assert t2.endswith('\n')

r = MAIN.read_text()
assert r.endswith('\n')
assert len(r.encode()) == 158689, len(r.encode())
assert r.count('| 346 |') == 0
assert r.count('三百一十份') == 2
assert r.count('三百一十一份') == 0
r = r.replace('Round 36 到 Round 345，共三百一十份', 'Round 36 到 Round 346，共三百一十一份', 1)
assert r.rstrip().endswith('到期需替换。</i></p>')
R = r.split('\n')
assert R[18].endswith('按两枚写会红。')
R[18] = R[18] + PARA
assert R[18].startswith('Round 36 到 Round 346，共三百一十一份')
k = [i for i, l in enumerate(R) if l.startswith('| 345 |')][0]
assert R[k + 1] == ''
R.insert(k + 1, TROW)
r2 = '\n'.join(R)
assert r2.count('| 346 |') == 1
assert r2.count('三百一十一份') == 2
assert r2.count('三百一十份') == 3
assert r2.endswith('\n')

print('tail', 152244, '->', len(t2.encode()), 'row', len(ROW.encode()))
print('main', 158689, '->', len(r2.encode()), 'para', len(PARA.encode()), 'trow', len(TROW.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

TAIL.write_text(t2)
MAIN.write_text(r2)
