import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
MAP = ROOT / 'docs/reading-map.md'
AUDIT = ROOT / 'docs/site-nav-audit.md'

SITE = '站点三页这一轮到 125,661 / 22,139 / 54,176（`017b41e`），十六页合计 439,910。`map.html` 接上第 341 行、两段表后句推到 341 与 340；`now.html` 四张卡从 340–337 换到 341–338，台账句换到 `round-341.md` / 三百零六份 / 一百九十二条 / 147,280 字节 / 第 341 行；`index.html` 的 `Latest` 补 R341 一段、末句改指 `round-341`。'
IDX = '索引两页这一轮接上第 341 行：补记页 146,186 → 147,280、主索引 152,877 → 153,952（`77d052f`）。主索引那一行末尾仍是那句指路的，`sums-audit.md` 一并写在同一行里，读者从索引页就能拐到对账页去。'
AUDITROW = 'Round 342 三页一笔、两仓次序照旧：`map.html` 接上第 341 行（新行 998 字节、连换行 999，两段表后句各续一句并推到 341 与 340），`now.html` 四张卡从 340–337 换到 341–338、新卡 552 换掉 337 那行 595、台账句净短三字节，全页到 22,139，`index.html` 的 `Latest` 补 R341 一段与末句改指，到 54,176；三页 200,362 → 201,976，十六页 439,910；这一轮的坑：「第 340 行是 Round 341 补的」只在后一段，「第 339 行是 Round 340 补的」两段各一枚，一次 `replace` 扫全页会把两段的串尾改乱。'

s = MAP.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 99100, len(s.encode())
L = s.split('\n')
assert L[4].count('Round 341') == 1
L[4] = L[4].replace('Round 341', 'Round 342')
for k, old, new in [
    (12, '| 首页 | `index.html` | 53,583 | `e56fc3f` |', '| 首页 | `index.html` | 54,176 | `017b41e` |'),
    (19, '| Map | `map.html` | 124,594 | `e56fc3f` |', '| Map | `map.html` | 125,661 | `017b41e` |'),
    (20, '| Now | `now.html` | 22,185 | `e56fc3f` |', '| Now | `now.html` | 22,139 | `017b41e` |'),
]:
    assert L[k].startswith(old), (k, L[k][:60])
    L[k] = L[k].replace(old, new)
assert L[50].count('152,877 字节') == 1 and L[50].count('表体止于第 340 行') == 1
L[50] = L[50].replace('152,877 字节', '153,952 字节').replace('表体止于第 340 行', '表体止于第 341 行')
assert L[51].count('146,186 字节') == 1 and L[51].count('表行一百九十一条') == 1 and L[51].count('数据 153–340') == 1
L[51] = L[51].replace('146,186 字节', '147,280 字节').replace('表行一百九十一条', '表行一百九十二条').replace('数据 153–340', '数据 153–341')
assert L[52].count('表体止于第 340 行') == 1
L[52] = L[52].replace('表体止于第 340 行', '表体止于第 341 行')
assert L[54].count('（77,571 字节）') == 1 and L[54].count('（56,408 字节）') == 1
L[54] = L[54].replace('（77,571 字节）', '（79,006 字节）').replace('（56,408 字节）', '（56,944 字节）')
outm = '\n'.join(L).rstrip('\n') + '\n\n' + SITE + '\n\n' + IDX + '\n'
assert outm.count('017b41e') == 4, outm.count('017b41e')
assert outm.count('e56fc3f') == 1, outm.count('e56fc3f')
assert outm.count('439,910') == 1
assert outm.count('153,952') == 2, outm.count('153,952')
print('reading-map', 99100, '->', len(outm.encode()))

a = AUDIT.read_text()
assert a.endswith('\n')
assert len(a.encode()) == 52865, len(a.encode())
A = a.split('\n')
assert A[10].startswith('| `index.html` | 53,583 |'), A[10]
A[10] = A[10].replace('| 53,583 |', '| 54,176 |', 1)
assert A[17].startswith('| `map.html` | 124,594 |'), A[17][:60]
assert A[17].endswith('，R341 补第 340 行） |'), A[17][-60:]
A[17] = A[17].replace('| 124,594 |', '| 125,661 |', 1).replace('，R341 补第 340 行） |', '，R341 补第 340 行，R342 补第 341 行） |')
assert A[20].startswith('| `now.html` | 22,185 |'), A[20]
A[20] = A[20].replace('| 22,185 |', '| 22,139 |', 1)
assert A[55].endswith('R341 复算 438,296。'), A[55][-40:]
A[55] = A[55] + 'R342 复算 439,910。'
assert A[183].startswith('Round 341 三页一笔、两仓次序照旧：')
outa = '\n'.join(A).rstrip('\n') + '\n\n' + AUDITROW + '\n'
assert outa.count('439,910') == 2, outa.count('439,910')
assert outa.count('438,296') == 2
assert outa.count('Round 342') == 1
assert outa.count('R342 复算') == 1
print('site-nav-audit', 52865, '->', len(outa.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

MAP.write_text(outm)
AUDIT.write_text(outa)
