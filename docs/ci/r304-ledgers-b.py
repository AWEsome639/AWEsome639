import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

PARA = '\nRound 304 又验了一遍，这回错在载荷里：站点那支载荷本地 4,616 字节、回执 4,613，差的正是卡片里那枚全角空格——键入通道把它留成了半角，改用 `\\u3000` 转义写才稳；三页正文本就等价，落库后 `cmp` 一比即知。索引两页接上第 302 行、到 95,947 与 109,994（`e1b6771`），站点三页一笔到 87,082 / 21,878 / 31,683（`5d896f4`）——`now.html` 这回长 51 字节，四卡换 300–303，台账句同时换到 `round-303.md` / 一百五十四条 / 95,947 字节；四份描述型台账分两支收到十六页合计 377,053 → 378,577，其中核对单 39,436 → 40,405、短链总账 32,851 → 33,371（`2e73145`）。\n'

BULLET = '- R304（2027-01-01）：`map.html` 轮次表接上第 303 行、到 87,082（长 907 字节），`now.html` 的四张卡换到 300–303、到 21,878（这回长 51 字节，台账句同时换到 `round-303.md` / 一百五十四条 / 95,947 字节），`index.html` 的 `Latest` 补 R303 一段、末句改指 `round-303`、到 31,683（三页同笔 `5d896f4`）；本表十六行的字节跟着换，nav 条数一处未动，仍是 11 与 16 两档。\n'

# ---- reading-map.md ----
p = os.path.join(ROOT, 'docs/reading-map.md')
s = open(p, encoding='utf-8').read()
pairs = [
    ('当轮（Round 303）', '当轮（Round 304）'),
    ('| 首页 | `index.html` | 31,117 | `d0aec04` |', '| 首页 | `index.html` | 31,683 | `5d896f4` |'),
    ('| Map | `map.html` | 86,175 | `d0aec04` |', '| Map | `map.html` | 87,082 | `5d896f4` |'),
    ('| Now | `now.html` | 21,827 | `d0aec04` |', '| Now | `now.html` | 21,878 | `5d896f4` |'),
    ('108,950 字节 | 一轮一行，表体止于第 302 行', '109,994 字节 | 一轮一行，表体止于第 303 行'),
    ('94,577 字节，表行一百五十三条（含表头两行，数据 153–302', '95,947 字节，表行一百五十四条（含表头两行，数据 153–303'),
]
for a, b in pairs:
    assert s.count(a) == 1, (a, s.count(a))
    s = s.replace(a, b)
s = s.rstrip('\n') + '\n' + PARA
s = s.rstrip('\n') + '\n'

# ---- site-nav-audit.md ----
p2 = os.path.join(ROOT, 'docs/site-nav-audit.md')
t = open(p2, encoding='utf-8').read()
pairs2 = [
    ('| `index.html` | 31,117 | 16 | — |', '| `index.html` | 31,683 | 16 | — |'),
    ('| `map.html` | 86,175 | 12 |', '| `map.html` | 87,082 | 12 |'),
    ('| `now.html` | 21,827 | 11 |', '| `now.html` | 21,878 | 11 |'),
    ('R303 补第 302 行）', 'R303 补第 302 行，R304 补第 303 行）'),
    ('，R303 复算 377,053。', '，R303 复算 377,053，R304 复算 378,577。'),
]
for a, b in pairs2:
    assert t.count(a) == 1, (a, t.count(a))
    t = t.replace(a, b)
t = t.rstrip('\n') + '\n' + BULLET
t = t.rstrip('\n') + '\n'

print('reading-map', len(open(p, 'rb').read()), '->', len(s.encode()))
print('nav-audit', len(open(p2, 'rb').read()), '->', len(t.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

open(p, 'w', encoding='utf-8').write(s)
open(p2, 'w', encoding='utf-8').write(t)
print('written')
