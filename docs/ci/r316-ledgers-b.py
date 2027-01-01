import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'

PAIR_1 = '四份描述型台账这一轮收口到 395,680：核对单 49,878 → 50,503、短链总账 39,564 → 40,258（`9ad292f`）、本页与导航审计随之换数。'
PAIR_2 = '索引两页也在这一轮接上第 315 行：补记页 111,127 → 112,605、主索引 122,150 → 123,238（`914424f`）；站点三页 97,246 → 98,121 / 21,935 → 21,908 / 37,319 → 37,717（`f95956a`），十六页合计停在 395,680。两条新行写的都是 R315 那一轮的账：五笔数据、两仓、四张台账加一份建档。'

BULLET = '- R316（2027-01-01）：`map.html` 轮次表接上第 315 行、到 98,121（长 875 字节）；`now.html` 四张卡 311–314 换到 312–315、到 21,908（短 27 字节——新卡 503、挤掉的 311 那行 524，相减 21 字节，台账句里 `二百七十九→二百八十` 与 `一千一百二十七→二千六百零五` 各少三字节），台账句同时换到 `round-315.md` / 二百八十份 / 一百六十六条 / 112,605 字节、第 315 行；`index.html` 的 `Latest` 补 R315 一段、到 37,717（长 398 字节），末句改指 `round-315`；三页合计 394,434 → 395,680。这一轮 now 与首页两支都栽在 `assert` 的常数上，手打成 1 与 3，真值都是 2。'

r = RM.read_text(encoding='utf-8')
r2 = r
pairs = [
    ('当轮（Round 315）的 `wc -c`', '当轮（Round 316）的 `wc -c`'),
    ('| 首页 | `index.html` | 37,319 | `b47bc3e` |', '| 首页 | `index.html` | 37,717 | `f95956a` |'),
    ('| Map | `map.html` | 97,246 | `b47bc3e` |', '| Map | `map.html` | 98,121 | `f95956a` |'),
    ('| Now | `now.html` | 21,935 | `b47bc3e` |', '| Now | `now.html` | 21,908 | `f95956a` |'),
    ('| 主索引 | 同仓 `docs/rounds/README.md` | 122,150 字节 | 一轮一行，表体止于第 314 行 |',
     '| 主索引 | 同仓 `docs/rounds/README.md` | 123,238 字节 | 一轮一行，表体止于第 315 行 |'),
    ('111,127 字节，表行一百六十五条（含表头两行，数据 153–314',
     '112,605 字节，表行一百六十六条（含表头两行，数据 153–315'),
]
for old, new in pairs:
    assert r2.count(old) == 1, old
    r2 = r2.replace(old, new)
assert r2.count('表体止于第 314 行') == 1, r2.count('表体止于第 314 行')
r2 = r2.replace('表体止于第 314 行', '表体止于第 315 行')
assert r2.count('表体止于第 314 行') == 0
assert r2.endswith('\n')
r2 = r2.rstrip('\n') + '\n\n' + PAIR_1 + '\n\n' + PAIR_2 + '\n'
assert r2.count('b47bc3e') == 1, r2.count('b47bc3e')
assert r2.count('395,680') == 2, r2.count('395,680')

a = NA.read_text(encoding='utf-8')
a2 = a
rows = [
    ('| `index.html` | 37,319 | 16 | — |', '| `index.html` | 37,717 | 16 | — |'),
    ('| `now.html` | 21,935 | 11 |', '| `now.html` | 21,908 | 11 |'),
    ('| `map.html` | 97,246 | 12 |', '| `map.html` | 98,121 | 12 |'),
    ('R315 补第 314 行）', 'R315 补第 314 行，R316 补第 315 行）'),
    ('R315 复算 394,434。', 'R315 复算 394,434。R316 复算 395,680。'),
]
for old, new in rows:
    assert a2.count(old) == 1, (old, a2.count(old))
    a2 = a2.replace(old, new)
assert a2.endswith('\n')
a2 = a2.rstrip('\n') + '\n' + BULLET + '\n'
assert a2.count('R316（2027-01-01）') == 1
assert a2.count('395,680') == 2, a2.count('395,680')

print('reading-map', len(r.encode()), '->', len(r2.encode()))
print('nav-audit', len(a.encode()), '->', len(a2.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

RM.write_text(r2, encoding='utf-8')
NA.write_text(a2, encoding='utf-8')
print('written')
