import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'

SITE = ('站点三页这一轮到 127,868 / 22,137 / 55,568（`edb4237`），十六页合计 443,507。'
        '`map.html` 接上第 343 行、两段表后句推到 343 与 342；'
        '`now.html` 四张卡从 342–339 换到 343–340，台账句换到 `round-343.md` / 三百零八份 / '
        '一百九十四条 / 149,641 字节 / 第 343 行；'
        '`index.html` 的 `Latest` 补 R343 一段、末句改指 `round-343`。')

IDX = ('索引两页这一轮接上第 343 行：补记页 148,409 → 149,641、主索引 155,099 → 156,379（`cfc06da`）。'
       '主索引那一行末尾仍是那句指路的，`sums-audit.md` 一并写在同一行里，读者从索引页就能拐到对账页去。')

NAITEM = ('Round 344 三页一笔、两仓次序照旧：`map.html` 接上第 343 行（新行 1,040 字节、连换行 1,041，'
          '两段表后句各续一句并推到 343 与 342），`now.html` 四张卡从 342–339 换到 343–340、'
          '新卡 563 换掉 339 那行 554、台账句多一个汉字，全页到 22,137，'
          '`index.html` 的 `Latest` 补 R343 一段与末句改指，到 55,568；'
          '三页 203,791 → 205,573，十六页 443,507；这一轮的坑：两段表后句的尾锚是同一句，'
          '须用「落点与一句话都取自」这句才分得开；主索引里新的份数句与新合计各住两枚，猜一会红。')

s = RM.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 100396, len(s.encode())
L = s.split('\n')
assert L[4].count('（Round 343）') == 1
L[4] = L[4].replace('（Round 343）', '（Round 344）')
assert L[12] == '| 首页 | `index.html` | 54,907 | `1b11e62` | 自我介绍、精选入口、By the numbers 那一组数字、三个入口各接什么人，与通向其余各页的索引 |'
assert L[19].startswith('| Map | `map.html` | 126,759 | `1b11e62` |')
assert L[20].startswith('| Now | `now.html` | 22,125 | `1b11e62` |')
L[12] = L[12].replace('54,907', '55,568').replace('`1b11e62`', '`edb4237`')
L[19] = L[19].replace('126,759', '127,868').replace('`1b11e62`', '`edb4237`')
L[20] = L[20].replace('22,125', '22,137').replace('`1b11e62`', '`edb4237`')
assert L[50].count('155,099 字节') == 1 and L[50].count('表体止于第 342 行') == 1
L[50] = L[50].replace('155,099 字节', '156,379 字节').replace('表体止于第 342 行', '表体止于第 343 行')
assert L[51].count('148,409 字节') == 1
assert L[51].count('表行一百九十三条') == 1
assert L[51].count('数据 153–342') == 1
L[51] = L[51].replace('148,409 字节', '149,641 字节')
L[51] = L[51].replace('表行一百九十三条', '表行一百九十四条')
L[51] = L[51].replace('数据 153–342', '数据 153–343')
assert L[52].count('表体止于第 342 行') == 1
L[52] = L[52].replace('表体止于第 342 行', '表体止于第 343 行')
assert L[54].count('80,783 字节') == 1 and L[54].count('57,526 字节') == 1
L[54] = L[54].replace('80,783 字节', '82,532 字节').replace('57,526 字节', '58,188 字节')
out = '\n'.join(L).rstrip('\n') + '\n\n' + SITE + '\n\n' + IDX + '\n'
assert out.endswith('拐到对账页去。\n')
assert out.count('`1b11e62`') == 1, out.count('`1b11e62`')
assert out.count('`edb4237`') == 4, out.count('`edb4237`')
assert out.count('443,507') == 1
assert out.count('149,641') == 3, out.count('149,641')
assert out.count('156,379') == 2, out.count('156,379')
assert out.count('205,573') == 0
print('reading-map', 100396, '->', len(out.encode()))

t = NA.read_text()
assert t.endswith('\n')
assert len(t.encode()) == 54186, len(t.encode())
N = t.split('\n')
assert N[10] == '| `index.html` | 54,907 | 16 | — |'
assert N[20] == '| `now.html` | 22,125 | 11 | — （首页写作 `./`） |'
assert N[17].count('126,759') == 1
assert N[17].endswith('R343 补第 342 行） |')
N[10] = '| `index.html` | 55,568 | 16 | — |'
N[20] = '| `now.html` | 22,137 | 11 | — （首页写作 `./`） |'
N[17] = N[17].replace('126,759', '127,868').replace('R343 补第 342 行） |', 'R343 补第 342 行，R344 补第 343 行） |')
assert N[55].endswith('R343 复算 441,725。')
N[55] = N[55] + 'R344 复算 443,507。'
out2 = '\n'.join(N).rstrip('\n') + '\n\n' + NAITEM + '\n'
assert out2.endswith('猜一会红。\n')
assert out2.count('441,725') == 2
assert out2.count('443,507') == 2, out2.count('443,507')
print('site-nav-audit', 54186, '->', len(out2.encode()), 'item', len(NAITEM.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

RM.write_text(out)
NA.write_text(out2)
