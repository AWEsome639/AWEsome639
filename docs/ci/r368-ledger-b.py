import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

PC = ROOT / 'docs/publish-checks.md'
SL = ROOT / 'docs/shortlink-inventory.md'
pc_n = len(PC.read_text().encode())
sl_n = len(SL.read_text().encode())
pc_txt = f'{pc_n:,}'
sl_txt = f'{sl_n:,}'
assert pc_n > 114154 and sl_n > 69736

# ---- 1. reading-map.md ----
A = ROOT / 'docs/reading-map.md'
a = A.read_text()
L = a.split('\n')
assert L[4].startswith('表里的字节数是 2027-01-02 当轮（Round 366）')
assert L[12].startswith('| 首页 | `index.html` | 67,173 | `62cdcd4` |')
assert L[19].startswith('| Map | `map.html` | 148,259 | `62cdcd4` |')
assert L[20].startswith('| Now | `now.html` | 21,884 | `62cdcd4` |')
assert L[54].count('（114,154 字节）') == 1 and L[54].count('（69,736 字节）') == 1
assert L[-1] == ''

L[4] = L[4].replace('（Round 366）', '（Round 367）')
L[12] = L[12].replace('67,173', '67,554').replace('`62cdcd4`', '`0df2e3e`')
L[19] = L[19].replace('148,259', '149,165').replace('`62cdcd4`', '`0df2e3e`')
L[20] = L[20].replace('21,884', '21,785').replace('`62cdcd4`', '`0df2e3e`')
L[54] = L[54].replace('（114,154 字节）', f'（{pc_txt} 字节）').replace('（69,736 字节）', f'（{sl_txt} 字节）')

PARA = ('Round 367 三页一笔（`0df2e3e`）：`map.html` 接上第 363 行（837 字节、连换行 838，两段表后句各续 34 并一起推到 363 与 362）到 149,165；'
        '`now.html` 新卡 498 换掉 `round-360` 那张 606、四卡 366–363，台账句 400 → 409，到 21,785；`index.html` 的 `Latest` 续 R366 一段 381 字节，到 67,554；'
        f'三页 237,316 → 238,504、十六页 475,250 → 476,438。五份描述型台账这一轮一并推到该截面：核对单到 {pc_txt}、短链总账到 {sl_txt}，本页与导航审计、对账页随后跟上。')

assert 'Round 367 三页一笔' not in a
before = len(a.encode())
a = '\n'.join(L[:-1]).rstrip('\n') + '\n\n' + PARA + '\n'
A.write_text(a)
print('reading-map', before, '->', len(a.encode()))

# ---- 2. site-nav-audit.md ----
B = ROOT / 'docs/site-nav-audit.md'
b = B.read_text()
assert b.count('67,173') == 2 and b.count('148,259') == 2 and b.count('21,884') == 2
assert b.count('R366 补第 362 行）') == 1
assert b.count('R366 复算 475,250。') == 1
assert b.count('，R366 补第 362 行）') == 1
assert 'Round 367 三页一笔' not in b

N = b.split('\n')
assert N[10].startswith('| `index.html` | 67,173 | 16 |')
assert N[17].startswith('| `map.html` | 148,259 | 12 |')
assert N[20].startswith('| `now.html` | 21,884 | 11 |')
N[10] = N[10].replace('67,173', '67,554')
N[17] = N[17].replace('148,259', '149,165').replace('，R366 补第 362 行）', '，R366 补第 362 行，R367 补第 363 行）')
N[20] = N[20].replace('21,884', '21,785')
b = '\n'.join(N)
b = b.replace('R366 复算 475,250。', 'R366 复算 475,250，R367 复算 476,438。')

PARA2 = ('Round 367 三页一笔（`0df2e3e`）：`map.html` 接上第 363 行（837 字节、连换行 838，两段表后句各续 34 并一起推到 363 与 362），到 149,165；'
         '`now.html` 新卡 498 换掉 `round-360` 那张 606，四卡 366–363、台账句 400 → 409，到 21,785；`index.html` 的 `Latest` 续 R366 一段 381 字节，到 67,554；'
         '三页 237,316 → 238,504，十六页 475,250 → 476,438。')

before = len(b.encode())
b = b.rstrip('\n') + '\n\n' + PARA2 + '\n'
B.write_text(b)
print('site-nav-audit', before, '->', len(b.encode()))
assert b.count('476,438') == 2, b.count('476,438')

# ---- 3. sums-audit.md ----
C = ROOT / 'docs/rounds/sums-audit.md'
c = C.read_text()
M = c.split('\n')
assert '| R367 |' not in c
j = [i for i, l in enumerate(M) if l.startswith('| R366 | `62cdcd4` |')]
assert len(j) == 1, j
assert M[j[0]].rstrip().endswith('| 475,250 | 475,250 | 0 |')
ROW = '| R367 | `0df2e3e` | 67,554 | 149,165 | 21,785 | 476,438 | 476,438 | 0 |'
M.insert(j[0] + 1, ROW)
before = len(c.encode())
c = '\n'.join(M)
C.write_text(c)
print('sums-audit', before, '->', len(c.encode()))
assert c.count('| R367 |') == 1

if os.environ.get('DRY'):
    sys.exit(0)
