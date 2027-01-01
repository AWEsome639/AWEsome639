import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'

SITE_SEG = (
    '站点三页这一轮到 142,092 / 21,932 / 63,672（`905f6b6`），十六页合计 465,630。'
    '`map.html` 接上第 356 行、两段表后句推到 356 与 355；`now.html` 四张卡换 356–353、'
    '台账句到第 356 行；`index.html` 的 `Latest` 补 R356 一段。'
)

IDX_SEG = (
    '索引两页这一轮接上第 356 行：补记页 165,068 → 166,188、主索引 171,505 → 172,602'
    '（`a576243`），份数句到三百二十一份。'
)

NA_TAIL = (
    'Round 357 三页一笔、两仓次序照旧：`map.html` 接上第 356 行（新行 982 字节、连换行 983，'
    '两段表后句各续一句并推到 356 与 355），到 142,092；`now.html` 四张卡从 355–352 换到 356–353、'
    '新卡 482 换掉 352 那行 536、台账句长 6 字节，全页到 21,932；`index.html` 的 `Latest` 补 R356 一段'
    '与末句改指，到 63,672；三页 226,122 → 227,696，十六页 465,630。'
)

# --- reading-map ---
s = RM.read_text()
b0 = len(s.encode())
assert b0 == 107962, b0
L = s.split('\n')
assert len(L) == 456
assert 'Round 356' in L[4]
L[4] = L[4].replace('Round 356', 'Round 357', 1)
for i, oldv, newv in [(12, '63,101', '63,672'), (19, '141,041', '142,092'), (20, '21,980', '21,932')]:
    assert oldv in L[i] and '49506a2' in L[i], i
    L[i] = L[i].replace(oldv, newv, 1).replace('49506a2', '905f6b6', 1)
assert '171,505 字节' in L[50] and '第 355 行' in L[50]
L[50] = L[50].replace('171,505', '172,602', 1).replace('第 355 行', '第 356 行', 1)
assert '165,068 字节' in L[51] and '二百零六条' in L[51] and '153–355' in L[51]
L[51] = (L[51].replace('165,068', '166,188', 1)
         .replace('二百零六条', '二百零七条', 1)
         .replace('153–355', '153–356', 1))
assert '第 355 行' in L[52]
L[52] = L[52].replace('第 355 行', '第 356 行', 1)
assert '102,718' in L[54] and '65,216' in L[54]
L[54] = L[54].replace('102,718', '104,162', 1).replace('65,216', '65,824', 1)
body = '\n'.join(L[:454]).rstrip('\n')
t = body + '\n\n' + SITE_SEG + '\n\n' + IDX_SEG + '\n\n'
b1 = len(t.encode())
print('reading-map', b0, '->', b1, 'site', len(SITE_SEG.encode()), 'idx', len(IDX_SEG.encode()))
assert t.endswith('\n\n')
assert t.count('905f6b6') == 4
assert t.count('a576243') == 1
assert t.count('49506a2') == 1
assert t.count('465,630') == 1
assert t.count('464,056') == 1

# --- site-nav-audit ---
u = NA.read_text()
c0 = len(u.encode())
assert c0 == 62055, c0
N = u.split('\n')
assert len(N) == 215
assert N[10].startswith('| `index.html` | 63,101 |')
assert N[17].startswith('| `map.html` | 141,041 |')
assert N[17].endswith('R356 补第 355 行） |')
assert N[20].startswith('| `now.html` | 21,980 |')
assert N[55].endswith('R356 复算 464,056。')
assert N[212].startswith('Round 356 三页一笔')
N[10] = N[10].replace('63,101', '63,672', 1)
N[17] = (N[17].replace('141,041', '142,092', 1)
         .replace('R356 补第 355 行） |', 'R356 补第 355 行，R357 补第 356 行） |', 1))
N[20] = N[20].replace('21,980', '21,932', 1)
N[55] = N[55] + 'R357 复算 465,630。'
nb = '\n'.join(N[:-2]).rstrip('\n')
v = nb + '\n\n' + NA_TAIL + '\n\n'
c1 = len(v.encode())
print('site-nav-audit', c0, '->', c1, 'tail', len(NA_TAIL.encode()))
assert v.endswith('\n\n')
assert v.count('465,630') == 2
assert v.count('| `index.html` | 63,672 | 16 | — |') == 1
assert v.count('227,696') == 1
assert v.count('R357') == 2

if os.environ.get('DRY'):
    sys.exit(0)

RM.write_text(t)
NA.write_text(v)
