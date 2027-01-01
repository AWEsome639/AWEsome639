import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'

RMSITE = ('站点三页这一轮到 130,035 / 22,079 / 56,853（`6dadc28`），十六页合计 446,901。'
          '`map.html` 接上第 345 行、两段表后句推到 345 与 344；`now.html` 四张卡从 344–341 换到 345–342，'
          '台账句换到 `round-345.md` / 三百一十份 / 一百九十六条 / 152,244 字节 / 第 345 行；'
          '`index.html` 的 `Latest` 补 R345 一段、末句改指 `round-345`。')

RMIDX = ('索引两页这一轮接上第 345 行：补记页 150,918 → 152,244、主索引 157,529 → 158,689（`15bc61b`）。'
         '主索引那一行末尾仍是那句指路的，`sums-audit.md` 一并写在同一行里，读者从索引页就能拐到对账页去。')

NAP = ('Round 346 三页一笔、两仓次序照旧：`map.html` 接上第 345 行（新行 1,019 字节、连换行 1,020，'
       '两段表后句各续一句并推到 345 与 344），`now.html` 四张卡从 344–341 换到 345–342、'
       '新卡 542 换掉 341 那行 552、台账句多一个汉字，全页到 22,079，`index.html` 的 `Latest` 补 R345 一段'
       '与末句改指，到 56,853；三页 207,198 → 208,967，十六页 446,901；'
       '这一轮的坑：补记页行宽又长了四十九字节、只能现量；两段表后句尾锚同句，按行号分开改；'
       '「三百一十份」在主索引住两枚、补记页那行另有一枚。')

# --- reading-map ---
t = RM.read_text()
assert t.endswith('\n')
assert len(t.encode()) == 101692, len(t.encode())
assert t.count('446,901') == 0
R = t.split('\n')
assert R[4].startswith('表里的字节数是 2027-01-01 当轮（Round 345）')
R[4] = R[4].replace('当轮（Round 345）', '当轮（Round 346）')
assert R[12] == '| 首页 | `index.html` | 56,165 | `e313d4c` | 自我介绍、精选入口、By the numbers 那一组数字、三个入口各接什么人，与通向其余各页的索引 |'
R[12] = '| 首页 | `index.html` | 56,853 | `6dadc28` | 自我介绍、精选入口、By the numbers 那一组数字、三个入口各接什么人，与通向其余各页的索引 |'
assert R[19] == '| Map | `map.html` | 128,947 | `e313d4c` | 第一次来先看哪三页；这十六页按轮次怎么长出来的 |'
R[19] = '| Map | `map.html` | 130,035 | `6dadc28` | 第一次来先看哪三页；这十六页按轮次怎么长出来的 |'
assert R[20] == '| Now | `now.html` | 22,086 | `e313d4c` | 四件在动的事、最近四轮改了什么、还欠着哪几条，早先那十三张图收在一处可展开区 |'
R[20] = '| Now | `now.html` | 22,079 | `6dadc28` | 四件在动的事、最近四轮改了什么、还欠着哪几条，早先那十三张图收在一处可展开区 |'
assert R[50] == '| 主索引 | 同仓 `docs/rounds/README.md` | 157,529 字节 | 一轮一行，表体止于第 344 行 |'
R[50] = '| 主索引 | 同仓 `docs/rounds/README.md` | 158,689 字节 | 一轮一行，表体止于第 345 行 |'
assert R[51] == ('| 补记 | 同仓 `docs/rounds/index-tail.md` | 150,918 字节，表行一百九十五条（含表头两行，'
                 '数据 153–344，另有一行是第 225 行的归属订正） | 第 153 轮起先记在这，一行一轮，等主索引整篇重推时并入 |')
R[51] = ('| 补记 | 同仓 `docs/rounds/index-tail.md` | 152,244 字节，表行一百九十六条（含表头两行，'
         '数据 153–345，另有一行是第 225 行的归属订正） | 第 153 轮起先记在这，一行一轮，等主索引整篇重推时并入 |')
assert R[52] == '| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 344 行 | 按页反查：想知道某页被改过几次就看它，再往后看逐轮一文 |'
R[52] = '| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 345 行 | 按页反查：想知道某页被改过几次就看它，再往后看逐轮一文 |'
assert R[54].count('84,328 字节') == 1
assert R[54].count('58,855 字节') == 1
R[54] = R[54].replace('84,328 字节', '86,083 字节').replace('58,855 字节', '59,507 字节')
t2 = '\n'.join(R)
t2 = t2.rstrip('\n') + '\n\n' + RMSITE + '\n\n' + RMIDX + '\n'
assert t2.count('446,901') == 1
assert t2.count('`6dadc28`') == 4
assert t2.count('`15bc61b`') == 1
assert t2.count('130,035') == 2
assert t2.count('86,083') == 1
assert t2.endswith('去。\n')

# --- site-nav-audit ---
n = NA.read_text()
assert n.endswith('\n')
assert len(n.encode()) == 55490, len(n.encode())
assert n.count('446,901') == 0
A = n.split('\n')
assert A[10] == '| `index.html` | 56,165 | 16 | — |'
A[10] = '| `index.html` | 56,853 | 16 | — |'
assert A[17].startswith('| `map.html` | 128,947 | 12 |')
assert A[17].endswith('R345 补第 344 行） |')
A[17] = A[17].replace('| `map.html` | 128,947 | 12 |', '| `map.html` | 130,035 | 12 |')
A[17] = A[17].replace('R345 补第 344 行） |', 'R345 补第 344 行，R346 补第 345 行） |')
assert A[20] == '| `now.html` | 22,086 | 11 | — （首页写作 `./`） |'
A[20] = '| `now.html` | 22,079 | 11 | — （首页写作 `./`） |'
assert A[55].endswith('R345 复算 445,132。')
A[55] = A[55] + 'R346 复算 446,901。'
n2 = '\n'.join(A)
n2 = n2.rstrip('\n') + '\n\n' + NAP + '\n'
assert n2.count('446,901') == 2
assert n2.count('R346 复算 446,901。') == 1
assert n2.count('R346 补第 345 行') == 1
assert n2.count('130,035') == 1
assert n2.count('22,079') == 2
assert n2.count('56,853') == 2
assert n2.endswith('另有一枚。\n')

print('reading-map', 101692, '->', len(t2.encode()))
print('site-nav-audit', 55490, '->', len(n2.encode()), 'nap', len(NAP.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

RM.write_text(t2)
NA.write_text(n2)
