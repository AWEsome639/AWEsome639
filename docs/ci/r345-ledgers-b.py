import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'

SITE = ('站点三页这一轮到 128,947 / 22,086 / 56,165（`e313d4c`），十六页合计 445,132。'
        '`map.html` 接上第 344 行、两段表后句推到 344 与 343；'
        '`now.html` 四张卡从 343–340 换到 344–341，台账句换到 `round-344.md` / 三百零九份 / '
        '一百九十五条 / 150,918 字节 / 第 344 行；'
        '`index.html` 的 `Latest` 补 R344 一段、末句改指 `round-344`。')

IDX = ('索引两页这一轮接上第 344 行：补记页 149,641 → 150,918、主索引 156,379 → 157,529（`3c3f031`）。'
       '主索引那一行末尾仍是那句指路的，`sums-audit.md` 一并写在同一行里，读者从索引页就能拐到对账页去。')

NAITEM = ('Round 345 三页一笔、两仓次序照旧：`map.html` 接上第 344 行（新行 1,010 字节、连换行 1,011，'
          '两段表后句各续一句并推到 344 与 343），`now.html` 四张卡从 343–340 换到 344–341、'
          '新卡 548 换掉 340 那行 596、台账句少一个汉字，全页到 22,086，'
          '`index.html` 的 `Latest` 补 R344 一段与末句改指，到 56,165；'
          '三页 205,573 → 207,198，十六页 445,132；这一轮的坑：补记页行宽又长了四十五字节、只能现量；'
          '两段表后句尾锚同句，按行号分开改；「三百零九份」在主索引只住一枚。')

s = RM.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 101044, len(s.encode())
L = s.split('\n')
assert L[4].count('（Round 344）') == 1
L[4] = L[4].replace('（Round 344）', '（Round 345）')
assert L[12].startswith('| 首页 | `index.html` | 55,568 | `edb4237` |')
assert L[19].startswith('| Map | `map.html` | 127,868 | `edb4237` |')
assert L[20].startswith('| Now | `now.html` | 22,137 | `edb4237` |')
L[12] = L[12].replace('55,568', '56,165').replace('`edb4237`', '`e313d4c`')
L[19] = L[19].replace('127,868', '128,947').replace('`edb4237`', '`e313d4c`')
L[20] = L[20].replace('22,137', '22,086').replace('`edb4237`', '`e313d4c`')
assert L[50].count('156,379 字节') == 1 and L[50].count('表体止于第 343 行') == 1
L[50] = L[50].replace('156,379 字节', '157,529 字节').replace('表体止于第 343 行', '表体止于第 344 行')
assert L[51].count('149,641 字节') == 1 and L[51].count('表行一百九十四条') == 1
assert L[51].count('数据 153–343') == 1
L[51] = L[51].replace('149,641 字节', '150,918 字节')
L[51] = L[51].replace('表行一百九十四条', '表行一百九十五条')
L[51] = L[51].replace('数据 153–343', '数据 153–344')
assert L[52].count('表体止于第 343 行') == 1
L[52] = L[52].replace('表体止于第 343 行', '表体止于第 344 行')
assert L[54].count('82,532 字节') == 1 and L[54].count('58,188 字节') == 1
L[54] = L[54].replace('82,532 字节', '84,328 字节').replace('58,188 字节', '58,855 字节')
out = '\n'.join(L).rstrip('\n') + '\n\n' + SITE + '\n\n' + IDX + '\n'
assert out.endswith('拐到对账页去。\n')
assert out.count('`edb4237`') == 1, out.count('`edb4237`')
assert out.count('`e313d4c`') == 4, out.count('`e313d4c`')
assert out.count('445,132') == 1
assert out.count('150,918') == 3, out.count('150,918')
assert out.count('157,529') == 2, out.count('157,529')
print('reading-map', 101044, '->', len(out.encode()))

t = NA.read_text()
assert t.endswith('\n')
assert len(t.encode()) == 54844, len(t.encode())
N = t.split('\n')
assert N[10] == '| `index.html` | 55,568 | 16 | — |'
assert N[20] == '| `now.html` | 22,137 | 11 | — （首页写作 `./`） |'
assert N[17].count('127,868') == 1
assert N[17].endswith('R344 补第 343 行） |')
N[10] = '| `index.html` | 56,165 | 16 | — |'
N[20] = '| `now.html` | 22,086 | 11 | — （首页写作 `./`） |'
N[17] = N[17].replace('127,868', '128,947').replace('R344 补第 343 行） |', 'R344 补第 343 行，R345 补第 344 行） |')
assert N[55].endswith('R344 复算 443,507。')
N[55] = N[55] + 'R345 复算 445,132。'
out2 = '\n'.join(N).rstrip('\n') + '\n\n' + NAITEM + '\n'
assert out2.endswith('只住一枚。\n')
assert out2.count('443,507') == 2
assert out2.count('445,132') == 2, out2.count('445,132')
print('site-nav-audit', 54844, '->', len(out2.encode()), 'item', len(NAITEM.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

RM.write_text(out)
NA.write_text(out2)
