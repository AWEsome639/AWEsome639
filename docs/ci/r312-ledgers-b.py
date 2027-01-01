import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'

r = RM.read_text(encoding='utf-8')
L = r.split('\n')
q = [k for k, l in enumerate(L) if '当轮（Round 311）的 `wc -c` 实测值' in l]
assert len(q) == 1, q
L[q[0]] = L[q[0]].replace('Round 311', 'Round 312')
assert 'Round 312' in L[q[0]]

def line_starting_with(L, pre):
    v = [k for k, l in enumerate(L) if l.startswith(pre)]
    assert len(v) == 1, (pre, v)
    return v[0]

for pre, a, b in (('| 首页 | `index.html` |', '| 35,652 | `b3d89c8` |', '| 36,161 | `7368bac` |'),
                  ('| Map | `map.html` |', '| 93,653 | `b3d89c8` |', '| 94,548 | `7368bac` |'),
                  ('| Now | `now.html` |', '| 21,850 | `b3d89c8` |', '| 21,889 | `7368bac` |')):
    k = line_starting_with(L, pre)
    assert L[k].count(a) == 1, L[k][:80]
    L[k] = L[k].replace(a, b)

k = line_starting_with(L, '| 主索引 |')
assert '117,816 字节' in L[k] and '表体止于第 310 行' in L[k]
L[k] = L[k].replace('117,816 字节', '118,797 字节').replace('表体止于第 310 行', '表体止于第 311 行')

k = line_starting_with(L, '| 补记 |')
assert '105,395 字节' in L[k] and '一百六十一条' in L[k] and '数据 153–310' in L[k]
L[k] = L[k].replace('105,395 字节', '106,836 字节').replace('一百六十一条', '一百六十二条').replace('数据 153–310', '数据 153–311')

k = line_starting_with(L, '| 落点顺序 |')
assert L[k].count('表体止于第 310 行') == 1
L[k] = L[k].replace('表体止于第 310 行', '表体止于第 311 行')
assert sum(1 for l in L if '表体止于第 311 行' in l) == 2
r = '\n'.join(L)
LESSON = '本轮将 `.py` 先推进仓、再 `git fetch` 拉回克隆干跑：长文案只敲一遍，回执 4,529 与本机 `wc -c` 一字不差。'
LEDGER = '四份描述型台账这一轮收口到 390,532：核对单 46,436 → 47,286、短链总账 37,425 → 37,903（`51d3390`）、本页与导航审计随之换数。'
r = r.rstrip('\n') + '\n\n' + LESSON + '\n\n' + LEDGER + '\n'
assert r.count(LEDGER) == 1

n = NA.read_text(encoding='utf-8')
M = n.split('\n')
for a, b in (('| `index.html` | 35,652 |', '| `index.html` | 36,161 |'),
             ('| `map.html` | 93,653 |', '| `map.html` | 94,548 |'),
             ('| `now.html` | 21,850 |', '| `now.html` | 21,889 |'),
             ('，R311 补第 310 行）', '，R311 补第 310 行，R312 补第 311 行）'),
             ('R311 复算 389,089。', 'R311 复算 389,089。R312 复算 390,532。')):
    assert n.count(a) == 1, (a, n.count(a))
    n = n.replace(a, b)
M = n.split('\n')
c = [k for k, l in enumerate(M) if l.startswith('- R311（2027-01-01）')]
assert len(c) == 1, c
BUL = '- R312（2027-01-01）：`map.html` 轮次表接上第 311 行、到 94,548（长 895 字节）；`now.html` 四张卡 307–310 换到 308–311、到 21,889（长 39 字节——新卡 524、挤掉的 307 那行 485，相减正好 39，台账句里替换都等长），`index.html` 的 `Latest` 补 R311 一段、到 36,161（长 509）；三页同笔 `7368bac`。台账句同时换到 `round-311.md` / 二百七十六份 / 一百六十二条 / 106,836 字节、第 311 行。'
assert M[c[0] + 1] == ''
M.insert(c[0] + 1, BUL)
n = '\n'.join(M)
assert n.count('R312 复算 390,532') == 1 and n.count('R312 补第 311 行') == 1

if os.environ.get('DRY'):
    print('dry', len(r.encode()), len(n.encode()))
    sys.exit(0)

RM.write_text(r, encoding='utf-8')
NA.write_text(n, encoding='utf-8')
print('ok', len(r.encode()), len(n.encode()))
