import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'

SITE = (
    '站点三页这一轮到 144,296 / 21,809 / 65,134（`14c94df`），十六页合计 469,173。'
    '`map.html` 接上第 358 行、两段表后句推到 358 与 357；`now.html` 四张卡换 358–355、'
    '台账句到第 358 行；`index.html` 的 `Latest` 续 R358 段、末行改指 `round-358`；'
    '三页 229,390 → 231,239。'
)
IDX = (
    '索引两页这一轮接上第 357 行：补记页 167,243 → 168,386、主索引 173,688 → 175,021'
    '（`d2554d7`），份数句到三百二十三份。'
)

s = RM.read_text()
b0 = len(s.encode())
assert b0 == 108983, b0
L = s.split('\n')
assert len(L) == 464
assert L[4].count('Round 358') == 1
L[4] = L[4].replace('Round 358', 'Round 359')
assert L[12].count('64,365') == 1 and L[12].count('`b4ebd37`') == 1
L[12] = L[12].replace('64,365', '65,134').replace('`b4ebd37`', '`14c94df`')
assert L[19].count('143,163') == 1 and L[19].count('`b4ebd37`') == 1
L[19] = L[19].replace('143,163', '144,296').replace('`b4ebd37`', '`14c94df`')
assert L[20].count('21,862') == 1 and L[20].count('`b4ebd37`') == 1
L[20] = L[20].replace('21,862', '21,809').replace('`b4ebd37`', '`14c94df`')
for i, a, b in ((50, '173,688', '175,021'), (51, '167,243', '168,386'),
                (54, '105,657', '107,192'), (54, '66,436', '67,089')):
    assert L[i].count(a) == 1, (i, a)
    L[i] = L[i].replace(a, b)
L[50] = L[50].replace('止于第 357 行', '止于第 358 行')
assert L[51].count('二百零八条') == 1 and L[51].count('153–357') == 1
L[51] = L[51].replace('二百零八条', '二百零九条').replace('153–357', '153–358')
L[52] = L[52].replace('止于第 357 行', '止于第 358 行')
out = '\n'.join(L[:462]).rstrip('\n') + '\n\n' + SITE + '\n\n' + IDX + '\n\n'
b1 = len(out.encode())
print('reading-map', b0, '->', b1, 'site', len(SITE.encode()), 'idx', len(IDX.encode()))
assert out.count('469,173') == 1
assert out.count('231,239') == 1
assert out.count('467,324') == 1
assert out.count('229,390') == 2
assert out.count('64,365') == 1
assert out.count('143,163') == 1
assert out.count('21,862') == 1
assert out.count('`14c94df`') == 4
assert out.count('Round 359') == 1

t = NA.read_text()
c0 = len(t.encode())
assert c0 == 62999, c0
M = t.split('\n')
assert len(M) == 218
assert M[10] == '| `index.html` | 64,365 | 16 | — |', M[10]
M[10] = M[10].replace('64,365', '65,134')
assert M[17].count('143,163') == 1
M[17] = M[17].replace('143,163', '144,296')
assert M[17].endswith('R358 补第 357 行） |')
M[17] = M[17].replace('R358 补第 357 行） |', 'R358 补第 357 行，R359 补第 358 行） |')
assert M[20] == '| `now.html` | 21,862 | 11 | — （首页写作 `./`） |', M[20]
M[20] = M[20].replace('21,862', '21,809')
assert M[55].endswith('R358 复算 467,324。')
M[55] = M[55] + 'R359 复算 469,173。'

NOTE = (
    'Round 359 三页一笔、两仓次序照旧：`map.html` 接上第 358 行（新行 1,064 字节、连换行 1,065，'
    '两段表后句各续一句并推到 358 与 357），到 144,296；`now.html` 四张卡从 357–354 换到 358–355、'
    '新卡 485 换掉 354 那行 538、台账句由 406 到 406，全页到 21,809；`index.html` 的 `Latest` '
    '补 R358 一段与末句改指，到 65,134；三页 229,390 → 231,239。'
)
M = M[:216] + [NOTE] + M[216:]
out2 = '\n'.join(M)
c1 = len(out2.encode())
print('site-nav-audit', c0, '->', c1, 'note', len(NOTE.encode()), 'lines', len(M))
assert len(M) == 219
assert out2.count('469,173') == 1
assert out2.count('467,324') == 1
assert out2.count('65,134') == 2
assert out2.count('144,296') == 2
assert out2.count('21,809') == 2

if os.environ.get('DRY'):
    sys.exit(0)

RM.write_text(out)
NA.write_text(out2)
