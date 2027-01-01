import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = ROOT / 'docs/publish-checks.md'
SL = ROOT / 'docs/shortlink-inventory.md'

p = PC.read_text(encoding='utf-8')
assert p.count('全角空格交给变量承载。') == 1
P1 = '**载荷先推，再拉回来干跑。** Round 312 换了个走法：`.py` 一次推到仓里，`git fetch` 之后 `git checkout FETCH_HEAD -- <载荷>` 落在克隆里再干跑，回执照样拿本机 `wc -c` 去比——4,529 对 4,529，一字不差。这样长文案只敲一遍，也少一次「自己与自己不一致」的机会；先写本地再敲进工具调用，等于同一段字写两遍，两遍里总有一遍会差一个空格。'
P2 = '**删卡那一行的字节要现量，别只算新卡。** `now.html` 这一轮长 39 字节，看着不像塞进了一张五百多字节的卡：新卡 524、被挤掉的 307 那行 485，两下相减正好 39，台账句里几处替换都是等长的，于是全页的差额就是卡与卡的差额。写「长了多少」之前，将进来的与出去的都 `wc -c` 一遍，比凭印象估稳。'
p2 = p.rstrip('\n') + '\n\n' + P1 + '\n\n' + P2 + '\n'
assert p2.count(P1) == 1 and p2.endswith(P2 + '\n')

s = SL.read_text(encoding='utf-8')
L = s.split('\n')
assert L[2].startswith('时点：Round 311'), L[2][:20]
L[2] = L[2].replace('Round 311', 'Round 312').replace('389,089 字节', '390,532 字节')
assert 'Round 312' in L[2] and '390,532' in L[2]
s = '\n'.join(L)
for a, b in (('| `map.html` | 93,653 | 24 | 22 |', '| `map.html` | 94,548 | 24 | 22 |'),
             ('| `now.html` | 21,850 | 26 | 24 |', '| `now.html` | 21,889 | 26 | 24 |'),
             ('| `index.html` | 35,652 | 19 | 18 |', '| `index.html` | 36,161 | 19 | 18 |')):
    assert s.count(a) == 1, a
    s = s.replace(a, b)
BULLET = '- Round 312 换数到 R312：`map.html` 接上第 311 行、表后句改到第 311 行并注明这一行是 R312 补的、到 94,548（长 895 字节）；`now.html` 的四张卡从 307–310 换到 308–311，新卡 524 字节、挤掉的 307 那行 485，两下相减长 39；`index.html` 的 `Latest` 补 R311 一段、末句改指 `round-311`、到 36,161（长 509）。三页合计 389,089 → 390,532（+1,443）。短链仍二百六十七处，这一轮一张未增。'
L = s.split('\n')
assert L[161].startswith('- Round 311 换数到 R311'), L[161][:30]
assert L[162] == ''
L.insert(162, BULLET)
s = '\n'.join(L)
assert s.count('Round 312 换数到 R312') == 1

if os.environ.get('DRY'):
    print('dry', len(p2.encode()), len(s.encode()))
    sys.exit(0)

PC.write_text(p2, encoding='utf-8')
SL.write_text(s, encoding='utf-8')
print('ok', len(p2.encode()), len(s.encode()))
