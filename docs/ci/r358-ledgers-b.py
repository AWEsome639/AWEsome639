import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / 'docs/reading-map.md'
NV = ROOT / 'docs/site-nav-audit.md'

SEG_SITE = (
    'Round 358 三页一笔、两仓次序照旧：`map.html` 接上第 357 行（新行 1,002 字节、连换行 1,003，'
    '两段表后句各续一句并推到 357 与 356），到 143,163；`now.html` 四张卡从 356–353 换到 357–354、'
    '新卡 486 换掉 353 那行 556、台账句由 406 到 406，全页到 21,862；`index.html` 的 `Latest` '
    '补 R357 一段与末句改指，到 64,365；三页 227,696 → 229,390，十六页 467,324。'
)
SEG_IDX = (
    '索引两页这一轮接上第 357 行：补记页 166,188 → 167,243、主索引 172,602 → 173,688（`3c9e738`），'
    '份数句到三百二十二份。'
)
NV_TOP = (
    'Round 358 三页一笔、两仓次序照旧：`map.html` 接上第 357 行（新行 1,002 字节、连换行 1,003，'
    '两段表后句各续一句并推到 357 与 356），到 143,163；`now.html` 四张卡从 356–353 换到 357–354、'
    '新卡 486 换掉 353 那行 556、台账句由 406 到 406，全页到 21,862；`index.html` 的 `Latest` '
    '补 R357 一段与末句改指，到 64,365；三页 227,696 → 229,390。'
)

# --- reading-map ---
r = RM.read_text()
b0 = len(r.encode())
assert b0 == 108386, b0
L = r.split('\n')
assert len(L) == 460
assert '（Round 357）' in L[4]
assert L[12] == '| 首页 | `index.html` | 63,672 | `905f6b6` | 自我介绍、精选入口、By the numbers 那一组数字、三个入口各接什么人，与通向其余各页的索引 |', L[12]
assert L[19].startswith('| Map | `map.html` | 142,092 | `905f6b6` |')
assert L[20].startswith('| Now | `now.html` | 21,932 | `905f6b6` |')
assert '172,602 字节' in L[50] and '止于第 356 行' in L[50]
assert '166,188 字节' in L[51] and '二百零七条' in L[51] and '153–356' in L[51]
assert '表体止于第 356 行' in L[52], L[52]
assert '104,162 字节' in L[54] and '65,824' in L[54]
assert L[455].startswith('站点三页这一轮到 142,092 / 21,932 / 63,672（`905f6b6`）')
assert L[456] == ''
assert L[457].startswith('索引两页这一轮接上第 356 行：')

L[4] = L[4].replace('（Round 357）', '（Round 358）', 1)
L[12] = L[12].replace('63,672', '64,365', 1).replace('`905f6b6`', '`b4ebd37`')
L[19] = L[19].replace('142,092', '143,163', 1).replace('`905f6b6`', '`b4ebd37`')
L[20] = L[20].replace('21,932', '21,862', 1).replace('`905f6b6`', '`b4ebd37`')
L[50] = L[50].replace('172,602 字节', '173,688 字节', 1).replace('止于第 356 行', '止于第 357 行', 1)
L[51] = L[51].replace('166,188 字节', '167,243 字节', 1).replace('二百零七条', '二百零八条', 1).replace('153–356', '153–357', 1)
L[52] = L[52].replace('表体止于第 356 行', '表体止于第 357 行', 1)
L[54] = L[54].replace('104,162 字节', '105,657 字节', 1).replace('65,824', '66,436', 1)

body = '\n'.join(L[:458]).rstrip('\n')
out = body + '\n\n' + SEG_SITE + '\n\n' + SEG_IDX + '\n\n'
b1 = len(out.encode())
print('reading-map', b0, '->', b1, 'site', len(SEG_SITE.encode()), 'idx', len(SEG_IDX.encode()))
assert out.count('`b4ebd37`') == 3
assert out.count('`905f6b6`') == 1
assert out.count('143,163') == 2
assert out.count('21,862') == 2
assert out.count('64,365') == 2
assert out.count('467,324') == 1
assert out.count('465,630') == 1
assert out.count('229,390') == 1
assert out.count('227,696') == 1
assert out.endswith('份数句到三百二十二份。\n\n')
print('rm lines', len(out.split('\n')))

# --- site-nav-audit ---
v = NV.read_text()
c0 = len(v.encode())
assert c0 == 62534, c0
M = v.split('\n')
assert len(M) == 217
assert M[10] == '| `index.html` | 63,672 | 16 | — |', M[10]
assert M[17].startswith('| `map.html` | 142,092 | 12 | — （')
assert M[17].endswith('R357 补第 356 行） |'), M[17][-40:]
assert M[20] == '| `now.html` | 21,932 | 11 | — （首页写作 `./`） |', M[20]
assert M[55].endswith('R357 复算 465,630。')
assert M[213] == ''
assert M[214].startswith('Round 357 三页一笔、两仓次序照旧：')
assert M[215] == '' and M[216] == ''

M[10] = '| `index.html` | 64,365 | 16 | — |'
M[17] = M[17].replace('| 142,092 |', '| 143,163 |', 1).replace(
    'R357 补第 356 行）', 'R357 补第 356 行，R358 补第 357 行）', 1)
M[20] = '| `now.html` | 21,862 | 11 | — （首页写作 `./`） |'
M[55] = M[55] + 'R358 复算 467,324。'
M2 = M[:215] + [NV_TOP] + M[215:]

w = '\n'.join(M2)
c1 = len(w.encode())
print('site-nav-audit', c0, '->', c1, 'top', len(NV_TOP.encode()))
assert len(M2) == 218
assert w.count('467,324') == 1
assert w.count('465,630') == 2
assert w.count('143,163') == 2
assert w.count('21,862') == 2
assert w.count('64,365') == 2
assert w.count('R358 补第 357 行）') == 1
assert w.count('229,390') == 1
assert w.endswith('三页 227,696 → 229,390。\n\n')

if os.environ.get('DRY'):
    sys.exit(0)

RM.write_text(out)
NV.write_text(w)
