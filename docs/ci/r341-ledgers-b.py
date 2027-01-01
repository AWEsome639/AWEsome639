import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / 'docs/reading-map.md'
SNA = ROOT / 'docs/site-nav-audit.md'

s = RM.read_text()
assert len(s.encode()) == 98401, len(s.encode())
L = s.split('\n')
assert len(L) == 391, len(L)
assert L[4].count('Round 340') == 1
L[4] = L[4].replace('Round 340', 'Round 341')
for k, old, new in [(12, '52,960', '53,583'), (19, '123,503', '124,594'), (20, '22,180', '22,185')]:
    assert L[k].count('`e0cc435`') == 1, k
    assert L[k].count(old) == 1, (k, old)
    L[k] = L[k].replace(old, new).replace('`e0cc435`', '`e56fc3f`')
assert L[50].count('151,737 字节') == 1
assert L[50].count('第 339 行') == 1
L[50] = L[50].replace('151,737 字节', '152,877 字节').replace('第 339 行', '第 340 行')
assert L[51].count('145,099 字节') == 1
assert L[51].count('一百九十条') == 1
assert L[51].count('153–339') == 1
L[51] = L[51].replace('145,099 字节', '146,186 字节').replace('一百九十条', '一百九十一条').replace('153–339', '153–340')
assert L[52].count('第 339 行') == 1
L[52] = L[52].replace('第 339 行', '第 340 行')
assert L[54].count('76,720 字节') == 1
assert L[54].count('55,845 字节') == 1
L[54] = L[54].replace('76,720 字节', '77,571 字节').replace('55,845 字节', '56,408 字节')
P1 = '站点三页这一轮到 124,594 / 22,185 / 53,583（`e56fc3f`），十六页合计 438,296。`map.html` 接上第 340 行、两段表后句推到 340 与 339；`now.html` 四张卡从 339–336 换到 340–337，台账句换到 `round-340.md` / 三百零五份 / 一百九十一条 / 146,186 字节 / 第 340 行；`index.html` 的 `Latest` 补 R340 一段、末句改指 `round-340`，顺手把上一轮丢的行首四空格补回。'
P2 = '索引两页这一轮接上第 340 行：补记页 145,099 → 146,186、主索引 151,737 → 152,877（`97274d7`）。主索引那一行末尾仍是那句指路的，`sums-audit.md` 一并写在同一行里，读者从索引页就能拐到对账页去。'
assert L[-1] == ''
assert L[-2].startswith('索引两页这一轮接上第 339 行')
L = L[:-1] + ['', P1, '', P2, '']
out = '\n'.join(L)
assert out.count('e56fc3f') == 4, out.count('e56fc3f')
assert out.count('e0cc435') >= 1
assert out.count('438,296') == 1
assert out.count('436,577') >= 1
assert out.endswith('\n')
print('reading-map', len(s.encode()), '->', len(out.encode()), '| counts', out.count('e0cc435'), out.count('436,577'), out.count('146,186'))

t = SNA.read_text()
assert len(t.encode()) == 52145, len(t.encode())
T = t.split('\n')
assert len(T) == 184, len(T)
for k, old, new in [(10, '52,960', '53,583'), (17, '123,503', '124,594'), (20, '22,180', '22,185')]:
    assert T[k].count(old) == 1, (k, old)
    T[k] = T[k].replace(old, new)
assert T[17].count('R340 补第 339 行）') == 1
T[17] = T[17].replace('R340 补第 339 行）', 'R340 补第 339 行，R341 补第 340 行）')
assert T[55].count('R340 复算 436,577。') == 1
T[55] = T[55].replace('R340 复算 436,577。', 'R340 复算 436,577。R341 复算 438,296。')
NEW = 'Round 341 三页一笔、两仓次序照旧：`map.html` 接上第 340 行（新行 1,022 字节、连换行 1,023，两段表后句各续一句并推到 340 与 339），`now.html` 四张卡从 339–336 换到 340–337、新卡 596 换掉 336 那行 597、台账句两处各长三字节，全页到 22,185，`index.html` 的 `Latest` 补 R340 一段与末句改指，到 53,583；三页 198,643 → 200,362，十六页 438,296；这一轮两处估数：`map.html` 的行数头版写 599、真值 598，「第 339 行是 Round 340 补的」也只看了一处、实际两处（上一轮段里已有一句）；`index.html` 末行顺手补回上一轮丢的行首四空格。'
assert T[-1] == ''
assert T[-2].startswith('Round 340 三页一笔')
T = T[:-1] + [NEW, '']
outt = '\n'.join(T)
assert outt.count('438,296') >= 1
assert outt.endswith('\n')
print('site-nav-audit', len(t.encode()), '->', len(outt.encode()), '| counts', outt.count('438,296'), outt.count('436,577'))

if os.environ.get('DRY'):
    sys.exit(0)

RM.write_text(out)
SNA.write_text(outt)
