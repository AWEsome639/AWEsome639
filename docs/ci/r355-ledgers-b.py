import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'

RM_SITE = '站点三页这一轮到 139,970 / 22,064 / 62,556（`32e4393`），十六页合计 462,524。`map.html` 接上第 354 行、两段表后句推到 354 与 353；`now.html` 四张卡换 354–351、台账句到第 354 行；`index.html` 的 `Latest` 补 R354 一段。'
RM_IDX = '索引两页这一轮接上第 354 行：补记页 162,700 → 163,981、主索引 169,186 → 170,472（`802dea9`），份数句到三百一十九份。'

NA_LAST = 'Round 355 三页一笔、两仓次序照旧：`map.html` 接上第 354 行（新行 1,039 字节、连换行 1,040，两段表后句各续一句并推到 354 与 353），`now.html` 四张卡从 353–350 换到 354–351、新卡 538 换掉 350 那行 565、台账句长 9 字节，全页到 22,064，`index.html` 的 `Latest` 补 R354 一段与末句改指，到 62,556；三页 222,960 → 224,590，十六页 462,524。'

s = RM.read_text()
assert s.endswith('\n\n')
m0 = len(s.encode())
assert m0 == 107116, m0
L = s.split('\n')
assert len(L) == 448
assert s.count('（Round 354）') == 1
assert L[12].startswith('| 首页 | `index.html` | 62,016 | `0afd6d0` |')
assert L[19].startswith('| Map | `map.html` | 138,862 | `0afd6d0` |')
assert L[20].startswith('| Now | `now.html` | 22,082 | `0afd6d0` |')
assert s.count('`0afd6d0`') == 4
assert s.count('169,186 字节') == 1 and s.count('162,700 字节') == 1
assert s.count('99,460') == 1 and s.count('64,109') == 1
L[4] = L[4].replace('（Round 354）', '（Round 355）', 1)
L[12] = L[12].replace('62,016 | `0afd6d0`', '62,556 | `32e4393`', 1)
L[19] = L[19].replace('138,862 | `0afd6d0`', '139,970 | `32e4393`', 1)
L[20] = L[20].replace('22,082 | `0afd6d0`', '22,064 | `32e4393`', 1)
L[50] = L[50].replace('169,186 字节', '170,472 字节', 1).replace('表体止于第 353 行', '表体止于第 354 行', 1)
L[51] = L[51].replace('162,700 字节', '163,981 字节', 1).replace('表行二百零四条', '表行二百零五条', 1).replace('数据 153–353', '数据 153–354', 1)
L[52] = L[52].replace('表体止于第 353 行', '表体止于第 354 行', 1)
L[54] = L[54].replace('99,460 字节', '101,095 字节', 1).replace('64,109 字节', '64,604 字节', 1)
body = '\n'.join(L).rstrip('\n')
t = body + '\n\n' + RM_SITE + '\n\n' + RM_IDX + '\n\n'
m1 = len(t.encode())
print('reading-map', m0, '->', m1, 'site', len(RM_SITE.encode()), 'idx', len(RM_IDX.encode()))
assert t.endswith('。\n\n')
assert t.count('`32e4393`') == 4
assert t.count('`0afd6d0`') == 1
assert t.count('462,524') == 1
assert t.count('460,894') == 1
assert t.count('170,472') == 2
assert t.count('163,981') == 2
assert t.count('（Round 355）') == 1
assert t.count('（Round 354）') == 0

r = NA.read_text()
assert r.endswith('\n\n')
c0 = len(r.encode())
assert c0 == 61103, c0
M = r.split('\n')
assert len(M) == 211
assert M[10].startswith('| `index.html` | 62,016 | 16 |')
assert M[17].startswith('| `map.html` | 138,862 | 12 |')
assert M[17].endswith('，R354 补第 353 行） |')
assert M[20].startswith('| `now.html` | 22,082 | 11 |')
assert M[55].endswith('R353 复算 459,172。R354 复算 460,894。')
assert M[208].startswith('Round 354 三页一笔、两仓次序照旧：')
M[10] = M[10].replace('| 62,016 |', '| 62,556 |', 1)
M[17] = M[17].replace('| 138,862 |', '| 139,970 |', 1).replace('，R354 补第 353 行） |', '，R354 补第 353 行，R355 补第 354 行） |', 1)
M[20] = M[20].replace('| 22,082 |', '| 22,064 |', 1)
M[55] = M[55].replace('R354 复算 460,894。', 'R354 复算 460,894。R355 复算 462,524。', 1)
body2 = '\n'.join(M).rstrip('\n')
u = body2 + '\n\n' + NA_LAST + '\n\n'
c1 = len(u.encode())
print('site-nav-audit', c0, '->', c1, 'last', len(NA_LAST.encode()))
assert u.endswith('。\n\n')
assert u.count('R355 补第 354 行') == 1
assert u.count('R355 复算 462,524') == 1
assert u.count('462,524') == 2
assert u.count('62,556') == 2
assert u.count('224,590') == 1

if os.environ.get('DRY'):
    sys.exit(0)

RM.write_text(t)
NA.write_text(u)
