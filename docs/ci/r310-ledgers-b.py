# r310 ledger B: reading-map.md + site-nav-audit.md
import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'

PARAS = [
    "Round 310 将三页与索引一格往前推：`map.html` 91,843 → 92,762（长 919）、`now.html` 21,823 → 21,832（长 9）、`index.html` 34,604 → 35,092（长 488），三页同笔 `d531880`，十六页合计 387,620；主页索引两页接上第 309 行，补记页 102,720 → 104,052（表行一百六十条）、主索引 115,673 → 116,716（`a5705b8`）。",
    "这一轮新添的一法是「干跑要放在写盘之前」：索引载荷将 `if os.environ.get('DRY'): sys.exit(0)` 写在末尾、写盘之后，干跑自己就将两个文件改了，第二次干跑于是停在「下一行为空行」那条断言上，读回的是刚插进去的新行。分支挪到 `write_text` 之前，干跑才是只读的。",
    "另一处是回执少三字节，又是那枚全角空格：站点载荷里 `<b>Round 309</b>` 后面直接敲了一个全角空格，回执 5,768 比本地 5,771 少三字节，正是 U+3000 被键入通道留成半角。改写成 `\\u3000` 转义、再在载荷里加一条 `assert '\\u3000' in CARD309`，将远端那份拉下来干跑，三页复算与本地一字不差。",
    "四份描述型台账这一轮收口到 387,620：核对单 44,545 → 45,550、短链总账 36,451 → 36,923（`c123253`）、本页与导航审计随之换数。",
]

t = RM.read_text(encoding='utf-8')
assert t.count('当轮（Round 309）') == 1
assert t.count('| 首页 | `index.html` | 34,604 | `cc60375` |') == 1
assert t.count('| Map | `map.html` | 91,843 | `cc60375` |') == 1
assert t.count('| Now | `now.html` | 21,823 | `cc60375` |') == 1
assert t.count('| 115,673 字节 | 一轮一行，表体止于第 308 行 |') == 1
assert t.count('| 102,720 字节，表行一百五十九条（含表头两行，数据 153–308，') == 1
assert 'Round 310 将三页与索引一格往前推' not in t
t2 = (t.replace('当轮（Round 309）', '当轮（Round 310）')
       .replace('| 首页 | `index.html` | 34,604 | `cc60375` |', '| 首页 | `index.html` | 35,092 | `d531880` |')
       .replace('| Map | `map.html` | 91,843 | `cc60375` |', '| Map | `map.html` | 92,762 | `d531880` |')
       .replace('| Now | `now.html` | 21,823 | `cc60375` |', '| Now | `now.html` | 21,832 | `d531880` |')
       .replace('| 115,673 字节 | 一轮一行，表体止于第 308 行 |', '| 116,716 字节 | 一轮一行，表体止于第 309 行 |')
       .replace('| 102,720 字节，表行一百五十九条（含表头两行，数据 153–308，',
                '| 104,052 字节，表行一百六十条（含表头两行，数据 153–309，'))
t2 = t2.rstrip('\n') + '\n\n' + '\n\n'.join(PARAS) + '\n'
assert t2.count('当轮（Round 310）') == 1
assert t2.count('| 首页 | `index.html` | 35,092 | `d531880` |') == 1
assert t2.count('| Map | `map.html` | 92,762 | `d531880` |') == 1
assert t2.count('| Now | `now.html` | 21,832 | `d531880` |') == 1
assert t2.count('表体止于第 309 行') == 1
assert t2.count('表行一百六十条（含表头两行，数据 153–309') == 1
for p in PARAS:
    assert t2.count(p) == 1

BULLET = "- R310（2027-01-01）：`map.html` 轮次表接上第 309 行、到 92,762（长 919 字节），`now.html` 的四张卡从 305–308 换到 306–309、到 21,832（长 9 字节——新卡比挤掉的 305 那行略长，台账句里又添了一截数，两下正好抵成个位），`index.html` 的 `Latest` 补 R309 一段、到 35,092（长 488）；三页同笔 `d531880`。台账句同时换到 `round-309.md` / 二百七十四份 / 一百六十条 / 104,052 字节、第 309 行。"

n = NA.read_text(encoding='utf-8')
assert n.count('| `index.html` | 34,604 | 16 | — |') == 1
assert n.count('| `map.html` | 91,843 | 12 | — ') == 1
assert n.count('| `now.html` | 21,823 | 11 | — ') == 1
assert n.count('，R308 补第 307 行，R309 补第 308 行） |') == 1
assert n.count('R308 复算 384,656。R309 复算 386,204。') == 1
assert 'R310（2027-01-01）' not in n
n2 = (n.replace('| `index.html` | 34,604 | 16 | — |', '| `index.html` | 35,092 | 16 | — |')
       .replace('| `map.html` | 91,843 | 12 | — ', '| `map.html` | 92,762 | 12 | — ')
       .replace('| `now.html` | 21,823 | 11 | — ', '| `now.html` | 21,832 | 11 | — ')
       .replace('，R308 补第 307 行，R309 补第 308 行） |', '，R308 补第 307 行，R309 补第 308 行，R310 补第 309 行） |')
       .replace('R308 复算 384,656。R309 复算 386,204。', 'R308 复算 384,656。R309 复算 386,204。R310 复算 387,620。'))
n2 = n2.rstrip('\n') + '\n' + BULLET + '\n'
assert n2.count('| `index.html` | 35,092 | 16 | — |') == 1
assert n2.count('| `map.html` | 92,762 | 12 | — ') == 1
assert n2.count('| `now.html` | 21,832 | 11 | — ') == 1
assert n2.count('R310 补第 309 行） |') == 1
assert n2.count('R310 复算 387,620。') == 1
assert n2.count(BULLET) == 1

print('rm', len(t.encode()), '->', len(t2.encode()))
print('na', len(n.encode()), '->', len(n2.encode()))
if os.environ.get('DRY'):
    sys.exit(0)
RM.write_text(t2, encoding='utf-8')
NA.write_text(n2, encoding='utf-8')
