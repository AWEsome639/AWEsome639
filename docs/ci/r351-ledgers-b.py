import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / 'docs/reading-map.md'
SN = ROOT / 'docs/site-nav-audit.md'

SITE = ('站点三页这一轮到 135,626 / 22,089 / 60,371（`8479ce2`），十六页合计 456,020。'
        '`map.html` 接上第 350 行、两段表后句推到 350 与 349；`now.html` 四张卡从 349–346 换到 350–347，'
        '台账句换到 `round-350.md` / 三百一十五份 / 二百零一条 / 159,003 字节 / 第 350 行；'
        '`index.html` 的 `Latest` 补 R350 一段、末句改指 `round-350`。')

IDX = ('索引两页这一轮接上第 350 行：补记页 157,659 → 159,003、主索引 163,704 → 165,087（`5c5286d`），'
       '份数句到三百一十五份。主索引那一行末尾仍是那句指路的，'
       '`sums-audit.md` 一并写在同一行里，读者从索引页就能拐到对账页去。')

SN_TAIL = ('Round 351 三页一笔、两仓次序照旧：`map.html` 接上第 350 行（新行 1,072 字节、连换行 1,073，'
           '两段表后句各续一句并推到 350 与 349），`now.html` 四张卡从 349–346 换到 350–347、'
           '新卡 565 换掉 346 那行 542、台账句短 3 字节，全页到 22,089，'
           '`index.html` 的 `Latest` 补 R350 一段与末句改指，到 60,371；'
           '三页 216,209 → 218,086，十六页 456,020。')

s = RM.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 104926, len(s.encode())
L = s.split('\n')
assert L[-1] == ''
assert s.count('（Round 350）') == 1
assert L[4].count('（Round 350）') == 1
assert L[12].startswith('| 首页 | `index.html` | 59,655 | `f7bc525` |')
assert L[19].startswith('| Map | `map.html` | 134,485 | `f7bc525` |')
assert L[20].startswith('| Now | `now.html` | 22,069 | `f7bc525` |')
assert L[50].count('163,704') == 1 and L[50].count('第 349 行') == 1
assert L[51].count('157,659') == 1 and L[51].count('二百条') == 1 and L[51].count('153–349') == 1
assert L[52].count('第 349 行') == 1
assert L[54].count('92,771') == 1 and L[54].count('61,944') == 1
for k in (12, 19, 20):
    L[k] = L[k].replace('`f7bc525`', '`8479ce2`')
L[4] = L[4].replace('（Round 350）', '（Round 351）')
L[12] = L[12].replace('59,655', '60,371')
L[19] = L[19].replace('134,485', '135,626')
L[20] = L[20].replace('22,069', '22,089')
L[50] = L[50].replace('163,704', '165,087').replace('第 349 行', '第 350 行')
L[51] = L[51].replace('157,659', '159,003').replace('二百条', '二百零一条').replace('153–349', '153–350')
L[52] = L[52].replace('第 349 行', '第 350 行')
L[54] = L[54].replace('92,771', '94,741').replace('61,944', '62,534')
rn = '\n'.join(L).rstrip('\n') + '\n\n' + SITE + '\n\n' + IDX + '\n\n'
assert rn.count('8479ce2') == 4
assert rn.count('f7bc525') == 1
assert rn.count('454,143') == 1
assert rn.count('456,020') == 1
assert rn.count('218,086') == 0

t = SN.read_text()
assert t.endswith('\n')
assert len(t.encode()) == 59229, len(t.encode())
T = t.split('\n')
assert T[-1] == ''
assert T[10].startswith('| `index.html` | 59,655 |')
assert T[17].startswith('| `map.html` | 134,485 |')
assert T[17].count('R350 补第 349 行）') == 1
assert T[20].startswith('| `now.html` | 22,069 |')
assert T[55].count('R350 复算 454,143。') == 1
assert T[-2].startswith('Round 350 三页一笔')
T[10] = T[10].replace('59,655', '60,371')
T[17] = T[17].replace('134,485', '135,626').replace('R350 补第 349 行）', 'R350 补第 349 行，R351 补第 350 行）')
T[20] = T[20].replace('22,069', '22,089')
T[55] = T[55].replace('R350 复算 454,143。', 'R350 复算 454,143。R351 复算 456,020。')
sn = '\n'.join(T).rstrip('\n') + '\n\n' + SN_TAIL + '\n\n'
assert sn.count('456,020') == 2
assert sn.count('454,143') == 2

print('reading-map', 104926, '->', len(rn.encode()), 'SITE', len(SITE.encode()), 'IDX', len(IDX.encode()))
print('site-nav-audit', 59229, '->', len(sn.encode()), 'tail', len(SN_TAIL.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

RM.write_text(rn)
SN.write_text(sn)
