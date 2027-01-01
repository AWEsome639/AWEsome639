# r310 ledger A: publish-checks.md + shortlink-inventory.md
import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = ROOT / 'docs/publish-checks.md'
SI = ROOT / 'docs/shortlink-inventory.md'

P1 = "**干跑要放在写盘之前。** R310 的索引载荷将 `if os.environ.get('DRY'): sys.exit(0)` 写在末尾、写盘之后——干跑自己就将两个文件改了，第二次干跑于是停在「下一行为空行」那条断言上，读回的是刚插进去的新行。分支必须挪到 `write_text` 之前，干跑才是只读的。"
P2 = "**回执比本地少三字节，又是那枚全角空格。** 站点载荷里 `<b>Round 309</b>` 后面直接敲了一个全角空格，回执 5,768 比本地 5,771 少三字节——正是 U+3000 被键入通道留成半角。改写成 `\\u3000` 转义、再在载荷里加一条 `assert '\\u3000' in CARD309`，将远端那份拉下来干跑，三页复算与本地一字不差。"
P3 = "**表是升序的，末行的下一行是空行。** 主索引第 295 行是 `| 308 |`，其后不是 `| 307 |` 而是空行；断言写成 `M[r + 1].startswith('| 307 |')` 必红，改成判空行才过。写结构断言前先看一眼表的走向，比凭印象补一行稳。"

s = PC.read_text(encoding='utf-8')
assert s.endswith('\n')
assert '干跑要放在写盘之前' not in s
assert s.count('**同一行两处含同一个短句，链式一次改完再验。**') == 1
s2 = s.rstrip('\n') + '\n\n' + P1 + '\n\n' + P2 + '\n\n' + P3 + '\n'
assert s2.count(P1) == 1 and s2.count(P2) == 1 and s2.count(P3) == 1
assert s2.rstrip().endswith('比凭印象补一行稳。')

t = SI.read_text(encoding='utf-8')
assert t.count('时点：Round 309（2027-01-01）') == 1
assert t.count('页面合计 386,204 字节') == 1
assert t.count('| `map.html` | 91,843 | 24 | 22 |') == 1
assert t.count('| `now.html` | 21,823 | 26 | 24 |') == 1
assert t.count('| `index.html` | 34,604 | 19 | 18 |') == 1
BULLET = "- Round 310 换数到 R310：`map.html` 接上第 309 行、表后句改到第 309 行并注明这一行是 R310 补的、到 92,762（长 919 字节）；`now.html` 的四张卡从 305–308 换到 306–309，台账句推到 `round-309.md` / 二百七十四份 / 一百六十条 / 104,052 字节；`index.html` 的 `Latest` 补 R309 一段、到 35,092（长 488）。三页合计 386,204 → 387,620（+1,416）。短链仍二百六十七处，这一轮一张未增。"
assert 'Round 310 换数到 R310' not in t
t2 = (t.replace('时点：Round 309（2027-01-01）', '时点：Round 310（2027-01-01）')
       .replace('页面合计 386,204 字节', '页面合计 387,620 字节')
       .replace('| `map.html` | 91,843 | 24 | 22 |', '| `map.html` | 92,762 | 24 | 22 |')
       .replace('| `now.html` | 21,823 | 26 | 24 |', '| `now.html` | 21,832 | 26 | 24 |')
       .replace('| `index.html` | 34,604 | 19 | 18 |', '| `index.html` | 35,092 | 19 | 18 |'))
t2 = t2.rstrip('\n') + '\n' + BULLET + '\n'
assert t2.count('时点：Round 310（2027-01-01）') == 1
assert t2.count('页面合计 387,620 字节') == 1
assert t2.count('| `map.html` | 92,762 | 24 | 22 |') == 1
assert t2.count('| `now.html` | 21,832 | 26 | 24 |') == 1
assert t2.count('| `index.html` | 35,092 | 19 | 18 |') == 1
assert t2.count(BULLET) == 1

print('pc', len(s.encode()), '->', len(s2.encode()))
print('si', len(t.encode()), '->', len(t2.encode()))
if os.environ.get('DRY'):
    sys.exit(0)
PC.write_text(s2, encoding='utf-8')
SI.write_text(t2, encoding='utf-8')
