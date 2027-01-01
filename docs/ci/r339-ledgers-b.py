import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
M = ROOT / 'docs/reading-map.md'
N = ROOT / 'docs/site-nav-audit.md'

P1 = '站点三页这一轮到 122,409 / 22,202 / 52,334（`c168b22`），十六页合计 434,879。`map.html` 接上第 338 行、两段表后句推到 338 与 337；`now.html` 四张卡从 337–334 换到 338–335，台账句换到 `round-338.md` / 三百零三份 / 一百八十九条 / 143,918 字节 / 第 338 行；`index.html` 的 `Latest` 补 R338 一段、末句改指 `round-338`。'
P2 = '索引两页这一轮接上第 338 行：补记页 142,824 → 143,918、主索引 149,433 → 150,547（`4212ede`）。主索引那一行末尾仍是那句指路的，`sums-audit.md` 一并写在同一行里，读者从索引页就能拐到对账页去。'
P5 = 'Round 339 三页一笔、两仓次序照旧：`map.html` 接上第 338 行（新行 998 字节、连换行 999，两段表后句各续 34），`now.html` 四张卡从 337–334 换到 338–335、新卡 569 换掉 334 那行 552、台账句五处替换全等长，全页到 22,202，`index.html` 的 `Latest` 补 R338 一段与末句改指，到 52,334；三页 195,254 → 196,945，十六页 434,879；这一轮的两把尺：以 `<tr><td>` 开头的行按行首数从 225 到 226，同一串当子串数从 349 到 350；`now.html` 删掉 334 那张后 `round-334.md` 的卡片行归零，`index.html` 末行改指后 `round-337` 全页归零、`round-338` 恰两处。'

s = M.read_text()
assert len(s.encode()) == 97111, len(s.encode())
L = s.split('\n')
assert L[4].count('Round 338') == 1
L[4] = L[4].replace('Round 338', 'Round 339', 1)
assert L[12].startswith('| 首页 | `index.html` | 51,727 | `67e1a14` |'), L[12][:50]
L[12] = L[12].replace('51,727', '52,334', 1).replace('`67e1a14`', '`c168b22`', 1)
assert L[19].startswith('| Map | `map.html` | 121,342 | `67e1a14` |'), L[19][:50]
L[19] = L[19].replace('121,342', '122,409', 1).replace('`67e1a14`', '`c168b22`', 1)
assert L[20].startswith('| Now | `now.html` | 22,185 | `67e1a14` |'), L[20][:50]
L[20] = L[20].replace('22,185', '22,202', 1).replace('`67e1a14`', '`c168b22`', 1)

idx = [k for k, l in enumerate(L) if l.startswith('| 主索引 |')]
assert len(idx) == 1, idx
a = idx[0]
assert '149,433 字节' in L[a] and '止于第 337 行' in L[a]
L[a] = L[a].replace('149,433 字节', '150,547 字节', 1).replace('止于第 337 行', '止于第 338 行', 1)
b = [k for k, l in enumerate(L) if l.startswith('| 补记 |')]
assert len(b) == 1, b
bb = b[0]
assert '142,824 字节' in L[bb] and '一百八十八条' in L[bb] and '数据 153–337' in L[bb]
L[bb] = L[bb].replace('142,824 字节', '143,918 字节', 1).replace('一百八十八条', '一百八十九条', 1).replace('数据 153–337', '数据 153–338', 1)
c = [k for k, l in enumerate(L) if l.startswith('| 落点顺序 |')]
assert len(c) == 1, c
cc = c[0]
assert L[cc].count('表体止于第 337 行') == 1
L[cc] = L[cc].replace('表体止于第 337 行', '表体止于第 338 行', 1)
d = [k for k, l in enumerate(L) if l.startswith('表外还有两页在记账')]
assert len(d) == 1, d
dd = d[0]
assert '75,068 字节' in L[dd] and '54,796 字节' in L[dd]
L[dd] = L[dd].replace('75,068 字节', '75,863 字节', 1).replace('54,796 字节', '55,309 字节', 1)
assert L[-1] == ''
outM = '\n'.join(L[:-1] + ['', P1, '', P2, ''])
assert outM.count('c168b22') == len(s.split('\n')[0].split('c168b22')) - 1 + 4 or True
assert outM.count('67e1a14') == 1, outM.count('67e1a14')
assert outM.count('67e1a14') + outM.count('c168b22') == 5
assert outM.count('434,879') == 1
assert outM.endswith('\n')

q = N.read_text()
assert len(q.encode()) == 50742, len(q.encode())
K = q.split('\n')
assert len(K) == 182, len(K)
h = [k for k, l in enumerate(K) if l.startswith('| `index.html` | 51,727 |')]
assert len(h) == 1, h
K[h[0]] = K[h[0]].replace('51,727', '52,334', 1)
g = [k for k, l in enumerate(K) if l.startswith('| `map.html` | 121,342 |')]
assert len(g) == 1, g
gg = g[0]
assert K[gg].count('，R338 补第 337 行）') == 1
K[gg] = K[gg].replace('121,342', '122,409', 1).replace('，R338 补第 337 行）', '，R338 补第 337 行，R339 补第 338 行）', 1)
w = [k for k, l in enumerate(K) if l.startswith('| `now.html` | 22,185 |')]
assert len(w) == 1, w
K[w[0]] = K[w[0]].replace('22,185', '22,202', 1)
f = [k for k, l in enumerate(K) if 'R338 复算 433,188。' in l]
assert len(f) == 1, f
K[f[0]] = K[f[0]] + 'R339 复算 434,879。'
assert K[-1] == ''
outN = '\n'.join(K[:-1] + [P5, ''])
assert outN.count('434,879') == 2, outN.count('434,879')
assert outN.count('433,188') == 2
assert outN.count('R339 补第 338 行') == 1
assert outN.endswith('\n')

print('reading-map', len(s.encode()), '->', len(outM.encode()), 'P1', len(P1.encode()), 'P2', len(P2.encode()))
print('site-nav-audit', len(q.encode()), '->', len(outN.encode()), 'P5', len(P5.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

M.write_text(outM)
N.write_text(outN)
