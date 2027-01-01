import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'

P1 = (
    '四份描述型台账这一轮收口到 393,109：核对单 48,248 → 48,991、短链总账 38,468 → 38,952'
    '（`bfece84`）、本页与导航审计随之换数。'
)
P2 = (
    '索引两页也在这一轮接上第 313 行：补记页 108,213 → 109,667、主索引 119,740 → 120,954'
    '（`c5332dc`）；站点三页 95,461 → 96,368 / 21,895 → 21,904 / 36,499 → 36,903（`d85a36e`），'
    '十六页合计停在 393,109。两条新行写的都是 R313 那一轮的账：五笔数据、两仓、四张台账加一份建档。'
)

BUL = (
    '- R314（2027-01-01）：`map.html` 轮次表接上第 313 行、到 96,368（长 907 字节）；'
    '`now.html` 四张卡 309–312 换到 310–313、到 21,904（长 9 字节——新卡 512、挤掉的 309 那行 503，'
    '相减正好 9，台账句里替换都等长），`index.html` 的 `Latest` 补 R313 一段、到 36,903（长 404 字节），'
    '末句改指 `round-313`；三页合计 391,789 → 393,109。'
)

old_r = RM.read_text(encoding='utf-8')
assert old_r.endswith('\n')
assert old_r.count('当轮（Round 313）') == 1
r = old_r.replace('当轮（Round 313）', '当轮（Round 314）')
PAIRS = [
    ('| 首页 | `index.html` | 36,499 | `ac28c94` |', '| 首页 | `index.html` | 36,903 | `d85a36e` |'),
    ('| Map | `map.html` | 95,461 | `ac28c94` |', '| Map | `map.html` | 96,368 | `d85a36e` |'),
    ('| Now | `now.html` | 21,895 | `ac28c94` |', '| Now | `now.html` | 21,904 | `d85a36e` |'),
    ('| 主索引 | 同仓 `docs/rounds/README.md` | 119,740 字节 | 一轮一行，表体止于第 312 行 |',
     '| 主索引 | 同仓 `docs/rounds/README.md` | 120,954 字节 | 一轮一行，表体止于第 313 行 |'),
    ('| 补记 | 同仓 `docs/rounds/index-tail.md` | 108,213 字节，表行一百六十三条（含表头两行，数据 153–312，',
     '| 补记 | 同仓 `docs/rounds/index-tail.md` | 109,667 字节，表行一百六十四条（含表头两行，数据 153–313，'),
    ('| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 312 行 |',
     '| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 313 行 |'),
]
for a, b in PAIRS:
    assert r.count(a) == 1, a
    r = r.replace(a, b)
for b in [p[1] for p in PAIRS]:
    assert r.count(b) == 1, b
assert r.count('`d85a36e`') == 3, r.count('`d85a36e`')
new_r = r.rstrip('\n') + '\n\n' + P1 + '\n\n' + P2 + '\n'
assert new_r.count('收口到 393,109') == 1
assert new_r.count('十六页合计停在 393,109') == 1

old_n = NA.read_text(encoding='utf-8')
assert old_n.endswith('\n')
n = old_n
PAIRS_N = [
    ('| `index.html` | 36,499 | 16 |', '| `index.html` | 36,903 | 16 |'),
    ('| `map.html` | 95,461 | 12 |', '| `map.html` | 96,368 | 12 |'),
    ('| `now.html` | 21,895 | 11 |', '| `now.html` | 21,904 | 11 |'),
]
for a, b in PAIRS_N:
    assert n.count(a) == 1, a
    n = n.replace(a, b)
assert n.count('，R313 补第 312 行') == 1
n = n.replace('，R313 补第 312 行', '，R313 补第 312 行，R314 补第 313 行')
assert n.count('R314 补第 313 行') == 1
assert n.count('R313 复算 391,789。') == 1
n = n.replace('R313 复算 391,789。', 'R313 复算 391,789，R314 复算 393,109。')
assert n.count('R314 复算 393,109。') == 1
assert n.count('- R314（2027-01-01）：') == 0
new_n = n.rstrip('\n') + '\n' + BUL + '\n'
assert new_n.count('- R314（2027-01-01）：') == 1

print('reading-map', len(old_r.encode()), '->', len(new_r.encode()))
print('nav-audit', len(old_n.encode()), '->', len(new_n.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

RM.write_text(new_r, encoding='utf-8')
NA.write_text(new_n, encoding='utf-8')
print('written')
