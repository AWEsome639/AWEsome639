import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / 'docs/reading-map.md'
SNA = ROOT / 'docs/site-nav-audit.md'

SITE = (
    '站点三页这一轮到 137,768 / 22,083 / 61,387（`2a3ce53`），十六页合计 459,172。`map.html` '
    '接上第 352 行、两段表后句推到 352 与 351；`now.html` 四张卡换 352–349、台账句到第 352 行；'
    '`index.html` 的 `Latest` 补 R352 一段。'
)
IDXP = (
    '索引两页这一轮接上第 352 行：补记页 160,007 → 161,295、主索引 166,292 → 167,753（`bf19a79`），'
    '份数句到三百一十七份。'
)
NAV = (
    'Round 353 三页一笔、两仓次序照旧：`map.html` 接上第 352 行（新行 1,030 字节、连换行 1,031，'
    '两段表后句各续一句并推到 352 与 351），`now.html` 四张卡从 351–348 换到 352–349、新卡 536 '
    '换掉 348 那行 563、台账句长 15 字节，全页到 22,083，`index.html` 的 `Latest` 补 R352 一段'
    '与末句改指，到 61,387；三页 219,526 → 221,238，十六页 459,172。'
)

r = RM.read_text()
assert r.endswith('\n')
assert len(r.encode()) == 106268, len(r.encode())
assert r.count('457,460') == 1
assert r.count('456,020') == 1
assert r.count('459,172') == 0
assert r.count('7f2579d') == 4
assert r.count('96,171') == 1 and r.count('63,120') == 1
R = r.split('\n')
assert R[4].startswith('表里的字节数是 2027-01-01 当轮（Round 352）')
assert R[12].startswith('| 首页 | `index.html` | 60,762 | `7f2579d` |')
assert R[19].startswith('| Map | `map.html` | 136,669 | `7f2579d` |')
assert R[20].startswith('| Now | `now.html` | 22,095 | `7f2579d` |')
assert R[50].count('166,292') == 1 and R[50].count('第 351 行') == 1
assert R[51].count('160,007') == 1 and R[51].count('二百零二条') == 1 and R[51].count('153–351') == 1
assert R[52].count('第 351 行') == 1
assert R[54].count('96,171') == 1 and R[54].count('63,120') == 1
R[4] = R[4].replace('Round 352', 'Round 353')
for k in (12, 19, 20):
    R[k] = R[k].replace('7f2579d', '2a3ce53')
R[12] = R[12].replace('60,762', '61,387')
R[19] = R[19].replace('136,669', '137,768')
R[20] = R[20].replace('22,095', '22,083')
R[50] = R[50].replace('166,292', '167,753').replace('第 351 行', '第 352 行')
R[51] = R[51].replace('160,007', '161,295').replace('二百零二条', '二百零三条').replace('153–351', '153–352')
R[52] = R[52].replace('第 351 行', '第 352 行')
R[54] = R[54].replace('96,171', '97,750').replace('63,120', '63,615')
ro = '\n'.join(R[:-2]).rstrip('\n') + '\n\n' + SITE + '\n\n' + IDXP + '\n\n'
assert ro.count('2a3ce53') == 4
assert ro.count('7f2579d') == 1
assert ro.count('459,172') == 1
assert ro.count('457,460') == 1
assert ro.count('96,171') == 0 and ro.count('97,750') == 1
assert ro.endswith('\n\n')
print('reading-map', 106268, '->', len(ro.encode()), 'site', len(SITE.encode()), 'idx', len(IDXP.encode()))

a = SNA.read_text()
assert a.endswith('\n')
assert len(a.encode()) == 60164, len(a.encode())
assert a.count('457,460') == 2
assert a.count('456,020') == 2
assert a.count('459,172') == 0
A = a.split('\n')
assert A[10].startswith('| `index.html` | 60,762 |')
assert A[17].startswith('| `map.html` | 136,669 |')
assert A[20].startswith('| `now.html` | 22,095 |')
assert A[17].endswith('，R352 补第 351 行） |')
assert A[55].endswith('R352 复算 457,460。')
assert A[204].startswith('Round 352 三页一笔')
A[10] = A[10].replace('60,762', '61,387')
A[17] = A[17].replace('136,669', '137,768').replace('，R352 补第 351 行） |', '，R352 补第 351 行，R353 补第 352 行） |')
A[20] = A[20].replace('22,095', '22,083')
A[55] = A[55] + 'R353 复算 459,172。'
ao = '\n'.join(A[:-2]).rstrip('\n') + '\n\n' + NAV + '\n\n'
assert ao.count('459,172') == 2
assert ao.count('457,460') == 2
assert ao.count('R353 补第 352 行') == 1
assert ao.count('Round 353 三页一笔') == 1
assert ao.endswith('\n\n')
print('site-nav', 60164, '->', len(ao.encode()), 'nav', len(NAV.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

RM.write_text(ro)
SNA.write_text(ao)
