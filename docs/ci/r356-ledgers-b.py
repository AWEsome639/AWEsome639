import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'

SITE_SEG = (
    '站点三页这一轮到 141,041 / 21,980 / 63,101（`49506a2`），十六页合计 464,056。'
    '`map.html` 接上第 355 行、两段表后句推到 355 与 354；`now.html` 四张卡换 355–352、'
    '台账句到第 355 行；`index.html` 的 `Latest` 补 R355 一段。'
)

IDX_SEG = (
    '索引两页这一轮接上第 355 行：补记页 163,981 → 165,068、主索引 170,472 → 171,505'
    '（`4e26e44`），份数句到三百二十份。'
)

NA_TAIL = (
    'Round 356 三页一笔、两仓次序照旧：`map.html` 接上第 355 行（新行 1,002 字节、连换行 1,003，'
    '两段表后句各续一句并推到 355 与 354），到 141,041；`now.html` 四张卡从 354–351 换到 355–352、'
    '新卡 485 换掉 351 那行 563、台账句短 6 字节，全页到 21,980；`index.html` 的 `Latest` 补 R355 一段'
    '与末句改指，到 63,101；三页 224,590 → 226,122，十六页 464,056。'
)

# --- reading-map ---
s = RM.read_text()
b0 = len(s.encode())
assert b0 == 107541, b0
L = s.split('\n')
assert len(L) == 452
assert 'Round 355' in L[4]
L[4] = L[4].replace('Round 355', 'Round 356', 1)
for i, old, new in [
    (12, ('62,556', '32e4393'), ('63,101', '49506a2')),
    (19, ('139,970', '32e4393'), ('141,041', '49506a2')),
    (20, ('22,064', '32e4393'), ('21,980', '49506a2')),
]:
    assert old[0] in L[i] and '32e4393' in L[i], i
    L[i] = L[i].replace(old[0], new[0], 1).replace('32e4393', new[1], 1)
assert '170,472 字节' in L[50] and '第 354 行' in L[50]
L[50] = L[50].replace('170,472', '171,505', 1).replace('第 354 行', '第 355 行', 1)
assert '163,981 字节' in L[51] and '二百零五条' in L[51] and '153–354' in L[51]
L[51] = (L[51].replace('163,981', '165,068', 1)
         .replace('二百零五条', '二百零六条', 1)
         .replace('153–354', '153–355', 1))
assert '第 354 行' in L[52]
L[52] = L[52].replace('第 354 行', '第 355 行', 1)
assert '101,095' in L[54] and '64,604' in L[54]
L[54] = L[54].replace('101,095', '102,718', 1).replace('64,604', '65,216', 1)
body = '\n'.join(L[:450]).rstrip('\n')
t = body + '\n\n' + SITE_SEG + '\n\n' + IDX_SEG + '\n\n'
b1 = len(t.encode())
print('reading-map', b0, '->', b1, 'site', len(SITE_SEG.encode()), 'idx', len(IDX_SEG.encode()))
assert t.endswith('\n\n')
assert t.count('49506a2') == 4
assert t.count('4e26e44') == 1
assert t.count('32e4393') == 1
assert t.count('464,056') == 1
assert t.count('462,524') == 1

# --- site-nav-audit ---
u = NA.read_text()
c0 = len(u.encode())
assert c0 == 61572, c0
N = u.split('\n')
assert len(N) == 213
assert N[10].startswith('| `index.html` | 62,556 |')
assert N[17].startswith('| `map.html` | 139,970 |')
assert N[17].endswith('R355 补第 354 行） |')
assert N[20].startswith('| `now.html` | 22,064 |')
assert N[55].endswith('R355 复算 462,524。')
assert N[210].startswith('Round 355 三页一笔')
N[10] = N[10].replace('62,556', '63,101', 1)
N[17] = (N[17].replace('139,970', '141,041', 1)
         .replace('R355 补第 354 行） |', 'R355 补第 354 行，R356 补第 355 行） |', 1))
N[20] = N[20].replace('22,064', '21,980', 1)
N[55] = N[55] + 'R356 复算 464,056。'
nb = '\n'.join(N[:-2]).rstrip('\n')
v = nb + '\n\n' + NA_TAIL + '\n\n'
c1 = len(v.encode())
print('site-nav-audit', c0, '->', c1, 'tail', len(NA_TAIL.encode()))
assert v.endswith('\n\n')
assert v.count('464,056') == 2
assert v.count('| `index.html` | 63,101 | 16 | — |') == 1
assert v.count('63,101') == 2
assert v.count('226,122') == 1
assert v.count('R356') == 2

if os.environ.get('DRY'):
    sys.exit(0)

RM.write_text(t)
NA.write_text(v)
