import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

# ---------- reading-map.md ----------
RM = ROOT / 'docs/reading-map.md'
rm = RM.read_text()
assert rm.endswith('\n')
old_rm = len(rm.encode())
assert old_rm == 105614, old_rm
L = rm.split('\n')
assert L[4].count('Round 351') == 1
L[4] = L[4].replace('Round 351', 'Round 352')
for idx, old, new in ((12, '60,371', '60,762'), (19, '135,626', '136,669'), (20, '22,089', '22,095')):
    assert L[idx].count(old) == 1, idx
    assert L[idx].count('`8479ce2`') == 1, idx
    L[idx] = L[idx].replace(old, new).replace('`8479ce2`', '`7f2579d`')
assert L[50].count('165,087') == 1 and L[50].count('止于第 350 行') == 1
L[50] = L[50].replace('165,087', '166,292').replace('止于第 350 行', '止于第 351 行')
assert L[51].count('159,003') == 1 and L[51].count('二百零一条') == 1 and L[51].count('153–350') == 1
L[51] = (L[51].replace('159,003', '160,007').replace('二百零一条', '二百零二条').replace('153–350', '153–351'))
assert L[52].count('止于第 350 行') == 1
L[52] = L[52].replace('止于第 350 行', '止于第 351 行')
assert L[54].count('94,741') == 1 and L[54].count('62,534') == 1
L[54] = L[54].replace('94,741', '96,171').replace('62,534', '63,120')

SITE = (
    '站点三页这一轮到 136,669 / 22,095 / 60,762（`7f2579d`），十六页合计 457,460。'
    '`map.html` 接上第 351 行、两段表后句推到 351 与 350；`now.html` 四张卡从 350–347 换到 351–348，'
    '台账句换到 `round-351.md` / 三百一十六份 / 二百零二条 / 160,007 字节 / 第 351 行；'
    '`index.html` 的 `Latest` 补 R351 一段。'
)
IDXS = (
    '索引两页这一轮接上第 351 行：补记页 159,003 → 160,007、主索引 165,087 → 166,292（`6ea16b0`），'
    '份数句到三百一十六份。主索引那一行末尾仍是那句指路的，`sums-audit.md` 一并写在同一行里，'
    '读者从索引页就能拐到对账页去。'
)
body = '\n'.join(L[:-2]).rstrip('\n')
out = body + '\n\n' + SITE + '\n\n' + IDXS + '\n\n'
assert out.count('8479ce2') == 1, out.count('8479ce2')
assert out.count('7f2579d') == 4
assert out.count('457,460') == 1
assert out.count('456,020') == 1
assert out.endswith('\n')
print('reading-map', old_rm, '->', len(out.encode()), 'site', len(SITE.encode()), 'idx', len(IDXS.encode()))

# ---------- site-nav-audit.md ----------
SN = ROOT / 'docs/site-nav-audit.md'
sn = SN.read_text()
assert sn.endswith('\n')
old_sn = len(sn.encode())
assert old_sn == 59699, old_sn
M = sn.split('\n')
assert M[10].count('60,371') == 1
M[10] = M[10].replace('60,371', '60,762')
assert M[17].count('135,626') == 1 and M[17].count('R351 补第 350 行）') == 1
M[17] = M[17].replace('135,626', '136,669').replace('R351 补第 350 行）', 'R351 补第 350 行，R352 补第 351 行）')
assert M[20].count('22,089') == 1
M[20] = M[20].replace('22,089', '22,095')
assert M[55].rstrip().endswith('R351 复算 456,020。')
M[55] = M[55].rstrip() + 'R352 复算 457,460。'
ITEM = (
    'Round 352 三页一笔、两仓次序照旧：`map.html` 接上第 351 行（新行 974 字节、连换行 975，'
    '两段表后句各续一句并推到 351 与 350），`now.html` 四张卡从 350–347 换到 351–348、'
    '新卡 563 换掉 347 那行 551、台账句短 6 字节，全页到 22,095，`index.html` 的 `Latest` '
    '补 R351 一段与末句改指，到 60,762；三页 218,086 → 219,526，十六页 457,460。'
)
body2 = '\n'.join(M[:-2]).rstrip('\n')
out2 = body2 + '\n\n' + ITEM + '\n\n'
assert out2.count('457,460') == 2, out2.count('457,460')
assert out2.count('456,020') == 2
assert out2.endswith('\n')
print('site-nav-audit', old_sn, '->', len(out2.encode()), 'item', len(ITEM.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

RM.write_text(out)
SN.write_text(out2)
