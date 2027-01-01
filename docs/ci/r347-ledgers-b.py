import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / 'docs/reading-map.md'
SN = ROOT / 'docs/site-nav-audit.md'
SITE = '0460a54'
IDX = '72d12a7'

S1 = ('站点三页这一轮到 131,150 / 22,066 / 57,567（`0460a54`），十六页合计 448,717。'
      '`map.html` 接上第 346 行、两段表后句推到 346 与 345；`now.html` 四张卡从 345–342 换到 346–343，'
      '台账句换到 `round-346.md` / 三百一十一份 / 一百九十七条 / 153,602 字节 / 第 346 行；'
      '`index.html` 的 `Latest` 补 R346 一段、末句改指 `round-346`。')

S2 = ('索引两页这一轮接上第 346 行：补记页 152,244 → 153,602、主索引 158,689 → 159,899（`72d12a7`）。'
      '主索引那一行末尾仍是那句指路的，`sums-audit.md` 一并写在同一行里，读者从索引页就能拐到对账页去。')

r = RM.read_text()
assert r.endswith('\n')
assert len(r.encode()) == 102340, len(r.encode())
assert r.count('6dadc28') == 4
assert r.count('448,717') == 0
R = r.split('\n')
assert R[4].startswith('表里的字节数是 2027-01-01 当轮（Round 346）')
R[4] = R[4].replace('Round 346', 'Round 347', 1)
assert R[12].startswith('| 首页 | `index.html` | 56,853 | `6dadc28` |')
assert R[19].startswith('| Map | `map.html` | 130,035 | `6dadc28` |')
assert R[20].startswith('| Now | `now.html` | 22,079 | `6dadc28` |')
R[12] = R[12].replace('56,853', '57,567').replace('`6dadc28`', '`%s`' % SITE)
R[19] = R[19].replace('130,035', '131,150').replace('`6dadc28`', '`%s`' % SITE)
R[20] = R[20].replace('22,079', '22,066').replace('`6dadc28`', '`%s`' % SITE)
assert R[50].startswith('| 主索引 | 同仓 `docs/rounds/README.md` | 158,689 字节 | 一轮一行，表体止于第 345 行 |')
R[50] = R[50].replace('158,689', '159,899').replace('第 345 行', '第 346 行')
assert R[51].startswith('| 补记 | 同仓 `docs/rounds/index-tail.md` | 152,244 字节，表行一百九十六条')
assert '数据 153–345' in R[51]
R[51] = R[51].replace('152,244', '153,602').replace('一百九十六条', '一百九十七条').replace('数据 153–345', '数据 153–346')
assert R[52].startswith('| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 345 行 |')
R[52] = R[52].replace('第 345 行', '第 346 行')
assert R[54].count('86,083') == 1 and R[54].count('59,507') == 1
R[54] = R[54].replace('86,083', '87,743').replace('59,507', '60,080')
r2 = '\n'.join(R).rstrip('\n') + '\n\n' + S1 + '\n\n' + S2 + '\n'
assert r2.count('6dadc28') == 1 and r2.count(SITE) == 4
assert r2.count('448,717') == 1
assert r2.count('153,602') == 3

SITE2 = ('Round 347 三页一笔、两仓次序照旧：`map.html` 接上第 346 行（新行 1,046 字节、连换行 1,047，'
         '两段表后句各续一句并推到 346 与 345），`now.html` 四张卡从 345–342 换到 346–343、'
         '新卡 542 换掉 342 那行 555、台账句字节持平，全页到 22,066，`index.html` 的 `Latest` '
         '补 R346 一段与末句改指，到 57,567；三页 208,967 → 210,783，十六页 448,717；'
         '这一轮的坑：补记页行宽又长了三十二字节、只能现量；两段表后句尾锚同句，按行号分开改；'
         '「三百一十一份」在主索引住两枚、补记页那行另有一枚。')

s = SN.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 56163, len(s.encode())
assert s.count('446,901') == 2
assert s.count('448,717') == 0
A = s.split('\n')
assert A[10].startswith('| `index.html` | 56,853 | 16 | — |')
A[10] = A[10].replace('56,853', '57,567')
assert A[17].startswith('| `map.html` | 130,035 | 12 |')
assert A[17].rstrip().endswith('R346 补第 345 行） |')
A[17] = A[17].replace('R346 补第 345 行） |', 'R346 补第 345 行，R347 补第 346 行） |')
assert A[17].rstrip().endswith('R347 补第 346 行） |')
assert A[17].count('130,035') == 1
A[17] = A[17].replace('130,035', '131,150')
assert A[20].startswith('| `now.html` | 22,079 | 11 |')
A[20] = A[20].replace('22,079', '22,066')
assert A[55].rstrip().endswith('R346 复算 446,901。')
A[55] = A[55].replace('R346 复算 446,901。', 'R346 复算 446,901。R347 复算 448,717。')
assert A[55].count('448,717') == 1
a2 = '\n'.join(A).rstrip('\n') + '\n\n' + SITE2 + '\n'
assert a2.count('448,717') == 2
assert a2.count('131,150') == 1 and a2.count('22,066') == 2 and a2.count('57,567') == 2

print('reading-map', 102340, '->', len(r2.encode()), 'S1', len(S1.encode()), 'S2', len(S2.encode()))
print('site-nav', 56163, '->', len(a2.encode()), 'entry', len(SITE2.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

RM.write_text(r2)
SN.write_text(a2)
