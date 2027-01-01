import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'

RM_SITE = '站点三页这一轮到 138,862 / 22,082 / 62,016（`0afd6d0`），十六页合计 460,894。`map.html` 接上第 353 行、两段表后句推到 353 与 352；`now.html` 四张卡换 353–350、台账句到第 353 行；`index.html` 的 `Latest` 补 R353 一段。'
RM_IDX = '索引两页这一轮接上第 353 行：补记页 161,295 → 162,700、主索引 167,753 → 169,186（`d0dd6f2`），份数句到三百一十八份。'

NA_LAST = 'Round 354 三页一笔、两仓次序照旧：`map.html` 接上第 353 行（新行 1,025 字节、连换行 1,026，两段表后句各续一句并推到 353 与 352），`now.html` 四张卡从 352–349 换到 353–350、新卡 556 换掉 349 那行 548、台账句短 9 字节，全页到 22,082，`index.html` 的 `Latest` 补 R353 一段与末句改指，到 62,016；三页 221,238 → 222,960，十六页 460,894。'

# ---------- reading-map ----------
s = RM.read_text()
assert s.endswith('\n\n')
m0 = len(s.encode())
assert m0 == 106692, m0
L = s.split('\n')
assert len(L) == 444
assert L[4].endswith('（Round 353）的 `wc -c` 实测值，改动前又量了一遍。它会随改动变，别拿它当固定事实引用；要准数就 `wc -c` 现量。')
assert s.count('（Round 353）') == 1
assert L[12].startswith('| 首页 | `index.html` | 61,387 | `2a3ce53` |')
assert L[19].startswith('| Map | `map.html` | 137,768 | `2a3ce53` |')
assert L[20].startswith('| Now | `now.html` | 22,083 | `2a3ce53` |')
assert s.count('`2a3ce53`') == 4
assert s.count('167,753 字节') == 1 and s.count('161,295 字节') == 1
assert s.count('97,750') == 1 and s.count('63,615') == 1
L[4] = L[4].replace('（Round 353）', '（Round 354）', 1)
L[12] = L[12].replace('61,387 | `2a3ce53`', '62,016 | `0afd6d0`', 1)
L[19] = L[19].replace('137,768 | `2a3ce53`', '138,862 | `0afd6d0`', 1)
L[20] = L[20].replace('22,083 | `2a3ce53`', '22,082 | `0afd6d0`', 1)
L[50] = L[50].replace('167,753 字节', '169,186 字节', 1).replace('表体止于第 352 行', '表体止于第 353 行', 1)
L[51] = L[51].replace('161,295 字节', '162,700 字节', 1).replace('表行二百零三条', '表行二百零四条', 1).replace('数据 153–352', '数据 153–353', 1)
L[52] = L[52].replace('表体止于第 352 行', '表体止于第 353 行', 1)
L[54] = L[54].replace('97,750 字节', '99,460 字节', 1).replace('63,615 字节', '64,109 字节', 1)
body = '\n'.join(L).rstrip('\n')
t = body + '\n\n' + RM_SITE + '\n\n' + RM_IDX + '\n\n'
m1 = len(t.encode())
print('reading-map', m0, '->', m1, 'site', len(RM_SITE.encode()), 'idx', len(RM_IDX.encode()))
assert t.endswith('。\n\n')
assert t.count('`0afd6d0`') == 4
assert t.count('`2a3ce53`') == 1
assert t.count('460,894') == 1
assert t.count('459,172') == 1
assert t.count('169,186') == 2
assert t.count('162,700') == 2
assert t.count('（Round 354）') == 1
assert t.count('（Round 353）') == 0

# ---------- site-nav-audit ----------
r = NA.read_text()
assert r.endswith('\n\n')
c0 = len(r.encode())
assert c0 == 60634, c0
M = r.split('\n')
assert len(M) == 209
assert M[10].startswith('| `index.html` | 61,387 | 16 |')
assert M[17].startswith('| `map.html` | 137,768 | 12 |')
assert M[17].endswith('，R353 补第 352 行） |')
assert M[20].startswith('| `now.html` | 22,083 | 11 |')
assert M[55].endswith('R352 复算 457,460。R353 复算 459,172。')
assert M[206].startswith('Round 353 三页一笔、两仓次序照旧：')
M[10] = M[10].replace('| 61,387 |', '| 62,016 |', 1)
M[17] = M[17].replace('| 137,768 |', '| 138,862 |', 1).replace('，R353 补第 352 行） |', '，R353 补第 352 行，R354 补第 353 行） |', 1)
M[20] = M[20].replace('| 22,083 |', '| 22,082 |', 1)
M[55] = M[55].replace('R353 复算 459,172。', 'R353 复算 459,172。R354 复算 460,894。', 1)
body2 = '\n'.join(M).rstrip('\n')
u = body2 + '\n\n' + NA_LAST + '\n\n'
c1 = len(u.encode())
print('site-nav-audit', c0, '->', c1, 'last', len(NA_LAST.encode()))
assert u.endswith('。\n\n')
assert u.count('R354 补第 353 行') == 1
assert u.count('R354 复算 460,894') == 1
assert u.count('460,894') == 2
assert u.count('62,016') == 2
assert u.count('222,960') == 1

if os.environ.get('DRY'):
    sys.exit(0)

RM.write_text(t)
NA.write_text(u)
