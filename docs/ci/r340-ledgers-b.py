import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / 'docs/reading-map.md'
SNA = ROOT / 'docs/site-nav-audit.md'

s = RM.read_text()
assert len(s.encode()) == 97759, len(s.encode())
assert s.count('c168b22') == 4, s.count('c168b22')
assert s.count('e0cc435') == 0
assert s.count('436,577') == 0
L = s.split('\n')
assert len(L) == 387, len(L)
assert L[4].count('Round 339') == 1
L[4] = L[4].replace('Round 339', 'Round 340')
for k, old, new in [(12, '52,334', '52,960'), (19, '122,409', '123,503'), (20, '22,202', '22,180')]:
    assert L[k].count('`c168b22`') == 1, k
    assert L[k].count(old) == 1, (k, old)
    L[k] = L[k].replace(old, new).replace('`c168b22`', '`e0cc435`')
assert L[50].count('150,547 字节') == 1
assert L[50].count('第 338 行') == 1
L[50] = L[50].replace('150,547 字节', '151,737 字节').replace('第 338 行', '第 339 行')
assert L[51].count('143,918 字节') == 1
assert L[51].count('一百八十九条') == 1
assert L[51].count('153–338') == 1
L[51] = L[51].replace('143,918 字节', '145,099 字节').replace('一百八十九条', '一百九十条').replace('153–338', '153–339')
assert L[52].count('第 338 行') == 1
L[52] = L[52].replace('第 338 行', '第 339 行')
assert L[54].count('75,863 字节') == 1
assert L[54].count('55,309 字节') == 1
L[54] = L[54].replace('75,863 字节', '76,720 字节').replace('55,309 字节', '55,845 字节')
P1 = '站点三页这一轮到 123,503 / 22,180 / 52,960（`e0cc435`），十六页合计 436,577。`map.html` 接上第 339 行、两段表后句推到 339 与 338；`now.html` 四张卡从 338–335 换到 339–336，台账句换到 `round-339.md` / 三百零四份 / 一百九十条 / 145,099 字节 / 第 339 行；`index.html` 的 `Latest` 补 R339 一段、末句改指 `round-339`。'
P2 = '索引两页这一轮接上第 339 行：补记页 143,918 → 145,099、主索引 150,547 → 151,737（`2190ec8`）。主索引那一行末尾仍是那句指路的，`sums-audit.md` 一并写在同一行里，读者从索引页就能拐到对账页去。'
assert L[-1] == ''
assert L[-2].startswith('索引两页这一轮接上第 338 行')
L = L[:-1] + ['', P1, '', P2, '']
out = '\n'.join(L)
assert out.count('e0cc435') == 4, out.count('e0cc435')
assert out.count('c168b22') == 1, out.count('c168b22')
assert out.count('436,577') == 1
assert out.count('434,879') == 1
assert out.count('145,099') == 3, out.count('145,099')
assert out.count('151,737') == 2
assert out.count('150,547') == 1, out.count('150,547')
assert out.endswith('\n')
print('reading-map', len(s.encode()), '->', len(out.encode()))

t = SNA.read_text()
assert len(t.encode()) == 51459, len(t.encode())
assert t.count('434,879') == 2, t.count('434,879')
assert t.count('436,577') == 0
T = t.split('\n')
assert len(T) == 183, len(T)
for k, old, new in [(10, '52,334', '52,960'), (17, '122,409', '123,503'), (20, '22,202', '22,180')]:
    assert T[k].count(old) == 1, (k, old)
    T[k] = T[k].replace(old, new)
assert T[17].count('R339 补第 338 行）') == 1
T[17] = T[17].replace('R339 补第 338 行）', 'R339 补第 338 行，R340 补第 339 行）')
assert T[55].count('R339 复算 434,879。') == 1
T[55] = T[55].replace('R339 复算 434,879。', 'R339 复算 434,879。R340 复算 436,577。')
NEW = 'Round 340 三页一笔、两仓次序照旧：`map.html` 接上第 339 行（新行 1,025 字节、连换行 1,026，两段表后句各续一句并推到 339 与 338），`now.html` 四张卡从 338–335 换到 339–336、新卡 554 换掉 335 那行 570、台账句五处替换全等长，全页到 22,180，`index.html` 的 `Latest` 补 R339 一段与末句改指，到 52,960；三页 196,945 → 198,643，十六页 436,577；这一轮两处坑：`docs/rounds/README.md` 里 `Round 339` 的出现次数头版猜三、真值二，`now.html` 删卡之后重扫 `<ul class="now">` 拿的得是第二处，页首那个列表是第一处。'
assert T[-1] == ''
assert T[-2].startswith('Round 339 三页一笔')
T = T[:-1] + [NEW, '']
outt = '\n'.join(T)
assert outt.count('436,577') == 2, outt.count('436,577')
assert outt.count('434,879') == 2
assert outt.count('R340 补第 339 行') == 1
assert outt.endswith('\n')
print('site-nav-audit', len(t.encode()), '->', len(outt.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

RM.write_text(out)
SNA.write_text(outt)
